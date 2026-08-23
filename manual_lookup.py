#!/usr/bin/env python3
"""
manual_lookup.py -- data/*.csv + cache/manifest.csv -> manual_lookup.md

Generated, not hand-written, so it cannot drift from the workbook. Everything the
pipeline could not settle on its own ends up here as a checklist item.
"""

import csv
import os
import re
from collections import OrderedDict, defaultdict
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog")
STUDENT_OUT = None       # set from --student
OUT = None               # decided once the layer is known


def _read(fp):
    if not os.path.exists(fp):
        return []
    with open(fp, newline="", encoding="utf-8") as fh:
        return [OrderedDict(r) for r in csv.DictReader(fh)]


def rows(name):
    """Catalog rows plus the loaded student's rows, if any."""
    out = _read(os.path.join(CATALOG, name))
    if STUDENT_OUT:
        out = out + _read(os.path.join(STUDENT_OUT, name))
    return out


def main():
    courses = {c["course_id"]: c for c in rows("courses.csv")}
    reqs = rows("requirements.csv")
    sats = rows("req_satisfiers.csv")
    programs = {p["program_code"]: p for p in rows("programs.csv")}
    questions = rows("open_questions.csv")
    dangling = rows("dangling_prereqs.csv")

    by_req = defaultdict(list)
    for s in sats:
        by_req[s["req_id"]].append(s["course_id"])
    req_by_id = {r["req_id"]: r for r in reqs}

    failed = []
    mf = os.path.join(ROOT, "cache", "manifest.csv")
    if os.path.exists(mf):
        with open(mf, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if str(r["http_status"]) != "200":
                    failed.append((r["url"], r["http_status"]))

    n_ok = 0
    if os.path.exists(mf):
        with open(mf, newline="", encoding="utf-8") as fh:
            n_ok = sum(1 for r in csv.DictReader(fh) if str(r["http_status"]) == "200")

    L = []
    w = L.append
    w("# Manual lookup checklist")
    w("")
    w("Generated %s by `manual_lookup.py`. Every item here is a field the pipeline "
      "could not settle from a fetched page. Re-run the generator after any of them "
      "is resolved and the item will disappear from the list only once the underlying "
      "data changes -- the checklist is derived, not stateful." % date.today())
    w("")

    # ---------------------------------------------------------------- timetable
    w("## 1. Timetable of Classes -- offering terms")
    w("")
    w("The Timetable is login-gated and was deliberately not scraped, so **every** "
      "`terms_offered` cell in `courses` reads `UNVERIFIED` (%d rows). Checking all of "
      "them is pointless; these are the ones a degree plan is most likely to turn on. "
      "Look each up at <https://selfservice.banner.vt.edu/ssb/HZSKVTSC.P_ProcRequest>."
      % len(courses))
    w("")
    # the critical path is whatever the loaded record still owes, walked back
    # through prerequisites -- not a list baked into the generator
    critical = []
    if STUDENT_OUT:
        done = {r["course_id"] for r in _read(os.path.join(STUDENT_OUT,
                                                           "my_record.csv"))
                if r["status"] in ("completed", "in_progress")}
        owed = [r for r in _read(os.path.join(STUDENT_OUT, "requirements.csv"))
                if r["group"] != "Satisfied"]
        owed_ids = {r["req_id"] for r in owed}
        want = [s["course_id"] for s in
                _read(os.path.join(STUDENT_OUT, "req_satisfiers.csv"))
                if s["req_id"] in owed_ids
                and "auto-selected" not in s["notes"]
                and "derived from" not in s["notes"]]
        seen = set()
        frontier = [c for c in want if c not in done]
        while frontier:
            cid = frontier.pop(0)
            if cid in seen or cid in done:
                continue
            seen.add(cid)
            c = courses.get(cid)
            if c and c["prereq_raw"] != "NA":
                frontier.extend(m for m in
                                re.findall(r"\b[A-Z]{2,5} H?\d{4,5}[A-Z]?\b",
                                           c["prereq_raw"]))
        critical = sorted(seen)

    if critical:
        w("### 1a. Critical path -- check these first")
        w("")
        w("Every course a still-outstanding requirement names, plus everything those "
          "courses need as prerequisites, minus what the record already shows as done.")
        w("")
        for cid in critical:
            c = courses.get(cid)
            if not c:
                continue
            w("- [ ] **%s** %s (%s cr) -- prereq: `%s`" %
              (cid, c["title"], c["credits"], c["prereq_raw"]))
        w("")

    # any outstanding requirement whose satisfiers were enumerated wholesale
    bulk = [(r["req_id"], r["description"][:70]) for r in reqs
            if len(by_req.get(r["req_id"], [])) >= 20]
    for n, (rid, label) in enumerate(sorted(bulk), start=ord("b")):
        ids = sorted(set(by_req.get(rid, [])))
        if not ids:
            continue
        w("### 1%s. %s (`%s`, %d candidates)" % (chr(n), label, rid, len(ids)))
        w("")
        w("- [ ] Pull the offering terms for the candidates below, then pick from what "
          "is actually scheduled. Full rows with credits and prerequisites are in the "
          "`courses` tab; the requirement's own row is `%s` in `requirements`." % rid)
        w("")
        w("  " + ", ".join("`%s`" % i for i in ids))
        w("")

    # ------------------------------------------------------- unreachable sources
    w("## 2. Sources")
    w("")
    if failed:
        w("`ERR:*` means the host never answered from the build machine; a `404` means "
          "the URL does not exist. Re-run `scrape.py` after fixing either.")
        w("")
        seen = set()
        for url, status in failed:
            if url in seen:
                continue
            seen.add(url)
            w("- [ ] `%s` (last attempt: %s)" % (url, status))
        w("")
    else:
        w("Every URL in the scrape plan fetched successfully -- %d of %d, no failures "
          "outstanding. (An earlier build reported registrar.vt.edu, econ.vt.edu and "
          "pamplin.vt.edu as dead hosts; they were not. Those hosts publish AAAA "
          "records and the build machine's IPv6 route to VT was black-holed, so every "
          "request hung until the read timeout while catalog.vt.edu -- which has no "
          "AAAA record -- worked fine. `scrape.py` now prefers IPv4.)"
          % (n_ok, n_ok + len(failed)))
        w("")

    unresolved = [q for q in questions
                  if q["topic"] == "source_unreachable" and q["status"] != "resolved"]
    resolved = [q for q in questions
                if q["topic"] == "source_unreachable" and q["status"] == "resolved"]
    if resolved:
        w("Resolved since the last build:")
        w("")
        for q in resolved:
            w("- [x] **%s** -- %s" % (q["question_id"], q["why_it_matters"]))
        w("")
    if unresolved:
        w("Still missing, and why it matters:")
        w("")
        for q in unresolved:
            w("- [ ] **%s** -- %s _(blocks: %s)_"
              % (q["question_id"], q["why_it_matters"], q["blocks_what"]))
        w("")

    # ------------------------------------------------------------ advisor agenda
    w("## 3. Advisor agenda -- open questions")
    w("")
    # a resolved question is history, not an action item -- it belongs in section 2
    # with a ticked box and nowhere else
    agenda = [q for q in questions if q["status"] != "resolved"]
    w("The full list lives in the `open_questions` tab (%d rows, of which %d are still "
      "open; the %d resolved ones appear in section 2 and are not repeated here). "
      "Grouped by who can answer it:"
      % (len(questions), len(agenda), len(questions) - len(agenda)))
    w("")
    byperson = defaultdict(list)
    for q in agenda:
        byperson[q["who_to_ask"]].append(q)
    priority = ["economics undergraduate advisor", "economics department head / registrar",
                "Pamplin undergraduate advising", "academic advisor", "university registrar"]
    order = [p for p in priority if p in byperson] + \
            [p for p in sorted(byperson) if p not in priority]
    for person in order:
        qs = byperson[person]
        w("### %s (%d)" % (person, len(qs)))
        w("")
        shown = [q for q in qs if not q["topic"].startswith(
            ("prereq_logic", "requirement_structure", "dangling", "catalog_typo",
             "catalog_year"))]
        for q in shown[:20]:
            w("- [ ] **%s** (`%s`) -- %s" %
              (q["question_id"], q["topic"], q["why_it_matters"]))
        bulk = len(qs) - len(shown)
        if bulk:
            w("- [ ] %d further machine-generated rows for this person (unparsed "
              "prerequisites, ambiguous requirement blocks, retired course codes, "
              "catalog-year unknowns). See the `open_questions` tab -- they do not "
              "need to be walked through one at a time." % bulk)
        w("")

    # --------------------------------------------------------- catalog data bugs
    w("## 4. Catalog data errors worth reporting")
    w("")
    holders = [q for q in questions if q["topic"] == "catalog_placeholder"]
    if holders:
        w("Unfilled CourseLeaf placeholders. These appear on program pages as though "
          "they were courses, but the subject code is literally `XXXX`/`XXX` -- the "
          "catalog editors never substituted a real subject. They are a different "
          "defect from a retired course and are tracked under their own "
          "`catalog_placeholder` topic in `open_questions`:")
        w("")
        for q in holders:
            w("- [ ] %s" % q["why_it_matters"])
        w("")

    typos = [q for q in questions if q["topic"] == "catalog_typo"]
    if typos:
        w("Course codes published with five digits, which VT's own four-digit scheme "
          "does not allow:")
        w("")
        for q in typos:
            w("- [ ] %s" % q["why_it_matters"])
        w("")
    if dangling:
        w("%d course codes appear in prerequisite text but have no course description "
          "in the 2026-2027 undergraduate catalog. Most are graduate-only courses, which "
          "is expected; a handful are typos. Courses whose prerequisites reference one of "
          "these carry `confidence = medium` in the `courses` tab. Full list:" %
          len(dangling))
        w("")
        w("| missing code | referenced by |")
        w("| --- | --- |")
        for d in dangling:
            refs = d["referenced_by"].split("|")
            w("| `%s` | %s |" % (d["missing_course_id"],
                                 ", ".join("`%s`" % r for r in refs[:6]) +
                                 (" (+%d more)" % (len(refs) - 6) if len(refs) > 6 else "")))
        w("")

    # ------------------------------------------------------- ambiguous structure
    w("## 5. Requirement blocks the parser refused to guess at")
    w("")
    amb = [q for q in questions if q["topic"] == "requirement_structure"]
    w("The build spec says to ask rather than pick when a program page is ambiguous "
      "about whether a block is 'one of' or 'all of'. These %d blocks are stored with "
      "`courses_required = UNVERIFIED` rather than a guess." % len(amb))
    w("")
    for q in amb:
        w("- [ ] %s" % q["why_it_matters"])
    w("")

    # ------------------------------------------------------------ unparsed logic
    w("## 6. Prerequisites stored as raw text only")
    w("")
    unp = sorted(c for c, r in courses.items() if r["prereq_logic"] == "UNPARSED")
    w("%d prerequisite strings mix AND and OR at one level with no parentheses, so "
      "precedence would have been a guess. `prereq_logic` reads `UNPARSED` and "
      "`prereq_raw` carries the catalog's exact words. Only the ones on a plausible "
      "path need resolving:" % len(unp))
    w("")
    for cid in unp:
        w("- [ ] `%s` -- %s" % (cid, courses[cid]["prereq_raw"]))
    w("")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("wrote %s (%d lines)" % (OUT, len(L)))


if __name__ == "__main__":
    import argparse
    import build as buildmod
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--student", default=None,
                    help="path to a student layer; its out/ is merged in and the "
                         "checklist is written there instead of into the repo root")
    a = ap.parse_args()
    STUDENT_OUT = buildmod.resolve_student_out(a.student)
    # the checklist is an advisor agenda: with a record loaded it belongs to that
    # record's (gitignored) directory, not to the public tree
    OUT = os.path.join(STUDENT_OUT, "manual_lookup.md") if STUDENT_OUT \
        else os.path.join(CATALOG, "manual_lookup.md")
    print("student layer: %s" % (STUDENT_OUT or "(none -- catalog-only checklist)"))
    main()
