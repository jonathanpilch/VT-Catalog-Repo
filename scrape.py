#!/usr/bin/env python3
"""
scrape.py -- polite, idempotent fetcher for the VT catalog / registrar pages that
back vt_degree_planner.xlsx.

Design rules (from the build spec):
  * every fetched page is cached under cache/raw/ mirroring host + path
  * a cached URL is NEVER re-fetched unless --refresh is passed
  * ~1 request/second, single-threaded, descriptive User-Agent
  * back off on 429 / 5xx
  * every real network fetch is appended to cache/manifest.csv with
    url, fetched_at, http_status, content_sha256, bytes, cache_path

Usage:
    python scrape.py                 # full run, skips anything already cached
    python scrape.py --refresh       # re-fetch everything (new catalog year)
    python scrape.py --refresh-match course-descriptions   # re-fetch a subset
    python scrape.py --url URL       # fetch one URL (recon / gap-filling)
    python scrape.py --plan          # print the URL plan without fetching
"""

import argparse
import csv
import hashlib
import os
import re
import socket
import sys
import time
from urllib.parse import urljoin, urlparse

import requests
import yaml

# VT's own web tier (registrar / pamplin / econ / pathways, all one IP) publishes
# AAAA records. On a host whose IPv6 route to VT is black-holed, every request to
# them hangs until the read timeout while catalog.vt.edu -- which has no AAAA
# record -- works fine. That looked exactly like four dead hosts. Prefer IPv4 so a
# broken v6 path degrades instead of masquerading as a dead source.
_getaddrinfo = socket.getaddrinfo


def _ipv4_first(host, port, family=0, type=0, proto=0, flags=0):
    res = _getaddrinfo(host, port, family, type, proto, flags)
    v4 = [r for r in res if r[0] == socket.AF_INET]
    return v4 + [r for r in res if r[0] != socket.AF_INET] if v4 else res


socket.getaddrinfo = _ipv4_first

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "cache", "raw")
MANIFEST = os.path.join(ROOT, "cache", "manifest.csv")

# Fill in your own contact URL before running this against anyone's catalog.
REPO_URL = "https://github.com/YOUR-USERNAME/vtcatalog"

# The default: says what this is and how to reach the operator. Use this.
UA_DESCRIPTIVE = "VTCatalog/1.0 (+%s)" % REPO_URL

# Behind --browser-ua only. Virginia Tech's edge answers user agents it does not
# recognise with an empty HTTP 202, which makes the descriptive agent above unable
# to read even robots.txt. That is a finding about the site, recorded in the README;
# using this flag is a decision the operator makes deliberately, not a default.
UA_BROWSER = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36 "
    "VTCatalog/1.0 (+%s)" % REPO_URL
)

UA = UA_DESCRIPTIVE

DELAY = 1.0                  # seconds between requests
BACKOFFS = [5, 15, 45]       # for 429 / 5xx -- the server is up and asking us to wait
CONNECT_BACKOFFS = [5]       # for connection failures -- a host that will not answer
                             # will not answer three times either
TIMEOUT = (10, 90)           # (connect, read); an unreachable host fails in 10s

CATALOG = "https://catalog.vt.edu"      # overwritten by the loaded config
CONFIG = {}
DEFAULT_CONFIG = os.path.join(ROOT, "config", "vt.yaml")


def load_config(path):
    """Everything school-specific lives in YAML; the code keys on CourseLeaf."""
    global CATALOG, CONFIG, DELAY
    with open(path, encoding="utf-8") as fh:
        CONFIG = yaml.safe_load(fh)
    CATALOG = CONFIG["catalog"]["base_url"].rstrip("/")
    DELAY = float(CONFIG.get("politeness", {}).get("delay_seconds", 1.0))
    return CONFIG

_last_request = [0.0]
_session = None


# --------------------------------------------------------------------------- cache

def cache_path_for(url):
    """cache/raw/<host>/<path>/index.html -- mirror layout, readable in git diffs."""
    p = urlparse(url)
    path = p.path
    if path.endswith("/") or path == "":
        path = path + "index.html"
    elif not os.path.splitext(path)[1]:
        path = path + "/index.html"
    if p.query:
        qs = hashlib.sha256(p.query.encode()).hexdigest()[:10]
        base, ext = os.path.splitext(path)
        path = "%s__q%s%s" % (base, qs, ext)
    return os.path.join(RAW, p.netloc, path.lstrip("/"))


def is_cached(url):
    return os.path.exists(cache_path_for(url))


def read_cached(url):
    fp = cache_path_for(url)
    if not os.path.exists(fp):
        return None
    with open(fp, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


MANIFEST_COLS = ["url", "fetched_at", "http_status", "content_sha256", "bytes",
                 "cache_path", "run_id"]
RUN_ID = time.strftime("%Y%m%dT%H%M%S")
_manifest = None


def load_manifest():
    """One row per URL holding its most recent outcome.

    Retries and re-runs overwrite rather than append, so the row count equals the
    number of distinct URLs and a git diff of this file reads as 'what changed on
    this run' -- which is the whole point of keeping it under version control."""
    global _manifest
    if _manifest is not None:
        return _manifest
    _manifest = {}
    if os.path.exists(MANIFEST):
        with open(MANIFEST, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                url = row.get("url")
                if not url:
                    continue
                prev = _manifest.get(url)
                cur = {c: (row.get(c) or "") for c in MANIFEST_COLS}
                # a file re-read mid-history keeps the newest attempt for a URL
                if prev is None or cur["fetched_at"] >= prev["fetched_at"]:
                    _manifest[url] = cur
    return _manifest


def flush_manifest():
    m = load_manifest()
    os.makedirs(os.path.dirname(MANIFEST), exist_ok=True)
    tmp = MANIFEST + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=MANIFEST_COLS)
        w.writeheader()
        for url in sorted(m):
            w.writerow(m[url])
    os.replace(tmp, MANIFEST)


def prune_manifest(valid_urls):
    """Drop rows for URLs the current plan no longer touches and that left no
    cached file -- e.g. a seed URL removed because it turned out to be a 404.
    Without this, retired URLs keep showing up as outstanding failures."""
    m = load_manifest()
    gone = [u for u in m
            if u not in valid_urls and not os.path.exists(cache_path_for(u))]
    for u in gone:
        del m[u]
    if gone:
        flush_manifest()
    return gone


def log_manifest(url, status, sha, nbytes, path):
    load_manifest()[url] = {
        "url": url,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "http_status": status,
        "content_sha256": sha,
        "bytes": nbytes,
        "cache_path": os.path.relpath(path, ROOT),
        "run_id": RUN_ID,
    }
    flush_manifest()


# --------------------------------------------------------------------------- fetch

def fetch(url, force=False, quiet=False):
    """Return page text, from cache when possible. Rate-limited and logged."""
    global _session
    fp = cache_path_for(url)
    if os.path.exists(fp) and not force:
        if not quiet:
            print("  cached  %s" % url)
        with open(fp, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()

    if _session is None:
        _session = requests.Session()
        _session.headers.update({"User-Agent": UA,
                                 "Accept": "text/html,application/xhtml+xml"})

    for attempt in range(len(BACKOFFS) + 1):
        wait = DELAY - (time.time() - _last_request[0])
        if wait > 0:
            time.sleep(wait)
        _last_request[0] = time.time()
        try:
            r = _session.get(url, timeout=TIMEOUT)
        except requests.RequestException as exc:
            status, r = "ERR:%s" % type(exc).__name__, None
        else:
            status = r.status_code
        backoffs = BACKOFFS if r is not None else CONNECT_BACKOFFS

        if r is not None and r.status_code == 200 and r.content:
            text = r.text
            sha = hashlib.sha256(r.content).hexdigest()
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            with open(fp, "w", encoding="utf-8") as fh:
                fh.write(text)
            log_manifest(url, 200, sha, len(r.content), fp)
            if not quiet:
                print("  FETCHED %s  (%d bytes)" % (url, len(r.content)))
            return text

        # 202-with-empty-body is VT's bot wall; retrying does not help.
        if r is not None and r.status_code == 202 and not r.content:
            log_manifest(url, "202-EMPTY", "", 0, fp)
            print("  BLOCKED %s (202 empty body -- UA rejected)" % url, file=sys.stderr)
            return None

        if r is not None and r.status_code in (404, 403, 410):
            log_manifest(url, r.status_code, "", len(r.content or b""), fp)
            print("  MISS    %s -> %s" % (url, r.status_code), file=sys.stderr)
            return None

        if attempt < len(backoffs):
            back = backoffs[attempt]
            print("  retry %s in %ss (status=%s)" % (url, back, status), file=sys.stderr)
            time.sleep(back)
        else:
            log_manifest(url, status, "", 0, fp)
            print("  FAILED  %s -> %s" % (url, status), file=sys.stderr)
            return None


# ------------------------------------------------------------------- robots.txt

def check_robots():
    """Fetch and report robots.txt before crawling.

    Virginia Tech's edge answers user agents it does not recognise with an empty
    HTTP 202, so with the default descriptive agent robots.txt is itself
    unreadable. That is worth stating plainly rather than papering over: this
    function FAILS OPEN -- it logs what happened and returns -- but it never
    reports a check it did not actually perform."""
    url = CATALOG + "/robots.txt"
    print("robots: fetching %s" % url)
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=TIMEOUT,
                         allow_redirects=True)
    except requests.RequestException as exc:
        print("robots: NOT RETRIEVED -- %s. Proceeding without it (failing open); "
              "no robots policy has been checked." % type(exc).__name__)
        return None

    if r.status_code == 202 and not r.content:
        print("robots: NOT RETRIEVED -- the server answered HTTP 202 with an empty "
              "body, which is how this host replies to user agents it does not "
              "recognise. robots.txt is therefore unreadable to this crawler as "
              "configured. Proceeding without it (failing open); no robots policy "
              "has been checked. Re-run with --browser-ua to read it.")
        return None
    if r.status_code != 200 or not r.content:
        print("robots: NOT RETRIEVED -- HTTP %s, %d bytes. Proceeding without it "
              "(failing open); no robots policy has been checked."
              % (r.status_code, len(r.content or b"")))
        return None

    text = r.text
    print("robots: retrieved, %d bytes" % len(r.content))
    disallows, applies = [], False
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        k, _, v = line.partition(":")
        k, v = k.strip().lower(), v.strip()
        if k == "user-agent":
            applies = v == "*"
        elif k == "disallow" and applies and v:
            disallows.append(v)
        elif k == "crawl-delay" and applies:
            print("robots: Crawl-delay: %s (this crawler uses %.1fs)" % (v, DELAY))
    if disallows:
        print("robots: Disallow for *: %s" % ", ".join(disallows[:12]))
    else:
        print("robots: no Disallow rules for *")
    return disallows


def robots_blocks(path, disallows):
    if not disallows:
        return False
    return any(path.startswith(d) for d in disallows)



# ------------------------------------------------------------------- link discovery

def links_matching(html, pattern, base=CATALOG):
    if not html:
        return []
    out = []
    for href in re.findall(r'href="([^"#?]+)"', html):
        if re.search(pattern, href):
            out.append(urljoin(base, href))
    return sorted(set(out))


# ------------------------------------------------------------------------- the plan

# Pages that are not reachable by the generic crawl rules but are load-bearing for
# policies, Pathways lists and change-of-major gates. Discovered by hand; a 404 here
# is reported, never silently swallowed.


def build_plan():
    """Return an ordered list of (label, url) to fetch. Index pages are fetched
    first because the rest of the plan is derived from them.

    Every school-specific string here comes from the loaded config."""
    cat = CONFIG["catalog"]
    plan = []

    # 1. course descriptions index -> every subject page (one fetch per subject).
    # Subjects are enumerated from the index, never hardcoded, so a subject added
    # between catalog years shows up on the next run without a code change.
    cd_index = CATALOG + cat["course_descriptions_index"]
    plan.append(("index", cd_index))
    html = fetch(cd_index, quiet=True)
    for u in links_matching(html, cat["subject_page_pattern"]):
        plan.append(("subject", u))

    # 2. college indexes -> department and program pages
    for college in CONFIG.get("colleges", []):
        slug = college["slug"]
        idx = "%s/undergraduate/%s/" % (CATALOG, slug)
        plan.append(("index", idx))
        h = fetch(idx, quiet=True)
        if college.get("flat"):
            for u in links_matching(h, r"^/undergraduate/%s/[^/]+/$" % slug):
                plan.append(("program", u))
            continue
        for u in links_matching(h, r"^/undergraduate/%s/[^/]+/[^/]+/$" % slug):
            plan.append(("program", u))
        for u in links_matching(h, r"^/undergraduate/%s/[^/]+/$" % slug):
            plan.append(("dept", u))

    # 3. policy indexes -> their sub-pages
    for seed in CONFIG.get("seed_pages", []):
        if not seed.startswith(CATALOG):
            continue
        path = seed[len(CATALOG):]
        if not path.startswith("/undergraduate/"):
            continue
        h = fetch(seed, quiet=True)
        plan.append(("index", seed))
        for u in links_matching(h, r"^%s[^/]+/$" % re.escape(path)):
            plan.append(("policy", u))

    for u in CONFIG.get("seed_pages", []):
        plan.append(("seed", u))

    # de-dupe, keep order
    seen, out = set(), []
    for label, u in plan:
        if u not in seen:
            seen.add(u)
            out.append((label, u))
    return out


def main():
    global UA
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default=DEFAULT_CONFIG,
                    help="school configuration YAML (default: config/vt.yaml)")
    ap.add_argument("--browser-ua", action="store_true",
                    help="send a browser User-Agent instead of the descriptive one")
    ap.add_argument("--skip-robots", action="store_true",
                    help="do not fetch robots.txt first")
    ap.add_argument("--refresh", action="store_true",
                    help="re-fetch every URL even if cached")
    ap.add_argument("--refresh-match", default=None,
                    help="re-fetch only URLs containing this substring")
    ap.add_argument("--url", action="append", default=[],
                    help="fetch a single URL (repeatable)")
    ap.add_argument("--plan", action="store_true", help="print plan, do not fetch")
    args = ap.parse_args()
    cfg = load_config(args.config)
    print("config: %s (%s)" % (os.path.relpath(args.config, ROOT),
                               cfg["school"]["name"]))
    if args.browser_ua:
        UA = UA_BROWSER
        print("NOTICE: sending a browser User-Agent (--browser-ua). The default "
              "agent identifies this crawler and its repository; use the browser "
              "token only where the site refuses the descriptive one, and know that "
              "you are choosing to look like something you are not.")
    print("user-agent: %s" % UA)
    print("rate limit: %.1f request/second, single-threaded" % DELAY)

    disallows = None if args.skip_robots else check_robots()

    if args.url:
        for u in args.url:
            fetch(u, force=args.refresh)
        return

    plan = build_plan()

    # If robots.txt was actually readable, enforce it: drop anything it disallows
    # and say so. If it was not readable, we already logged that no policy was
    # checked -- we do not pretend otherwise here.
    if disallows:
        blocked = [(l, u) for l, u in plan
                   if robots_blocks(urlparse(u).path, disallows)]
        if blocked:
            print("robots: dropping %d planned URL(s) matched by a Disallow rule:"
                  % len(blocked))
            for _, u in blocked[:10]:
                print("  - %s" % u)
            plan = [(l, u) for l, u in plan
                    if not robots_blocks(urlparse(u).path, disallows)]
        else:
            print("robots: no planned URL is disallowed (%d checked)" % len(plan))

    if args.plan:
        for label, u in plan:
            print("%-8s %s %s" % (label, "CACHED" if is_cached(u) else "      ", u))
        print("\n%d urls, %d already cached" %
              (len(plan), sum(1 for _, u in plan if is_cached(u))))
        return

    todo = [(l, u) for l, u in plan
            if args.refresh
            or (args.refresh_match and args.refresh_match in u)
            or not is_cached(u)]
    print("plan: %d urls total, %d to fetch (~%d min at %.1fs/req)"
          % (len(plan), len(todo), (len(todo) * DELAY) / 60 + 1, DELAY))

    ok = fail = 0
    for i, (label, u) in enumerate(todo, 1):
        print("[%d/%d] %s" % (i, len(todo), label))
        if fetch(u, force=True) is None:
            fail += 1
        else:
            ok += 1
    dropped = prune_manifest({u for _, u in plan})
    if dropped:
        print("pruned %d manifest rows for URLs no longer in the plan:" % len(dropped))
        for u in dropped:
            print("  - %s" % u)
    print("\ndone: %d fetched, %d failed. manifest: %s" % (ok, fail, MANIFEST))


if __name__ == "__main__":
    main()
