#!/usr/bin/env python3
"""
parse.py -- cache/raw/*.html  ->  data/*.csv (one CSV per workbook tab)

Reads only from the local cache. Never touches the network: run scrape.py first.

Everything written here is traceable to a cached page or to a file in seed/.
Where a page is ambiguous or silent, the cell gets UNVERIFIED and a row is
appended to open_questions -- nothing is filled in from memory.
"""

import argparse
import csv
import glob
import json
import html as htmlmod
import yaml
import os
import re
import sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "cache", "raw")
CATALOG_OUT = os.path.join(ROOT, "catalog")   # the public artifact
SEED = os.path.join(ROOT, "seed")             # catalog-level hand-authored rows
DATA = CATALOG_OUT                            # back-compat alias

# The student layer is optional. With none loaded, parse.py still produces a
# complete, valid catalog dataset -- that is the normal public mode, not an error.
STUDENT = None
MANIFEST = os.path.join(ROOT, "cache", "manifest.csv")

CONFIG = {}
CATALOG_HOST = "catalog.vt.edu"  # from the loaded config
CATALOG_YEAR = "2026-2027"       # fallback only; the edition is read from each page


def load_config(path=None):
    """School-specific strings live in config/*.yaml; the parser keys on
    CourseLeaf markup, which is what makes it portable at all."""
    global CONFIG, CATALOG_HOST, CATALOG_YEAR, COLLEGES
    path = path or os.path.join(ROOT, "config", "vt.yaml")
    with open(path, encoding="utf-8") as fh:
        CONFIG = yaml.safe_load(fh)
    from urllib.parse import urlparse as _up
    CATALOG_HOST = _up(CONFIG["catalog"]["base_url"]).netloc
    CATALOG_YEAR = CONFIG["catalog"].get("edition_fallback", CATALOG_YEAR)
    COLLEGES = OrderedDict((c["slug"], c["name"])
                           for c in CONFIG.get("colleges", []))
    return CONFIG
# The catalog year a student's requirements are frozen at is a fact about that
# student, so it arrives with the student layer (student/meta.json) rather than
# being a constant in the parser.
STUDENT_CATALOG_YEAR = "UNVERIFIED"

TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")

open_questions = []
_oq_seq = [0]


def oq(topic, why, blocks, who="advisor", status="open", layer="catalog"):
    """layer='student' marks a finding that only exists because a student record
    was loaded; those rows never enter the public catalog tables."""
    _oq_seq[0] += 1
    open_questions.append(OrderedDict([
        ("question_id", "OQ-%03d" % _oq_seq[0]),
        ("topic", topic),
        ("why_it_matters", why),
        ("blocks_what", blocks),
        ("who_to_ask", who),
        ("status", status),
        ("_layer", layer),
    ]))


# --------------------------------------------------------------------- utilities

SUP = re.compile(r"<sup>.*?</sup>", re.S)
EDITION_RE = re.compile(r"(20\d\d-20\d\d)\s+Academic Catalog")


def edition_of(page):
    """The catalog edition a page belongs to, read from the page itself.

    This is deliberately not a build constant: after a partial re-scrape some
    subject pages will be from a newer edition than others, and prereq_source_year
    has to say which edition's prerequisite rules a given row reflects."""
    m = EDITION_RE.search(page)
    return m.group(1) if m else "UNVERIFIED"


def text_of(fragment, drop_sup=False):
    """Footnote superscripts are markup, not content: drop them structurally."""
    if drop_sup:
        fragment = SUP.sub(" ", fragment)
    return WS.sub(" ", htmlmod.unescape(TAG.sub(" ", fragment))).replace(" ", " ").strip()


def load_manifest_dates():
    """url -> most recent fetch date (YYYY-MM-DD)."""
    out = {}
    if not os.path.exists(MANIFEST):
        return out
    with open(MANIFEST, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if str(row["http_status"]) == "200":
                out[row["url"]] = row["fetched_at"][:10]
    return out


VERIFIED = load_manifest_dates()


def url_for(path):
    """cache/raw/<host>/<p>/index.html -> https://<host>/<p>/"""
    rel = os.path.relpath(path, RAW).replace(os.sep, "/")
    host, _, rest = rel.partition("/")
    if rest.endswith("/index.html"):
        rest = rest[: -len("index.html")]
    elif rest == "index.html":
        rest = ""
    return "https://%s/%s" % (host, rest)


def last_verified(url):
    return VERIFIED.get(url, "")


def read(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


# ------------------------------------------------------- prerequisite expression

COURSE_TOKEN = re.compile(r"\b([A-Z]{2,5})\s*(H?\d{4,5}[A-Z]?)\b")


class PrereqError(Exception):
    pass


def tokenize_prereq(text):
    toks, i, n = [], 0, len(text)
    while i < n:
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        if ch in "()":
            toks.append((ch, ch))
            i += 1
            continue
        m = COURSE_TOKEN.match(text, i)
        if m:
            toks.append(("COURSE", "%s %s" % (m.group(1), m.group(2))))
            i = m.end()
            continue
        m = re.match(r"(?i)\b(and|or)\b", text[i:])
        if m:
            toks.append((m.group(1).upper(), m.group(1).upper()))
            i += m.end()
            continue
        m = re.match(r"[^\s()]+", text[i:])
        raise PrereqError("unrecognized token %r" % m.group(0))
    return toks


class _P(object):
    """Recursive descent: expr := term (OR term)* ; term := factor (AND factor)*"""

    def __init__(self, toks):
        self.t, self.i = toks, 0
        self.ambiguous = False

    def peek(self):
        return self.t[self.i][0] if self.i < len(self.t) else None

    def eat(self, kind):
        if self.peek() != kind:
            raise PrereqError("expected %s at %d" % (kind, self.i))
        v = self.t[self.i][1]
        self.i += 1
        return v

    def expr(self):
        terms = [self.term()]
        bare_and = [terms[0][1]]
        while self.peek() == "OR":
            self.eat("OR")
            t = self.term()
            terms.append(t)
            bare_and.append(t[1])
        if len(terms) > 1 and any(bare_and):
            # "A and B or C" with no parentheses: precedence is a guess, not a fact.
            self.ambiguous = True
        if len(terms) == 1:
            return terms[0][0]
        return ("OR", [t[0] for t in terms])

    def term(self):
        """returns (node, is_bare_and_sequence)"""
        factors = [self.factor()]
        while self.peek() == "AND":
            self.eat("AND")
            factors.append(self.factor())
        if len(factors) == 1:
            return factors[0], False
        return ("AND", factors), True

    def factor(self):
        k = self.peek()
        if k == "COURSE":
            return ("C", self.eat("COURSE"))
        if k == "(":
            self.eat("(")
            e = self.expr()
            self.eat(")")
            return e
        raise PrereqError("unexpected %r" % (k,))


def render(node, parent=None):
    kind = node[0]
    if kind == "C":
        return node[1]
    joiner = " %s " % kind
    parts = [render(c, kind) for c in node[1]]
    s = joiner.join(parts)
    if parent is not None and parent != kind:
        return "(%s)" % s
    return s


def parse_prereq(raw):
    """raw text -> (logic_string, note). logic is 'UNPARSED' when not reducible."""
    if not raw:
        return "", ""
    try:
        toks = tokenize_prereq(raw)
    except PrereqError as exc:
        return "UNPARSED", "tokenizer: %s" % exc
    if not toks:
        return "UNPARSED", "no tokens"
    try:
        p = _P(toks)
        node = p.expr()
        if p.i != len(toks):
            return "UNPARSED", "trailing tokens at %d" % p.i
    except PrereqError as exc:
        return "UNPARSED", "parser: %s" % exc
    if p.ambiguous:
        return "UNPARSED", "mixed AND/OR at one level without parentheses"
    return render(node), ""


# --------------------------------------------------------------------- courses

DETAIL = {
    "code": re.compile(r'class="text col-3 detail-code[^>]*>(.*?)</span>', re.S),
    "title": re.compile(r'class="text col-8 detail-title[^>]*>(.*?)</span>', re.S),
    "hours": re.compile(r'class="text detail-hours_html[^>]*>(.*?)</span>', re.S),
}
FIELD = {
    "prereq": re.compile(r'<span class="text detail-prereq[^>]*>(.*?)</span>\s*</div>', re.S),
    "coreq": re.compile(r'<span class="text detail-coreq[^>]*>(.*?)</span>\s*</div>', re.S),
    "pathway": re.compile(r'<span class="text detail-pathway[^>]*>(.*?)</span>\s*</div>', re.S),
    "cross": re.compile(r'<span class="text detail-cross_listed[^>]*>(.*?)</span>\s*</div>', re.S),
    "repeat": re.compile(r'<span class="text detail-repeatability[^>]*>(.*?)</span>\s*</div>', re.S),
}
PATH_AREA = re.compile(r"\b(1A|1F|5A|5F|6A|6D|\d{1,2})\s")


def strip_label(s, label):
    return re.sub(r"(?i)^\s*%s\s*:?\s*" % label, "", s).strip()


def parse_courses():
    rows, stats = [], {"subjects": 0, "courses": 0, "with_prereq": 0, "unparsed": 0}
    files = sorted(glob.glob(os.path.join(
        RAW, CATALOG_HOST,
        CONFIG["catalog"]["course_descriptions_index"].strip("/"),
        "*", "index.html")))
    for path in files:
        subj_slug = os.path.basename(os.path.dirname(path))
        page = read(path)
        url = url_for(path)
        lv = last_verified(url)          # from THIS page's manifest entry
        edition = edition_of(page)       # from THIS page's own masthead
        if edition == "UNVERIFIED":
            oq("catalog_edition",
               "The %s course-description page does not state which catalog edition it "
               "belongs to, so prereq_source_year is UNVERIFIED for every course in "
               "that subject." % subj_slug.upper(),
               "knowing which edition's prerequisites those rows reflect", "registrar")
        blocks = page.split('<div class="courseblock">')[1:]
        if not blocks:
            oq("catalog", "Subject page %s parsed to zero courses." % subj_slug,
               "every course in subject %s" % subj_slug.upper(), "rebuild/parser")
            continue
        stats["subjects"] += 1
        skipped = []
        for b in blocks:
            b = b.split('<div class="courseblock">')[0]
            mcode = DETAIL["code"].search(b)
            if not mcode:
                continue
            code = text_of(mcode.group(1))
            m = COURSE_TOKEN.match(code)
            if not m:
                # a course block whose code is not subject + four digits: real, but
                # not addressable by the course_id convention every join depends on
                skipped.append(code)
                continue
            course_id = "%s %s" % (m.group(1), m.group(2))
            subject, number = m.group(1), m.group(2)

            mt = DETAIL["title"].search(b)
            title = text_of(mt.group(1)) if mt else ""
            title = re.sub(r"^-\s*", "", title)
            title = re.sub(r"\s*\d+$", "", title).strip()

            mh = DETAIL["hours"].search(b)
            credits = ""
            if mh:
                ht = text_of(mh.group(1))
                mc = re.search(r"\(([\d.\-]+)\s+credits?\)", ht)
                credits = mc.group(1) if mc else ht.strip("()")

            mp = FIELD["prereq"].search(b)
            prereq_raw = strip_label(text_of(mp.group(1)), r"Prerequisite\(s\)") if mp else ""
            logic, note = parse_prereq(prereq_raw)
            if prereq_raw:
                stats["with_prereq"] += 1
                if logic == "UNPARSED":
                    stats["unparsed"] += 1
                    oq("prereq_logic",
                       "%s prerequisite text did not reduce to boolean logic (%s). Raw text: %s"
                       % (course_id, note, prereq_raw),
                       "any plan that routes through %s" % course_id, "registrar/department")

            mcq = FIELD["coreq"].search(b)
            coreq = strip_label(text_of(mcq.group(1)), r"Co-?requisite\(s\)") if mcq else "NA"

            paths = []
            mpa = FIELD["pathway"].search(b)
            if mpa:
                pt = strip_label(text_of(mpa.group(1)), r"Pathway Concept Area\(s\)")
                for chunk in pt.split(","):
                    ma = PATH_AREA.match(chunk.strip())
                    if ma:
                        paths.append("PATH" + ma.group(1))
            pathways = "|".join(paths) if paths else "NA"

            # The catalog course descriptions publish no enrollment restrictions
            # (major / class standing / instructor consent) -- those live in the
            # login-gated Timetable. Crosslisting and repeatability ARE published and
            # matter at registration, so they ride in the same pipe-delimited cell
            # behind an explicit ENROLLMENT:UNVERIFIED marker.
            restr = ["ENROLLMENT:UNVERIFIED"]
            mx = FIELD["cross"].search(b)
            if mx:
                xs = strip_label(text_of(mx.group(1)), r"Course Crosslist")
                restr.append("CROSSLIST:" + "+".join(
                    "%s %s" % g for g in COURSE_TOKEN.findall(xs)))
            mr = FIELD["repeat"].search(b)
            if mr:
                restr.append("REPEAT:" + strip_label(text_of(mr.group(1)), "Repeatability"))

            if re.fullmatch(r"H?\d{5}[A-Z]?", number):
                oq("catalog_typo",
                   "Catalog lists %s, a five-digit course number that does not match VT's "
                   "four-digit scheme; likely a typo on the %s page."
                   % (course_id, subject),
                   "prereq chains that reference %s" % course_id, "registrar")

            rows.append(OrderedDict([
                ("course_id", course_id),
                ("subject", subject),
                ("number", number),
                ("title", title),
                ("credits", credits),
                ("terms_offered", "UNVERIFIED"),
                ("prereq_raw", prereq_raw if prereq_raw else "NA"),
                ("prereq_logic", logic if prereq_raw else "NA"),
                ("coreq", coreq),
                ("pathways_codes", pathways),
                ("restrictions", "|".join(restr)),
                ("min_grade_note", "NA"),
                ("prereq_source_year", edition),
                ("source_url", url),
                ("last_verified", lv),
                ("confidence", "low" if logic == "UNPARSED" else "high"),
            ]))
            stats["courses"] += 1
        if skipped:
            stats["blocks_skipped_noncanonical"] = \
                stats.get("blocks_skipped_noncanonical", 0) + len(skipped)
            oq("noncanonical_course_code",
               "The %s course-description page publishes %d course block(s) whose code "
               "does not fit VT's subject + four-digit scheme (%s), so they have no "
               "course_id and are not rows in the courses tab. These are generic "
               "transfer/general-education equivalency placeholders rather than "
               "registerable courses."
               % (subj_slug.upper(), len(skipped), ", ".join(skipped[:5])),
               "nothing on a normal plan; recorded so the drop is not silent",
               "registrar")

    # de-duplicate: a handful of courses appear twice inside one subject page
    seen, uniq = set(), []
    for r in rows:
        if r["course_id"] in seen:
            continue
        seen.add(r["course_id"])
        uniq.append(r)
    stats["duplicates_dropped"] = len(rows) - len(uniq)
    uniq.sort(key=lambda r: (r["subject"], r["number"]))
    return uniq, stats


# ------------------------------------------------- program pages / courselists

NUMWORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
    "fourteen": 14, "fifteen": 15, "sixteen": 16, "eighteen": 18, "twenty": 20,
}
ROW_RE = re.compile(r'<tr class="([^"]*)">(.*?)</tr>', re.S)
CELL_RE = re.compile(r'<t[dh]([^>]*)>(.*?)</t[dh]>', re.S)
TABLE_RE = re.compile(r'<table class="sc_courselist".*?</table>', re.S)
HEADING_RE = re.compile(r"<h[2-5][^>]*>(.*?)</h[2-5]>", re.S)
GRADE_RE = re.compile(r"\b([A-D][+-]?)\s+or\s+better\b", re.I)
SELECTISH = re.compile(r"(?i)\b(select|choose|complete|take)\b")


def strip_footnotes(s):
    return re.sub(r"\s+#\s*$", "", s.strip()).strip()


def cells_of(rowhtml):
    return [(attrs, body) for attrs, body in CELL_RE.findall(rowhtml)]


def cell_with(cs, cls):
    for attrs, body in cs:
        if cls in attrs:
            return body
    return None


def codes_in(fragment):
    """Course codes in a codecol, plus how the row is shaped."""
    if fragment is None:
        return [], False, False
    indented = 'class="blockindent"' in fragment and "<div" in fragment
    andcont = bool(re.search(r"<span[^>]*class=\"blockindent\"[^>]*>\s*&amp;", fragment))
    codes = ["%s %s" % g for g in COURSE_TOKEN.findall(text_of(fragment))]
    seen, uniq = set(), []
    for c in codes:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    return uniq, indented, andcont


def clean_title(fragment):
    t = text_of(fragment or "", drop_sup=True)
    t = re.sub(r"\s*\d+(\s*,\s*[\d#]+)*\s*$", "", t)   # trailing footnote markers
    t = re.sub(r"\s*#\s*$", "", t)
    return t.strip()


def hours_of(cs):
    h = cell_with(cs, "hourscol")
    if h is None:
        return ""
    return text_of(h).strip()


def parse_footnote_grades(page):
    """{course_id: min_grade} from 'A grade of X or better is required in ...'."""
    out = {}
    for m in re.finditer(
            r"(?i)grade of\s+([A-D][+-]?)\s+or better is required in the following courses?:(.{0,900}?)(?:</p>|</li>|\.\s*<)",
            page, re.S):
        grade, blob = m.group(1).upper(), text_of(m.group(2))
        for g in COURSE_TOKEN.findall(blob):
            out["%s %s" % g] = grade
    return out


def parse_courselist(page, program_code, source_url, lv, catalog_year):
    """One program page -> (requirement rows, satisfier rows, total_credits)."""
    reqs, sats, notes = [], [], []
    total_credits = ""
    fngrades = parse_footnote_grades(page)
    seq = [0]
    by_rid = {}

    def new_req(group, desc, credits, ncourses, min_grade, kind="atomic",
                credits_from="none"):
        seq[0] += 1
        rid = "%s-R%03d" % (program_code, seq[0])
        row = OrderedDict([
            ("req_id", rid), ("program_code", program_code), ("group", group),
            ("description", desc), ("credits_required", credits),
            ("courses_required", ncourses), ("min_grade", min_grade),
            ("source_tier", "catalog"), ("req_kind", kind),
            ("_credits_from", credits_from),
            ("catalog_year", catalog_year), ("source_url", source_url),
            ("last_verified", lv),
        ])
        reqs.append(row)
        by_rid[rid] = row
        return rid

    # Only the FIRST sc_courselist table on a program page states requirements.
    # Every later table is a named menu of eligible courses ("MKTG Electives",
    # "Core Area 1: Philosophy", "Global Marketplace") that some requirement in the
    # first table draws from. Its ungoverned course rows are alternatives, not
    # requirements: counting them as requirements inflated MINOR-INTERNATIONAL-STUDIES
    # to 501 credits for an 18-credit minor.
    for tidx, tmatch in enumerate(TABLE_RE.finditer(page)):
        table = tmatch.group(0)
        # a menu table often carries no areaheader; CourseLeaf names it with the
        # heading immediately above the table instead
        heads = HEADING_RE.findall(page[:tmatch.start()])
        table_heading = text_of(heads[-1], drop_sup=True) if heads else ""
        group, subgroup = "", ""
        group_grade = "NA"
        block = None          # open "select N of the following" requirement
        last_rid = None       # requirement the next orclass row attaches to
        menu_rid = None       # synthetic "menu" requirement for a later table

        def ensure_menu(name, grade):
            name = name if name and name != "Ungrouped" else \
                (table_heading or "unnamed list")
            return new_req(
                name,
                "Course menu: %s. A list of eligible alternatives for another "
                "requirement on this page, not a requirement in itself." % name,
                "NA", "NA", grade, kind="menu")
        for cls, rowhtml in ROW_RE.findall(table):
            if "hidden" in cls:
                continue
            cs = cells_of(rowhtml)
            hours = hours_of(cs)
            codecol = cell_with(cs, "codecol")
            comment = None
            for attrs, body in cs:
                if "courselistcomment" in body or ("colspan" in attrs and codecol is None):
                    comment = text_of(body, drop_sup=True)
                    break

            if "areaheader" in cls or "areasubheader" in cls:
                if "areasubheader" in cls:
                    subgroup = comment or ""
                else:
                    group, subgroup, group_grade = comment or "", "", "NA"
                block = last_rid = menu_rid = None
                continue

            full_group = (group + (" > " + subgroup if subgroup else "")).strip(" >") or "Ungrouped"

            if codecol is None:
                if not comment:
                    continue
                comment = strip_footnotes(comment)
                low = comment.lower()
                if low.startswith("subtotal"):
                    block = last_rid = None
                    continue
                if low.startswith("total credit") or low.startswith("total hours"):
                    total_credits = hours or total_credits
                    block = last_rid = None
                    continue
                if re.search(r"(?i)(?i)\b(suspend\w*|no longer|not required|waived|discontinu\w*|cannot (be )?(complete|earn|count|declare))",
                             comment):
                    notes.append((full_group, comment))
                    continue
                mg = GRADE_RE.search(comment)
                if mg and "following courses" not in low and not SELECTISH.search(comment):
                    group_grade = mg.group(1).upper()
                    continue
                if SELECTISH.search(comment):
                    text_credits = text_courses = None
                    # anchored: "Select up to 42 credit hours to complete 120 credit
                    # hours" must yield 42, not the 120 an unanchored search finds
                    m = re.match(r"(?i)\s*(?:select|choose|complete|take)\s+"
                                 r"(?:(?:up\s+to|at\s+least|at\s+most|a\s+minimum"
                                 r"\s+of|a\s+maximum\s+of|minimum|maximum)\s+)?"
                                 r"(\d+|[a-z]+)\s+(hours?|credits?|of|from|course)",
                                 comment)
                    if m:
                        word = m.group(1).lower()
                        n = int(word) if word.isdigit() else NUMWORDS.get(word)
                        if n is not None:
                            if m.group(2).lower().startswith(("hour", "credit")):
                                text_credits = str(n)
                            else:
                                text_courses = str(n)
                    elif re.search(r"(?i)\b(?:select|choose|complete|take)\s+(one|an?)\b",
                                   comment):
                        text_courses = "1"

                    # the credit COLUMN is what the page's own subtotals add up, so it
                    # wins over prose; a disagreement belongs to the catalog, and is
                    # recorded rather than quietly reconciled
                    if hours:
                        creds = hours
                        if text_credits and text_credits != hours:
                            oq("credit_conflict",
                               "%s: '%s' states %s credit hours in its text but %s in "
                               "the credit column (group: %s). The column is used, "
                               "because the page's own subtotals add that up."
                               % (program_code, comment, text_credits, hours,
                                  full_group),
                               "credit accounting for %s" % program_code, "advisor")
                    else:
                        creds = text_credits or "NA"
                    credits_from_text_only = bool(text_credits) and not hours

                    ncourses = text_courses or ("NA" if creds != "NA" else "UNVERIFIED")
                    if ncourses == "UNVERIFIED":
                        oq("requirement_structure",
                           "%s: cannot tell how many courses or credits '%s' requires "
                           "(group: %s)." % (program_code, comment, full_group),
                           "credit accounting for %s" % program_code, "advisor")
                    if tidx > 0:
                        if menu_rid is None:
                            menu_rid = ensure_menu(full_group, group_grade)
                        block = last_rid = menu_rid
                        continue
                    rid = new_req(full_group, comment, creds, ncourses, group_grade,
                                  credits_from=("column" if hours else
                                                "text" if credits_from_text_only
                                                else "none"))
                    # only a "... of the following" list actually adopts the rows below it
                    block = rid if re.search(r"(?i)following", comment) else None
                    last_rid = rid
                    continue
                    rid = new_req(full_group, comment, creds, ncourses, group_grade)
                    # only a "... of the following" list actually adopts the rows below it
                    block = rid if re.search(r"(?i)following", comment) else None
                    last_rid = rid
                    continue
                if hours:
                    if tidx > 0:
                        if menu_rid is None:
                            menu_rid = ensure_menu(full_group, group_grade)
                        last_rid = menu_rid
                    else:
                        last_rid = new_req(full_group, comment, hours, "NA",
                                           group_grade, credits_from="column")
                    block = None
                continue

            # ---- a course row
            codes, indented, andcont = codes_in(codecol)
            if not codes:
                continue
            titlecells = [b for a, b in cs
                          if "codecol" not in a and "hourscol" not in a]
            title = clean_title(titlecells[0]) if titlecells else ""
            if "orclass" in cls:
                if last_rid:
                    for c in codes:
                        sats.append(OrderedDict([("req_id", last_rid), ("course_id", c),
                                                 ("notes", "or-alternative")]))
                continue

            if indented and block:
                for c in codes:
                    sats.append(OrderedDict([("req_id", block), ("course_id", c),
                                             ("notes", "option-list member")]))
                last_rid = block
                continue

            if tidx > 0:
                if menu_rid is None:
                    menu_rid = ensure_menu(full_group, group_grade)
                for c in codes:
                    sats.append(OrderedDict([("req_id", menu_rid), ("course_id", c),
                                             ("notes", "menu entry")]))
                last_rid = menu_rid
                block = None
                continue

            block = None
            grade = fngrades.get(codes[0], group_grade)
            mg = re.search(r"\(([A-D][+-]?)\)\s*$", title)
            if mg:
                grade = mg.group(1)
                title = title[: mg.start()].strip()
            desc = "%s %s" % (" & ".join(codes), title) if andcont else \
                   "%s %s" % (codes[0], title)
            rid = new_req(full_group, desc.strip(), hours or "NA",
                          str(len(codes)) if andcont else "1", grade)
            for c in codes:
                sats.append(OrderedDict([("req_id", rid), ("course_id", c),
                                         ("notes", "all-of" if andcont else "required")]))
            last_rid = rid
    return reqs, sats, total_credits, notes


# ------------------------------------------------- menus, ranges, credit sanity

def credit_range(value):
    """'3-4' -> ('3','4'); '6' -> ('6','6'); anything else -> ('NA','NA').

    The published column keeps the catalog's own words; these two carry the
    machine-readable bounds so a reader never has to float() a range string."""
    v = str(value).strip()
    m = re.fullmatch(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)", v)
    if m:
        return m.group(1), m.group(2)
    if re.fullmatch(r"\d+(?:\.\d+)?", v):
        return v, v
    return "NA", "NA"


def _norm(s):
    return WS.sub(" ", str(s).lower().replace("#", "")).strip(" :.-")


def link_menus(reqs, sats):
    """A later-table menu lists alternatives for some requirement in the first
    table. Where the menu's heading names exactly one such requirement, copy the
    menu's courses onto it as satisfiers so 'which of my courses count' is
    answerable. Where it names none or several, say so instead of picking."""
    by_prog = {}
    for r in reqs:
        by_prog.setdefault(r["program_code"], []).append(r)
    menu_courses = {}
    for s in sats:
        if s["notes"] == "menu entry":
            menu_courses.setdefault(s["req_id"], []).append(s["course_id"])
    linked = unlinked = 0
    loose = {}
    for code, rows in by_prog.items():
        menus = [r for r in rows if r["req_kind"] == "menu"]
        parents = [r for r in rows if r["req_kind"] != "menu"]
        for m in menus:
            needle = _norm(m["group"])
            if not needle or needle == "ungrouped":
                hits = []
            else:
                hits = [p for p in parents
                        if needle in _norm(p["description"]) or needle in _norm(p["group"])]
            if len(hits) == 1:
                for cid in menu_courses.get(m["req_id"], []):
                    sats.append(OrderedDict([
                        ("req_id", hits[0]["req_id"]), ("course_id", cid),
                        ("notes", "menu entry via %s" % m["req_id"])]))
                m["description"] += " Drawn on by %s." % hits[0]["req_id"]
                linked += 1
            else:
                unlinked += 1
                loose.setdefault(code, []).append(m)
    for code, ms in sorted(loose.items()):
        oq("menu_link",
           "%s: %d course menu(s) on the program page -- %s -- could not be matched to "
           "exactly one requirement by name, so their courses are not attached to a "
           "parent requirement. Each menu is still a queryable row of its own "
           "(req_kind = menu) with its courses in req_satisfiers; what is unverified is "
           "which requirement draws on which menu."
           % (code, len(ms), ", ".join(sorted({m["group"] for m in ms})[:6])),
           "credit accounting for %s" % code, "advisor")
    return linked, unlinked


def mark_container_blocks(reqs):
    """Decide which level of a nested requirement is the summable one.

    Pages state the same credits twice, at two levels, in two mirror-image shapes:

      PPE            'Select 9 hours in Pathways Concept 1' (prose only, no credit
                     column) over 'Pathway 1f' 6 / 'Pathway 1a' 3 (column)
      War & Society  'Select a maximum of 9 hours' 9 (column) over
                     'Select up to six hours' / 'up to six hours' (prose only)

    One rule covers both: where a container and its contents both state credits,
    the level carrying the CREDIT COLUMN is the summable one, because that is the
    column the page's own Subtotal rows add up. The prose-only level is a
    description of the same credits and becomes a block."""
    by_prog = {}
    for r in reqs:
        by_prog.setdefault(r["program_code"], []).append(r)

    def has_credits(r):
        return str(r["credits_required"]) not in ("NA", "UNVERIFIED", "")

    marked = 0
    for rows in by_prog.values():
        # only an instruction row can BE a container ("Select 9 hours in ...");
        # anything credit-bearing can be its CONTENTS ("Pathway 1f", 6)
        cand = [r for r in rows
                if r["req_kind"] == "atomic" and has_credits(r)
                and SELECTISH.match(str(r["description"]).strip())]
        evidence = [r for r in rows
                    if r["req_kind"] in ("atomic", "block") and has_credits(r)]
        for a in cand:
            for b in evidence:
                if a is b:
                    continue
                same = a["group"] == b["group"]
                a_over_b = b["group"].startswith(a["group"] + " > ")
                if not (same or a_over_b):
                    continue
                if a.get("_credits_from") == "text" and \
                        b.get("_credits_from") == "column":
                    if a["req_kind"] == "atomic":
                        a["req_kind"] = "block"
                        marked += 1
                elif a_over_b and a.get("_credits_from") == "column" and \
                        b.get("_credits_from") == "text":
                    if b["req_kind"] == "atomic" and \
                            SELECTISH.match(str(b["description"]).strip()):
                        b["req_kind"] = "block"
                        marked += 1
    return marked



# ----------------------------------------------------------------- program rows

# Filled from the config by load_config(); this default keeps the module importable.
COLLEGES = OrderedDict()
H1_RE = re.compile(r'<h1[^>]*class="page-title"[^>]*>(.*?)</h1>', re.S)
TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)


def program_code_for(path):
    slug = os.path.basename(os.path.dirname(path))
    parts = os.path.relpath(path, RAW).split(os.sep)
    if "minors" in parts:
        return "MINOR-" + slug.replace("-minor", "").upper()
    return slug.upper()


def program_name_for(page, path):
    m = H1_RE.search(page)
    if m:
        return text_of(m.group(1), drop_sup=True)
    m = TITLE_RE.search(page)
    return text_of(m.group(1)).split("|")[0].strip() if m else \
        os.path.basename(os.path.dirname(path))


def degree_type_for(name, path, page):
    if "minors" in path.split(os.sep):
        return "Minor"
    body = text_of(page[:40000])
    if re.search(r"(?i)bachelor of science", body) or re.search(r"(?i)\bB\.?S\.?\b", name):
        bs = True
    else:
        bs = False
    ba = bool(re.search(r"(?i)bachelor of arts", body)) or bool(re.search(r"(?i)\bB\.?A\.?\b", name))
    if ba and not bs:
        return "BA"
    if bs and not ba:
        return "BS"
    slug = os.path.basename(os.path.dirname(path))
    if "-ba" in slug:
        return "BA"
    if "-bs" in slug:
        return "BS"
    return "UNVERIFIED"


def program_page_paths():
    """Derived from COLLEGES so adding a college is one edit, not three.

    Colleges nest as <college>/<department>/<program>/; minors are flat."""
    base = os.path.join(RAW, CATALOG_HOST, "undergraduate")
    out = []
    for slug in COLLEGES:
        flat = any(c["slug"] == slug and c.get("flat")
                   for c in CONFIG.get("colleges", []))
        stars = ["*"] if flat else ["*", "*"]
        out.extend(sorted(glob.glob(os.path.join(base, slug, *stars, "index.html"))))
    return [p for p in out if TABLE_RE.search(read(p))]


def parse_programs(status_map):
    programs, reqs, sats, prog_notes = [], [], [], []
    for path in program_page_paths():
        page = read(path)
        url = url_for(path)
        code = program_code_for(path)
        name = program_name_for(page, path)
        parts = os.path.relpath(path, RAW).split(os.sep)
        college = next((COLLEGES[k] for k in COLLEGES if k in parts), "UNVERIFIED")
        deg = degree_type_for(name, path, page)
        lv = last_verified(url)
        r, s, total, notes = parse_courselist(page, code, url, lv, CATALOG_YEAR)
        reqs.extend(r)
        sats.extend(s)
        for grp, txt in notes:
            prog_notes.append((code, grp, txt, url, lv))

        status = status_map.get(code, "reference")
        # The edition the page itself is published under -- a fact about the page.
        # Which edition a given STUDENT's requirements are frozen at is a fact about
        # that student and lives in the student layer, never here.
        cat_year = edition_of(page)
        admission = "UNVERIFIED"
        if re.search(r"(?i)restricted major|internal transfer|change of major", page):
            admission = "restricted-UNVERIFIED"
        if deg == "Minor":
            admission = "open (minor)"

        programs.append(OrderedDict([
            ("program_code", code), ("program_name", name), ("college", college),
            ("degree_type", deg), ("catalog_year", cat_year),
            ("admission_type", admission),
            ("total_credits_required", total or "UNVERIFIED"),
            ("_status", status), ("source_url", url), ("last_verified", lv),
        ]))
        if status == "considering":
            oq("catalog_year",
               "%s: a change of major may move a student to a later catalog year "
               "(Fall 2026+), which can change core requirements, Pathways handling and "
               "credit totals. The catalog does not state which year a transfer lands in."
               % code,
               "every credit-survival comparison against %s" % code,
               "Pamplin/College advising", layer="student")
        if total in ("", None):
            oq("credit_total",
               "%s: no 'Total Credits' row found on the program page." % code,
               "graduation credit accounting for %s" % code, "advisor")
    return programs, reqs, sats, prog_notes


# --------------------------------------------------------------- admission gates

def _gate_cfg(key, default=""):
    return CONFIG.get("admission_gates", {}).get(key, default)


def _cached(url):
    path = os.path.join(RAW, url.split("://")[1])
    if os.path.isdir(path) or not os.path.splitext(path)[1]:
        path = os.path.join(path, "index.html")
    return read(path) if os.path.exists(path) else None


def parse_admission_gates(programs):
    """Build admission_gates from the two pages that actually state the gate.

    The registrar's restricted-majors table lists Pamplin once, for 'All Pamplin
    Majors', pointing at a single college-wide page -- so every Pamplin program row
    gets the same values and the same sources, rather than invented per-major
    variation. Anything the pages do not state stays UNVERIFIED."""
    rows = []
    gate_url = _gate_cfg("gate_page")
    dates_url = _gate_cfg("dates_page")
    prefix = _gate_cfg("college_name_prefix")
    if not gate_url:
        return rows, False          # this school's config declares no gate page
    pam = _cached(gate_url)
    dates = _cached(dates_url) if dates_url else None
    if not pam:
        return rows, False

    body = re.sub(r"\.[a-zA-Z_-]+ ?\{[^}]*\}", " ", text_of(pam))

    # --- GPA thresholds
    gpas = []
    mb = re.search(r"(?i)minimum business GPA of ([0-9.]+)", body)
    mo = re.search(r"(?i)minimum overall Virginia Tech GPA of ([0-9.]+)", body)
    if mb:
        gpas.append("%s business GPA" % mb.group(1))
    if mo:
        gpas.append("%s overall VT GPA" % mo.group(1))
    gpa_min = "; ".join(gpas) if gpas else "UNVERIFIED"
    # the published wording stays in gpa_min; these carry the numbers, taken from the
    # same captures rather than re-parsed back out of the prose
    gpa_business = mb.group(1) if mb else "UNVERIFIED"
    gpa_overall = mo.group(1) if mo else "UNVERIFIED"

    # --- application course requirements
    req_courses = "UNVERIFIED"
    mreq = re.search(r"(?i)Application Course Requirements(.{0,600}?)"
                     r"(?:Courses required for application|Application GPA)", body, re.S)
    if mreq:
        seg = mreq.group(1)
        codes = ["%s %s" % g for g in COURSE_TOKEN.findall(seg)]
        seen, uniq = set(), []
        for c in codes:
            if c not in seen:
                seen.add(c)
                uniq.append(c)
        grade = re.search(r"(?i)grade of ([A-D][+-]?) or better", seg)
        extra = []
        if grade:
            extra.append("each with %s or better" % grade.group(1).upper())
        if re.search(r"(?i)at least two of these courses must be taken at Virginia Tech",
                     seg):
            extra.append("at least two taken at Virginia Tech")
        if uniq:
            req_courses = "|".join(uniq) + (" (%s)" % "; ".join(extra) if extra else "")

    # --- competitive / capacity language
    notes = []
    if re.search(r"(?i)competitive review of the business GPA and overall GPA as well as "
                 r"space availability", body):
        notes.append("Competitive review of business GPA and overall GPA plus space "
                     "availability; acceptance is not guaranteed.")
    mopt = re.search(r"(?i)(BIT 2406, MGT 3404, and MKTG 3104 are not required to apply"
                     r".{0,220}?better\.)", body, re.S)
    if mopt:
        notes.append(WS.sub(" ", mopt.group(1)).strip())
    if re.search(r"(?i)Majors in Pamplin are considered .restricted", body):
        notes.insert(0, "Pamplin majors are restricted: students in another college "
                        "must meet course and GPA requirements to apply.")
    capacity = " ".join(notes) if notes else "UNVERIFIED"

    # --- application windows, from the registrar's dated table
    deadline = "UNVERIFIED"
    eligibility = ""
    if dates:
        tbls = re.findall(r"<table.*?</table>", dates, re.S)
        grid = {}
        terms = []
        for tb in tbls:
            trs = re.findall(r"<tr.*?</tr>", tb, re.S)
            if not trs:
                continue
            head = [text_of(c) for c in
                    re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", trs[0], re.S)]
            if not head or "Take Note" not in head[0]:
                continue
            terms = head[1:]
            for tr in trs[1:]:
                cells = [text_of(c) for c in
                         re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
                if cells:
                    grid[cells[0]] = cells[1:]
            break
        opens = grid.get("Change of Major Opens", [])
        due = grid.get("Deadline to Apply for Major Change", [])
        wins = []
        for i, term in enumerate(terms):
            o = opens[i] if i < len(opens) else ""
            d = due[i] if i < len(due) else ""
            if o and d:
                wins.append("%s: opens %s, deadline %s" % (term, o, d))
        if wins:
            deadline = " | ".join(wins)
        dbody = re.sub(r"\.[a-zA-Z_-]+ ?\{[^}]*\}", " ", text_of(dates))
        me = re.search(r"(?i)(Undergraduate students who have completed at least 12 "
                       r"credit hours.{0,180}?Hokie Spa)", dbody, re.S)
        if me:
            eligibility = WS.sub(" ", me.group(1)).strip() + "."

    if eligibility:
        capacity = (capacity + " " + eligibility).strip()

    src = gate_url + ("|" + dates_url if dates else "")
    lv = last_verified(gate_url) or ""
    for p in programs:
        if not p["college"].startswith(prefix) or p["degree_type"] == "Minor":
            continue
        rows.append(OrderedDict([
            ("gate_id", "GATE-%s" % p["program_code"]),
            ("program_code", p["program_code"]),
            ("gpa_min", gpa_min),
            ("derived_gpa_min_business", gpa_business),
            ("derived_gpa_min_overall", gpa_overall),
            ("required_courses", req_courses),
            ("deadline", deadline),
            ("capacity_note", capacity),
            ("source_url", src),
            ("last_verified", lv),
        ]))

    for field, value in (("gpa_min", gpa_min),
                         ("derived_gpa_min_business", gpa_business),
                         ("derived_gpa_min_overall", gpa_overall),
                         ("required_courses", req_courses),
                         ("deadline", deadline), ("capacity_note", capacity)):
        if value == "UNVERIFIED":
            oq("admission_gate",
               "admission_gates.%s could not be parsed from %s -- the page's wording "
               "has probably changed. The field stays UNVERIFIED rather than carrying "
               "a stale value." % (field, gate_url),
               "every change-of-major scenario into Pamplin", "Pamplin advising")
    return rows, True


# ---------------------------------------------------------------- seed loading

def _read_csv(fp):
    """CSV with optional leading '#' comment lines, so a seed file can explain
    itself in place -- the example record uses this to say it is fictional."""
    with open(fp, newline="", encoding="utf-8") as fh:
        lines = [ln for ln in fh if not ln.lstrip().startswith("#")]
    return [OrderedDict(r) for r in csv.DictReader(lines)]


def load_seed(name, required=True):
    fp = os.path.join(SEED, name)
    if not os.path.exists(fp):
        if required:
            print("missing seed file: %s" % fp, file=sys.stderr)
        return []
    return _read_csv(fp)


def load_student(name):
    """Rows from the loaded student layer, or [] when none is loaded."""
    if not STUDENT:
        return []
    fp = os.path.join(STUDENT, name)
    return _read_csv(fp) if os.path.exists(fp) else []


def student_out_dir():
    return os.path.join(STUDENT, "out") if STUDENT else None


def load_student_meta():
    """student/meta.json -> {"catalog_year": "...", "label": "..."} or {}."""
    global STUDENT_CATALOG_YEAR
    if not STUDENT:
        return {}
    fp = os.path.join(STUDENT, "meta.json")
    if not os.path.exists(fp):
        return {}
    with open(fp, encoding="utf-8") as fh:
        meta = json.load(fh)
    STUDENT_CATALOG_YEAR = meta.get("catalog_year", "UNVERIFIED")
    return meta


def write_csv(name, rows, header=None, outdir=None):
    fp = os.path.join(outdir or CATALOG_OUT, name)
    if not rows and not header:
        return 0
    cols = header or [k for k in rows[0].keys() if not k.startswith("_")]
    with open(fp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return len(rows)


GRADREQ_RE = re.compile(
    r'<a name="graduationrequirementstext"></a>(.*?)(?:<a name="|</div><!--end)', re.S)


def extract_program_policies(page, code, url, lv):
    """The 'Graduation Requirements' tab: program-scoped continuation rules."""
    rows = []
    m = GRADREQ_RE.search(page)
    if not m:
        return rows
    body = m.group(1)
    chunks = re.split(r"<h[23][^>]*>(.*?)</h[23]>", body)
    # chunks alternates: [pre, heading, body, heading, body, ...]
    it = iter(chunks[1:])
    for heading, blob in zip(it, it):
        head = text_of(heading, drop_sup=True)
        txt = text_of(blob, drop_sup=True)
        if not txt:
            continue
        scope = "major_continuation" if re.search(r"(?i)satisfactory progress", head) \
            else "program_graduation"
        rows.append(OrderedDict([
            ("policy_id", ""),
            ("scope", "%s:%s" % (scope, code)),
            ("description", ("%s -- %s" % (head, txt))[:1200]),
            ("source_url", url), ("last_verified", lv),
        ]))
    return rows


# --------------------------------------------------------------- pathway lookup

COS_PATHWAY4_SUBJECTS = ("BIOL", "CHEM", "GEOS", "ISC", "NEUR", "PHYS", "PSYC")


def rule_satisfiers(courses, rule, req_id):
    """auto_satisfiers rule, e.g. 'SUBJECT:ECON;LEVEL:3000-4999'."""
    parts = dict(p.split(":", 1) for p in rule.split(";") if ":" in p)
    subj = parts.get("SUBJECT")
    excluded = set(x.strip() for x in parts.get("EXCLUDE", "").split("+") if x.strip())
    lo, hi = (parts.get("LEVEL", "0-9999").split("-") + ["9999"])[:2]
    out = []
    for c in courses:
        if subj and c["subject"] != subj:
            continue
        if c["course_id"] in excluded:
            continue
        num = c["number"].lstrip("H").rstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        if not num.isdigit() or not (int(lo) <= int(num) <= int(hi)):
            continue
        out.append(OrderedDict([
            ("req_id", req_id), ("course_id", c["course_id"]),
            ("notes", "auto-selected by rule %s; the audit's own elective list was "
                      "not independently verified" % rule)]))
    return out


def pathway_satisfiers(courses, code, req_id, subjects=None):
    out = []
    for c in courses:
        if code not in c["pathways_codes"].split("|"):
            continue
        if subjects and c["subject"] not in subjects:
            continue
        out.append(OrderedDict([
            ("req_id", req_id), ("course_id", c["course_id"]),
            ("notes", "derived from courses.pathways_codes = %s" % code),
        ]))
    return out


# ---------------------------------------------------------------------- main

def catalog_is_rebuildable():
    """True when cache/raw/ holds fetched pages to parse."""
    return os.path.isdir(RAW) and any(
        f.endswith(".html") for _, _, fs in os.walk(RAW) for f in fs)


def load_catalog_csvs():
    """Read already-parsed catalog tables instead of re-parsing the HTML.

    A published clone has catalog/*.csv but no cache/raw/ -- the catalog HTML is
    the publisher's and is not redistributed. That is enough to rebuild a student
    layer against the published tables, which is the common case for anyone who
    is not re-scraping."""
    out = {}
    for name in ("courses", "programs", "requirements", "req_satisfiers"):
        fp = os.path.join(CATALOG_OUT, name + ".csv")
        out[name] = _read_csv(fp) if os.path.exists(fp) else []
    return out


def main():
    os.makedirs(CATALOG_OUT, exist_ok=True)
    report = OrderedDict()
    meta = load_student_meta()
    report["student_layer"] = STUDENT or "(none -- catalog-only build)"

    from_cache = catalog_is_rebuildable()
    if not from_cache:
        cached = load_catalog_csvs()
        if not cached["courses"]:
            sys.exit("no cache/raw/ to parse and no catalog/courses.csv to read. "
                     "Run scrape.py first, or fetch the published catalog tables.")
        if not STUDENT:
            sys.exit("no cache/raw/ to parse. The catalog tables in catalog/ are "
                     "already built; re-run scrape.py to rebuild them from source, "
                     "or pass --student to build a student layer against them.")
        print("cache/raw/ is absent -- reading the published catalog tables from "
              "catalog/ and rebuilding the student layer only")
        return main_student_only(cached, report)

    courses, cstats = parse_courses()
    report.update(cstats)
    by_id = {c["course_id"]: c for c in courses}

    # which programs a student is weighing is a fact about the student, not the
    # catalog; with no student layer every program is simply 'reference'
    status_map = {r["program_code"]: r["status"]
                  for r in load_student("program_status.csv")}
    programs, reqs, sats, prog_notes = parse_programs(status_map)
    report["container_blocks_marked"] = mark_container_blocks(reqs)
    linked, unlinked = link_menus(reqs, sats)
    report["menus_linked_to_a_requirement"] = linked
    report["menus_left_unlinked"] = unlinked

    # minors that overlap what the student has already taken become "considering"
    my_record = load_student("my_record.csv")
    taken = {r["course_id"] for r in my_record
             if r["status"] in ("completed", "in_progress")}
    sats_by_prog = {}
    req_prog = {r["req_id"]: r["program_code"] for r in reqs}
    for s in sats:
        sats_by_prog.setdefault(req_prog.get(s["req_id"], ""), set()).add(s["course_id"])
    for p in programs:
        if p["degree_type"] == "Minor" and p["_status"] == "reference":
            overlap = taken & sats_by_prog.get(p["program_code"], set())
            if overlap:
                p["_status"] = "considering"

    # program-scoped policies straight off the program pages
    policies = []
    for p in programs:
        path = os.path.join(RAW, p["source_url"].split("://")[1].rstrip("/"), "index.html")
        if os.path.exists(path):
            policies.extend(extract_program_policies(
                read(path), p["program_code"], p["source_url"], p["last_verified"]))
    for code, grp, txt, url, lv in prog_notes:
        policies.append(OrderedDict([
            ("policy_id", ""), ("scope", "program_note:%s" % code),
            ("description", "%s -- %s" % (grp, txt)),
            ("source_url", url), ("last_verified", lv)]))
    policies = [p for p in policies if p["description"].strip()]
    policies = load_seed("policies.csv") + policies
    for i, p in enumerate(policies, 1):
        p["policy_id"] = "POL-%03d" % i

    # degree-audit-sourced requirements for the current program (catalog year Fall 2024)
    audit_reqs = load_student("audit_requirements.csv")
    audit_sats = load_student("audit_satisfiers.csv")

    # the two Pathways lists the student still owes get their satisfiers enumerated
    audit_sats_all = list(audit_sats)
    for r in audit_reqs:
        rule = (r.get("auto_satisfiers") or "").strip()
        if rule:
            audit_sats_all.extend(rule_satisfiers(courses, rule, r["req_id"]))
        code = (r.get("pathway_code") or "").strip()
        if not code:
            continue
        subs = COS_PATHWAY4_SUBJECTS if r.get("cos_restricted") == "yes" else None
        add = pathway_satisfiers(courses, code, r["req_id"], subs)
        audit_sats_all.extend(add)
        if not add:
            oq("pathways", "No course in the catalog carries %s." % code,
               r["req_id"], "registrar", layer="student")

    # integrity: prerequisites that point at courses the catalog does not describe.
    # Most are graduate-only courses with no undergraduate description page, so these
    # are reported as one summary row plus a full listing in manual_lookup.md rather
    # than 200-odd rows that would bury the rest of open_questions.
    dangling_prereq = {}
    for c in courses:
        if c["prereq_raw"] == "NA":
            continue
        refs = {"%s %s" % g for g in COURSE_TOKEN.findall(c["prereq_raw"])}
        bad = sorted(r for r in refs if r not in by_id)
        if bad:
            c["confidence"] = "medium" if c["confidence"] == "high" else c["confidence"]
            for b in bad:
                dangling_prereq.setdefault(b, []).append(c["course_id"])
    if dangling_prereq:
        oq("dangling_prereq",
           "%d distinct course codes appear in prerequisite text but have no course "
           "description in the 2026-2027 undergraduate catalog, affecting %d courses. "
           "Most are graduate-only courses; a few are catalog typos (e.g. BC 55514, "
           "CHEM 36616). The full list is in manual_lookup.md. Affected course rows "
           "carry confidence = medium."
           % (len(dangling_prereq),
              len({v for vs in dangling_prereq.values() for v in vs})),
           "prerequisite chains that route through those codes", "registrar")
        write_csv("dangling_prereqs.csv",
                  [OrderedDict([("missing_course_id", k),
                                ("referenced_by", "|".join(sorted(v))),
                                ("n_referencing", len(v))])
                   for k, v in sorted(dangling_prereq.items())])
    report["dangling_prereq_codes"] = len(dangling_prereq)

    # integrity: every satisfier must name a course that exists
    missing = sorted({s["course_id"] for s in sats + audit_sats_all
                      if s["course_id"] not in by_id})
    for cid in missing:
        # 'XXXX 4964' and friends are CourseLeaf placeholders the catalog editors
        # never filled in -- a different kind of defect from a retired course, and
        # worth reporting to the registrar as such.
        if re.fullmatch(r"X{2,5}", cid.split()[0]):
            oq("catalog_placeholder",
               "%s: the program page uses this as a satisfier, but it is a CourseLeaf "
               "placeholder ('XXXX' subject) that the catalog editors never replaced "
               "with a real subject code -- not a retired course." % cid,
               "any plan that counts on %s" % cid, "registrar")
        else:
            oq("dangling_reference",
               "%s: a requirement lists it as a satisfier but no such course exists in "
               "the 2026-2027 catalog course descriptions (retired, renumbered, or a "
               "typo)." % cid,
               "any plan that counts on %s" % cid, "advisor/registrar")
    report["dangling_satisfiers"] = len(missing)
    report["catalog_placeholders"] = sum(
        1 for c in missing if re.fullmatch(r"X{2,5}", c.split()[0]))

    for r in my_record:
        if r["course_id"] not in by_id and r["credit_source"] == "VT":
            oq("record_vs_catalog",
               "%s appears on the student's record but not in the current catalog."
               % r["course_id"], "credit accounting", "registrar", layer="student")

    oq("restrictions",
       "courses.restrictions carries ENROLLMENT:UNVERIFIED on every row. VT publishes "
       "enrollment restrictions (major, class standing, instructor consent) only in the "
       "login-gated Timetable, not in the catalog course descriptions, so no course in "
       "this workbook has verified restriction data. Crosslisting and repeatability, "
       "which the catalog does publish, appear in the same cell as CROSSLIST: and "
       "REPEAT: tags.",
       "any assumption that a course is open to a given student",
       "registrar, via the Timetable of Classes")

    # 'considering' alone does not say how strong a candidate is. These two derived
    # columns do: how much of the student's completed work a program already names.
    # They are student-derived, so they live in the student layer, not in catalog/.
    overlap_rows = []
    if my_record:
        earned = {r["course_id"]: float(r["credits_earned"]) for r in my_record
                  if r["status"] == "completed"}
        req_prog2 = {r["req_id"]: r["program_code"] for r in reqs + audit_reqs}
        named = {}
        for s_ in sats + audit_sats_all:
            named.setdefault(req_prog2.get(s_["req_id"], ""), set()).add(s_["course_id"])
        for p in programs:
            hit = earned.keys() & named.get(p["program_code"], set())
            overlap_rows.append(OrderedDict([
                ("program_code", p["program_code"]),
                ("status", p["_status"]),
                ("derived_overlap_courses", str(len(hit))),
                ("derived_overlap_credits", "%g" % sum(earned[c] for c in hit)),
            ]))

    for r in reqs + audit_reqs:
        lo, hi = credit_range(r.get("credits_required", ""))
        r["derived_credits_min"], r["derived_credits_max"] = lo, hi
    for p in programs:
        lo, hi = credit_range(p.get("total_credits_required", ""))
        p["derived_credits_min"], p["derived_credits_max"] = lo, hi

    seeded_oq = load_seed("open_questions.csv")
    for q in seeded_oq:
        q["_layer"] = "catalog"
    student_oq = load_student("open_questions.csv")
    for q in student_oq:
        q["_layer"] = "student"
    seeded_oq = seeded_oq + student_oq
    for q in seeded_oq:
        # a resolved row keeps its history and names the page that settled it
        if q.get("status") == "resolved" and q.get("resolved_by"):
            q["why_it_matters"] = "RESOLVED by %s -- %s" % (q["resolved_by"],
                                                            q["why_it_matters"])
    allq = seeded_oq + open_questions
    # numbered per layer, so catalog IDs are stable whether or not a student
    # record is loaded: OQ-* is a catalog finding, SQ-* a student one
    for prefix, layer in (("OQ", "catalog"), ("SQ", "student")):
        n = 0
        for q in allq:
            if (q.get("_layer") == "student") == (layer == "student"):
                n += 1
                q["question_id"] = "%s-%03d" % (prefix, n)

    catalog_q = [q for q in allq if q.get("_layer") != "student"]
    student_q = [q for q in allq if q.get("_layer") == "student"]

    OQ_COLS = ["question_id", "topic", "why_it_matters", "blocks_what",
               "who_to_ask", "status"]
    REQ_COLS = ["req_id", "program_code", "group", "description", "credits_required",
                "courses_required", "min_grade", "source_tier", "req_kind",
                "derived_credits_min", "derived_credits_max",
                "catalog_year", "source_url", "last_verified"]

    gates, gates_live = parse_admission_gates(programs)
    if not gates_live:
        gates = load_seed("admission_gates.csv")
        oq("source_unreachable",
           "The Pamplin change-of-major page is not in cache/raw/, so admission_gates "
           "falls back to the seeded UNVERIFIED rows. Run scrape.py to fetch it.",
           "every change-of-major scenario into Pamplin", "re-run scrape.py")
    report["admission_gate_rows_parsed"] = len(gates) if gates_live else 0

    # ---------------------------------------------------------------- catalog/
    counts = OrderedDict()
    counts["courses"] = write_csv("courses.csv", courses)
    counts["programs"] = write_csv("programs.csv", programs, [
        "program_code", "program_name", "college", "degree_type", "catalog_year",
        "admission_type", "total_credits_required", "derived_credits_min",
        "derived_credits_max", "source_url", "last_verified"])
    counts["requirements"] = write_csv("requirements.csv", reqs, REQ_COLS)
    counts["req_satisfiers"] = write_csv("req_satisfiers.csv", sats,
                                         ["req_id", "course_id", "notes"])
    counts["admission_gates"] = write_csv("admission_gates.csv", gates, [
        "gate_id", "program_code", "gpa_min", "derived_gpa_min_business",
        "derived_gpa_min_overall", "required_courses", "deadline",
        "capacity_note", "source_url", "last_verified"])
    counts["policies"] = write_csv("policies.csv", policies,
                                   ["policy_id", "scope", "description",
                                    "source_url", "last_verified"])
    counts["constraints"] = write_csv("constraints.csv", load_seed("constraints.csv"))
    counts["open_questions"] = write_csv("open_questions.csv", catalog_q, OQ_COLS)

    # ---------------------------------------------------------------- student/
    scounts = OrderedDict()
    if STUDENT:
        out = student_out_dir()
        os.makedirs(out, exist_ok=True)
        scounts["my_record"] = write_csv("my_record.csv", my_record, outdir=out)
        scounts["goals"] = write_csv("goals.csv", load_student("goals.csv"),
                                     outdir=out)
        scounts["constraints"] = write_csv(
            "constraints.csv", load_student("constraints.csv"), outdir=out)
        scounts["requirements"] = write_csv("requirements.csv", audit_reqs, REQ_COLS,
                                            outdir=out)
        scounts["req_satisfiers"] = write_csv(
            "req_satisfiers.csv", audit_sats_all, ["req_id", "course_id", "notes"],
            outdir=out)
        scounts["program_candidates"] = write_csv(
            "program_candidates.csv", overlap_rows,
            ["program_code", "status", "derived_overlap_courses",
             "derived_overlap_credits"], outdir=out)
        scounts["open_questions"] = write_csv("open_questions.csv", student_q,
                                              OQ_COLS, outdir=out)

    print("\n--- parse coverage ---")
    for k, v in report.items():
        print("%-24s %s" % (k, v))
    print("\n--- catalog/ rows written ---")
    for k, v in counts.items():
        print("%-24s %s" % (k, v))
    if scounts:
        print("\n--- %s rows written ---" % os.path.relpath(student_out_dir(), ROOT))
        for k, v in scounts.items():
            print("%-24s %s" % (k, v))
    else:
        print("\nno student layer loaded -- catalog-only build")
    return counts


def main_student_only(cached, report):
    """Rebuild only the student layer, against catalog tables already on disk."""
    courses = cached["courses"]
    programs = cached["programs"]
    reqs = cached["requirements"]
    sats = cached["req_satisfiers"]

    my_record = load_student("my_record.csv")
    status_map = {r["program_code"]: r["status"]
                  for r in load_student("program_status.csv")}
    for p in programs:
        p["_status"] = status_map.get(p["program_code"], "reference")
    taken = {r["course_id"] for r in my_record
             if r["status"] in ("completed", "in_progress")}
    req_prog = {r["req_id"]: r["program_code"] for r in reqs}
    by_prog = {}
    for s_ in sats:
        by_prog.setdefault(req_prog.get(s_["req_id"], ""), set()).add(s_["course_id"])
    for p in programs:
        if p["degree_type"] == "Minor" and p["_status"] == "reference" \
                and taken & by_prog.get(p["program_code"], set()):
            p["_status"] = "considering"

    audit_reqs = load_student("audit_requirements.csv")
    audit_sats_all = list(load_student("audit_satisfiers.csv"))
    for r in audit_reqs:
        rule = (r.get("auto_satisfiers") or "").strip()
        if rule:
            audit_sats_all.extend(rule_satisfiers(courses, rule, r["req_id"]))
        code = (r.get("pathway_code") or "").strip()
        if code:
            subs = COS_PATHWAY4_SUBJECTS if r.get("cos_restricted") == "yes" else None
            audit_sats_all.extend(pathway_satisfiers(courses, code, r["req_id"], subs))
    for r in audit_reqs:
        lo, hi = credit_range(r.get("credits_required", ""))
        r["derived_credits_min"], r["derived_credits_max"] = lo, hi

    earned = {r["course_id"]: float(r["credits_earned"]) for r in my_record
              if r["status"] == "completed"}
    req_prog2 = dict(req_prog)
    req_prog2.update({r["req_id"]: r["program_code"] for r in audit_reqs})
    named = {}
    for s_ in sats + audit_sats_all:
        named.setdefault(req_prog2.get(s_["req_id"], ""), set()).add(s_["course_id"])
    overlap_rows = [OrderedDict([
        ("program_code", p["program_code"]), ("status", p["_status"]),
        ("derived_overlap_courses", str(len(earned.keys() & named.get(
            p["program_code"], set())))),
        ("derived_overlap_credits", "%g" % sum(
            earned[c] for c in earned.keys() & named.get(p["program_code"], set()))),
    ]) for p in programs]

    student_q = load_student("open_questions.csv")
    for i, q in enumerate(student_q, 1):
        q["question_id"] = "SQ-%03d" % i

    out = student_out_dir()
    os.makedirs(out, exist_ok=True)
    REQ_COLS = ["req_id", "program_code", "group", "description", "credits_required",
                "courses_required", "min_grade", "source_tier", "req_kind",
                "derived_credits_min", "derived_credits_max",
                "catalog_year", "source_url", "last_verified"]
    counts = OrderedDict()
    counts["my_record"] = write_csv("my_record.csv", my_record, outdir=out)
    counts["goals"] = write_csv("goals.csv", load_student("goals.csv"), outdir=out)
    counts["constraints"] = write_csv("constraints.csv",
                                      load_student("constraints.csv"), outdir=out)
    counts["requirements"] = write_csv("requirements.csv", audit_reqs, REQ_COLS,
                                       outdir=out)
    counts["req_satisfiers"] = write_csv("req_satisfiers.csv", audit_sats_all,
                                         ["req_id", "course_id", "notes"], outdir=out)
    counts["program_candidates"] = write_csv(
        "program_candidates.csv", overlap_rows,
        ["program_code", "status", "derived_overlap_courses",
         "derived_overlap_credits"], outdir=out)
    counts["open_questions"] = write_csv(
        "open_questions.csv", student_q,
        ["question_id", "topic", "why_it_matters", "blocks_what", "who_to_ask",
         "status"], outdir=out)
    print("\n--- %s rows written ---" % os.path.relpath(out, ROOT))
    for k, v in counts.items():
        print("%-24s %s" % (k, v))
    return counts


def resolve_student(arg):
    """--student PATH, or auto-detect student/ when it holds a record.

    A fresh clone has no student/ directory at all, so the default is a
    catalog-only build -- which is the mode the public dataset ships in."""
    if arg:
        if arg.lower() in ("none", "no", "off"):
            return None
        path = arg if os.path.isabs(arg) else os.path.join(ROOT, arg)
        if not os.path.isdir(path):
            sys.exit("no such student layer: %s" % path)
        if not os.path.exists(os.path.join(path, "my_record.csv")):
            sys.exit("%s has no my_record.csv" % path)
        return path
    default = os.path.join(ROOT, "student")
    if os.path.exists(os.path.join(default, "my_record.csv")):
        return default
    return None


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--student", default=None,
                    help="path to a student layer (e.g. student/example), or "
                         "'none' to force a catalog-only build")
    ap.add_argument("--config", default=None,
                    help="school configuration YAML (default: config/vt.yaml)")
    args = ap.parse_args()
    cfg = load_config(args.config)
    print("config: %s" % cfg["school"]["name"])
    STUDENT = resolve_student(args.student)
    print("student layer: %s" % (STUDENT or "(none -- catalog-only build)"))
    main()
