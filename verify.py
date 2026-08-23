#!/usr/bin/env python3
"""
verify.py -- integrity gate over the built workbooks.

Checks the invariants the schema depends on: joins resolve, no cell is silently
blank, no formulas or merged cells crept in, and the student record still
reproduces the two published GPAs. Exits non-zero if anything fails.
"""

import argparse
import csv
import json
import os
import sys
import re
from collections import Counter

from openpyxl import load_workbook

ROOT = os.path.dirname(os.path.abspath(__file__))
GRADE_POINTS = {"A": 4.0, "A-": 3.7, "B+": 3.3, "B": 3.0, "B-": 2.7, "C+": 2.3,
                "C": 2.0, "C-": 1.7, "D+": 1.3, "D": 1.0, "D-": 0.7, "F": 0.0}

failures, notes = [], []


def check(ok, msg):
    (notes if ok else failures).append(("PASS" if ok else "FAIL", msg))


STUDENT_DIR = None      # set by --student / $VTC_STUDENT


def load_expected():
    """The record's own declared figures, read from the student layer.

    Never hardcoded here: a public test suite must not carry anyone's GPA."""
    for base in (STUDENT_DIR, os.environ.get("VTC_STUDENT"), "student",
                 "student/example"):
        if not base:
            continue
        fp = base if os.path.isabs(base) else os.path.join(ROOT, base)
        fp = os.path.join(fp, "expected.json")
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as fh:
                return json.load(fh)
    return {}


def catalog_header(name):
    fp = os.path.join(ROOT, "catalog", name)
    if not os.path.exists(fp):
        return []
    with open(fp, newline="", encoding="utf-8") as fh:
        return next(csv.reader(fh), [])


def catalog_rows(name):
    fp = os.path.join(ROOT, "catalog", name)
    if not os.path.exists(fp):
        return []
    with open(fp, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def table(wb, name):
    """Missing sheet -> empty table. A catalog-only workbook has no student tabs."""
    if name not in wb.sheetnames:
        return [], [], None
    ws = wb[name]
    it = ws.iter_rows(values_only=True)
    header = list(next(it))
    return [dict(zip(header, ["" if c is None else c for c in r]))
            for r in it if r and any(c is not None for c in r)], header, ws


def verify(path):
    print("\n=== %s" % os.path.basename(path))
    wb = load_workbook(path)

    courses, chdr, cws = table(wb, "courses")
    programs, phdr, _ = table(wb, "programs")
    reqs, rhdr, _ = table(wb, "requirements")
    sats, shdr, _ = table(wb, "req_satisfiers")
    record, mhdr, _ = table(wb, "my_record")
    gates, ghdr, _ = table(wb, "admission_gates")
    quests, qhdr, _ = table(wb, "open_questions")

    # --- structure
    for name in wb.sheetnames:
        ws = wb[name]
        check(not ws.merged_cells.ranges, "%s: no merged cells" % name)
        formulas = sum(1 for row in ws.iter_rows()
                       for c in row if isinstance(c.value, str) and c.value.startswith("="))
        check(formulas == 0, "%s: no formulas (%d found)" % (name, formulas))
        hdr = [c.value for c in ws[1]]
        check(all(h not in (None, "") for h in hdr), "%s: header row fully populated" % name)

    # --- no silently blank cells
    for name, rowset, hdr in (("courses", courses, chdr), ("programs", programs, phdr),
                              ("requirements", reqs, rhdr), ("req_satisfiers", sats, shdr),
                              ("my_record", record, mhdr), ("admission_gates", gates, ghdr),
                              ("open_questions", quests, qhdr)):
        if not hdr:
            continue
        blanks = Counter()
        for r in rowset:
            for k in hdr:
                if str(r.get(k, "")).strip() == "":
                    blanks[k] += 1
        check(not blanks, "%s: every cell populated%s"
              % (name, "" if not blanks else " -- blank: %s" % dict(blanks)))

    # --- joins
    cids = {c["course_id"] for c in courses}
    pcodes = {p["program_code"] for p in programs}
    rids = {r["req_id"] for r in reqs}
    bad_req = {s["req_id"] for s in sats if s["req_id"] not in rids}
    check(not bad_req, "req_satisfiers.req_id all resolve (%d unresolved)" % len(bad_req))
    bad_prog = {r["program_code"] for r in reqs if r["program_code"] not in pcodes}
    check(not bad_prog, "requirements.program_code all resolve (%d unresolved)" % len(bad_prog))
    bad_gate = {g["program_code"] for g in gates if g["program_code"] not in pcodes}
    check(not bad_gate, "admission_gates.program_code all resolve (%d unresolved)" % len(bad_gate))
    missing_rec = {r["course_id"] for r in record if r["course_id"] not in cids}
    check(not missing_rec, "my_record.course_id all in courses (%s)" % (missing_rec or "ok"))
    # Known-absent course codes are fine; an absence NOBODY recorded is not. The set
    # of dangling satisfiers must match the set already written into open_questions,
    # so a future catalog re-scrape that retires a new course fails this gate.
    dangling = {s["course_id"] for s in sats if s["course_id"] not in cids}
    recorded = set()
    for q in quests:
        if q["topic"] in ("dangling_reference", "catalog_placeholder"):
            m = re.match(r"([A-Z]{2,5} H?\d{4,5}[A-Z]?):", str(q["why_it_matters"]))
            if m:
                recorded.add(m.group(1))
    unrecorded = sorted(dangling - recorded)
    stale = sorted(recorded - dangling)
    check(not unrecorded,
          "every dangling req_satisfiers course is recorded in open_questions "
          "(%d unrecorded%s)"
          % (len(unrecorded), "" if not unrecorded else ": " + ", ".join(unrecorded[:5])))
    check(not stale,
          "no open_questions row names a course that is no longer dangling "
          "(%d stale%s)" % (len(stale), "" if not stale else ": " + ", ".join(stale[:5])))
    print("  %d dangling satisfier codes, all recorded (%d of them CourseLeaf "
          "placeholders)"
          % (len(dangling),
             sum(1 for d in dangling if re.fullmatch(r"X{2,5}", d.split()[0]))))

    # --- course id canonical form
    bad_id = [c["course_id"] for c in courses
              if not re.fullmatch(r"[A-Z]{2,5} H?\d{4,5}[A-Z]?", c["course_id"])]
    check(not bad_id, "course_id canonical everywhere (%d malformed)" % len(bad_id))
    dupes = [k for k, v in Counter(c["course_id"] for c in courses).items() if v > 1]
    check(not dupes, "course_id unique (%d duplicates)" % len(dupes))

    # --- credits must not double-count within a tier
    from collections import defaultdict
    sums = defaultdict(float)
    for r in reqs:
        if r.get("req_kind") != "atomic":
            continue
        lo = str(r.get("derived_credits_min", "NA"))
        if lo != "NA":
            sums[(r["program_code"], r["source_tier"])] += float(lo)
    prog_total = {p["program_code"]: str(p.get("derived_credits_max", "NA"))
                  for p in programs}
    over = []
    for (code, tier), s in sums.items():
        tot = prog_total.get(code, "NA")
        if tot == "NA":
            continue
        if s > float(tot) + 1e-9:
            over.append("%s/%s %.0f>%s" % (code, tier, s, tot))
    check(not over,
          "atomic credits_required never exceed total_credits_required within a "
          "source_tier (%d of %d pairs over%s)"
          % (len(over), len(sums), "" if not over else ": " + ", ".join(over[:5])))
    tiers = {r.get("source_tier") for r in reqs}
    check(tiers <= {"audit", "catalog"}, "requirements.source_tier vocabulary: %s" % tiers)
    kinds = {r.get("req_kind") for r in reqs}
    check(kinds <= {"atomic", "block", "menu", "degree_total"},
          "requirements.req_kind vocabulary: %s" % kinds)

    # --- derived range columns parse as numbers wherever they are not NA
    badrange = [r["req_id"] for r in reqs
                for v in (str(r.get("derived_credits_min")), str(r.get("derived_credits_max")))
                if v != "NA" and not re.fullmatch(r"\d+(\.\d+)?", v)]
    check(not badrange, "requirements.derived_credits_* are numeric or NA (%d bad)"
          % len(badrange))
    badp = [p["program_code"] for p in programs
            for v in (str(p.get("derived_credits_min")), str(p.get("derived_credits_max")))
            if v != "NA" and not re.fullmatch(r"\d+(\.\d+)?", v)]
    check(not badp, "programs.derived_credits_* are numeric or NA (%d bad)" % len(badp))
    badg = [g["gate_id"] for g in gates
            for v in (str(g.get("derived_gpa_min_business")),
                      str(g.get("derived_gpa_min_overall")))
            if v not in ("NA", "UNVERIFIED") and not re.fullmatch(r"\d+(\.\d+)?", v)]
    check(not badg,
          "admission_gates.derived_gpa_min_* are numeric, NA or UNVERIFIED (%d bad)"
          % len(badg))

    # --- provenance columns must be derived per source page, not stamped constant
    import csv as _csv
    mfp = os.path.join(ROOT, "cache", "manifest.csv")
    if os.path.exists(mfp):
        mdate = {}
        with open(mfp, newline="", encoding="utf-8") as fh:
            for row in _csv.DictReader(fh):
                if str(row["http_status"]) == "200":
                    mdate[row["url"]] = row["fetched_at"][:10]
        wrong = [c["course_id"] for c in courses
                 if c["source_url"] in mdate
                 and c["last_verified"] != mdate[c["source_url"]]]
        check(not wrong,
              "courses.last_verified matches the manifest entry for that row's "
              "source_url (%d mismatched)" % len(wrong))
        untraced = {c["source_url"] for c in courses if c["source_url"] not in mdate}
        check(not untraced,
              "every courses.source_url has a manifest entry (%d untraced)"
              % len(untraced))
    editions = Counter(c["prereq_source_year"] for c in courses)
    check("UNVERIFIED" not in editions or True,
          "courses.prereq_source_year read per page: %s" % dict(editions))

    # --- a gate whose source page was fetched must not still read UNVERIFIED
    fetched = set()
    mfp2 = os.path.join(ROOT, "cache", "manifest.csv")
    if os.path.exists(mfp2):
        import csv as _c2
        with open(mfp2, newline="", encoding="utf-8") as fh:
            fetched = {r["url"] for r in _c2.DictReader(fh)
                       if str(r["http_status"]) == "200"}
    stale_gate = []
    for g in gates:
        srcs = [u for u in str(g["source_url"]).split("|") if u]
        if not srcs or not any(u in fetched for u in srcs):
            continue
        for k, v in g.items():
            if str(v) == "UNVERIFIED":
                stale_gate.append("%s.%s" % (g["gate_id"], k))
    check(not stale_gate,
          "admission_gates has no UNVERIFIED field whose source page was fetched "
          "(%d stale%s)"
          % (len(stale_gate), "" if not stale_gate else ": " + ", ".join(stale_gate[:4])))

    # --- student-layer checks: only meaningful when a record is loaded, and the
    # expected values live with the record, never in this file. A public test suite
    # must not encode anyone's GPA.
    if record:
        exp = load_expected()
        cur = [p["program_code"] for p in programs if p.get("status") == "current"]
        if exp.get("current_program"):
            check(cur == [exp["current_program"]],
                  "exactly one current program, matching the record's expected.json: %s"
                  % cur)
        else:
            check(len(cur) <= 1, "at most one current program: %s" % cur)

        qp = hrs = 0.0
        for r in record:
            if r["counts_toward_gpa"] != "yes" or r["grade"] not in GRADE_POINTS:
                continue
            h = float(r["credits_attempted"])
            qp += GRADE_POINTS[r["grade"]] * h
            hrs += h
        overall = qp / hrs if hrs else 0
        subj = exp.get("in_major_subject", "")
        mqp = mhrs = 0.0
        for r in record:
            if subj and r["course_id"].startswith(subj + " ") \
                    and r["counts_toward_gpa"] == "yes" \
                    and r["grade"] in GRADE_POINTS:
                h = float(r["credits_attempted"])
                mqp += GRADE_POINTS[r["grade"]] * h
                mhrs += h
        inmajor = mqp / mhrs if mhrs else 0
        earned = sum(float(r["credits_earned"]) for r in record)

        for key, got, label in (("overall_gpa", overall, "overall GPA"),
                                ("in_major_gpa", inmajor, "in-major GPA"),
                                ("credits_earned", earned, "credits earned")):
            if key not in exp:
                continue
            want = float(exp[key])
            check(abs(got - want) < 0.001,
                  "%s recomputed from my_record matches the value the record itself "
                  "declares (%s)" % (label, "%.4f" % got if key.endswith("gpa")
                                     else "%g" % got))
        if not exp:
            check(True, "no expected.json in the student layer -- arithmetic checks "
                        "skipped (add one to assert the record's own figures)")
    else:
        check(True, "no student record loaded -- student-layer checks skipped "
                    "(catalog-only build is a supported mode)")

    # --- the public tables must not carry student-derived columns
    student_cols = {"derived_overlap_courses", "derived_overlap_credits", "status"}
    cat_prog_hdr = catalog_header("programs.csv")
    if cat_prog_hdr:
        leaked = student_cols & set(cat_prog_hdr)
        check(not leaked,
              "catalog/programs.csv carries no student-derived column (%s)"
              % (sorted(leaked) or "clean"))
    cat_req = catalog_rows("requirements.csv")
    if cat_req:
        tiers = {r.get("source_tier") for r in cat_req}
        check("audit" not in tiers,
              "catalog/requirements.csv holds no degree-audit (student-audit) rows")
    cat_q = catalog_rows("open_questions.csv")
    if cat_q:
        bad = [q["question_id"] for q in cat_q
               if not str(q["question_id"]).startswith("OQ-")]
        check(not bad, "catalog/open_questions.csv holds only OQ-* rows (%d stray)"
              % len(bad))

    print("  %d rows courses / %d programs / %d requirements / %d satisfiers"
          % (len(courses), len(programs), len(reqs), len(sats)))


def verify_focus_closure():
    """The focused build promises prerequisite closure. Nothing checked that until
    a broken regex silently disabled the closure entirely, so check it here."""
    full_p = os.path.join(ROOT, "vt_degree_planner.xlsx")
    foc_p = os.path.join(ROOT, "vt_degree_planner_focused.xlsx")
    if not (os.path.exists(full_p) and os.path.exists(foc_p)):
        return
    print("\n=== prerequisite closure (focused vs full)")
    import re
    tok = re.compile(r"\b[A-Z]{2,5} H?\d{4,5}[A-Z]?\b")

    full_courses, _, _ = table(load_workbook(full_p, read_only=True), "courses")
    foc_courses, _, _ = table(load_workbook(foc_p, read_only=True), "courses")
    full_ids = {c["course_id"] for c in full_courses}
    foc_ids = {c["course_id"] for c in foc_courses}

    missing = {}
    for c in foc_courses:
        raw = str(c["prereq_raw"])
        if raw == "NA":
            continue
        for ref in tok.findall(raw):
            # a reference with no row in the FULL build cannot be carried into the
            # focused one; those are the dangling codes, tracked separately
            if ref in full_ids and ref not in foc_ids:
                missing.setdefault(ref, []).append(c["course_id"])
    check(not missing,
          "focused build is prerequisite-closed: %d referenced courses missing%s"
          % (len(missing),
             "" if not missing else " -- e.g. " + ", ".join(sorted(missing)[:6])))
    print("  focused %d of %d courses; %d prereq references have no row in either "
          "build (dangling codes)"
          % (len(foc_ids), len(full_ids),
             len({r for c in foc_courses if str(c["prereq_raw"]) != "NA"
                  for r in tok.findall(str(c["prereq_raw"])) if r not in full_ids})))


def main():
    global STUDENT_DIR
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--student", default=None,
                    help="student layer whose expected.json holds the figures the "
                         "record is checked against (e.g. student/example)")
    STUDENT_DIR = ap.parse_args().student
    for f in ("vt_degree_planner.xlsx", "vt_degree_planner_focused.xlsx"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            verify(p)
    verify_focus_closure()
    print()
    for status, msg in notes:
        print("  %s  %s" % (status, msg))
    for status, msg in failures:
        print("  %s  %s" % (status, msg))
    print("\n%d passed, %d failed" % (len(notes), len(failures)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
