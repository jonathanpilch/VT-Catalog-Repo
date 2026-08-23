#!/usr/bin/env python3
"""
focus.py -- vt_degree_planner.xlsx -> vt_degree_planner_focused.xlsx

Identical schema, same rows everywhere except `courses`, which is filtered to
courses that actually matter to a decision:

  * anything named by a req_satisfiers row for any program in `programs`
  * everything on the student's record
  * anything reachable from those by following prerequisites transitively --
    a course you cannot take is as blocking as one you have not taken

Derived from the full workbook, never from the CSVs, so the two builds cannot
drift apart. Nothing is thrown away to produce it: the complete dataset is still
vt_degree_planner.xlsx.
"""

import os
import re
import sys

from openpyxl import load_workbook

import build as buildmod

ROOT = os.path.dirname(os.path.abspath(__file__))
FULL = os.path.join(ROOT, "vt_degree_planner.xlsx")
OUT = os.path.join(ROOT, "vt_degree_planner_focused.xlsx")
COURSE_TOKEN = re.compile(r"\b[A-Z]{2,5} H?\d{4,5}[A-Z]?\b")


def sheet_rows(wb, name):
    """Missing sheet -> empty. A catalog-only workbook has no student tabs."""
    if name not in wb.sheetnames:
        return [], []
    ws = wb[name]
    rows = ws.iter_rows(values_only=True)
    header = [c if c is not None else "" for c in next(rows)]
    out = []
    for r in rows:
        if r is None or all(c is None for c in r):
            continue
        out.append(["" if c is None else c for c in r])
    return header, out


def main():
    if not os.path.exists(FULL):
        print("run build.py first", file=sys.stderr)
        return 1
    wb = load_workbook(FULL, read_only=True)

    ch, courses = sheet_rows(wb, "courses")
    ci = {k: i for i, k in enumerate(ch)}
    by_id = {r[ci["course_id"]]: r for r in courses}

    keep = set()
    _, sats = sheet_rows(wb, "req_satisfiers")
    keep.update(r[1] for r in sats)
    rh, rec = sheet_rows(wb, "my_record")
    if rh:
        keep.update(r[rh.index("course_id")] for r in rec)

    # walk prerequisites transitively: a blocked prerequisite blocks the plan
    frontier, depth = set(keep), 0
    while frontier:
        depth += 1
        nxt = set()
        for cid in frontier:
            row = by_id.get(cid)
            if not row:
                continue
            raw = str(row[ci["prereq_raw"]] or "")
            if raw == "NA":
                continue
            for m in COURSE_TOKEN.findall(raw):
                if m not in keep:
                    nxt.add(m)
        keep.update(nxt)
        frontier = nxt
        if depth > 25:
            break

    focused = [r for r in courses if r[ci["course_id"]] in keep]

    wbo = buildmod.Workbook()
    wbo.remove(wbo.active)
    readme = [list(r) for r in buildmod.README_ROWS[1:]]
    readme.append(["scale", "this_file",
                   "FOCUSED BUILD. courses is filtered to %d of %d rows: everything named "
                   "by a req_satisfiers row, everything on my_record, and every course "
                   "reachable from those through prerequisites. All other tabs are "
                   "identical to vt_degree_planner.xlsx." % (len(focused), len(courses))])
    buildmod.add_sheet(wbo, "_README", list(buildmod.README_ROWS[0]), readme,
                       widths={"section": 16, "key": 26, "value": 110})

    counts = {}
    for title, _, _source in buildmod.TABS:
        if title not in wb.sheetnames:
            continue
        header, rows = sheet_rows(wb, title)
        if title == "courses":
            rows = focused
        buildmod.add_sheet(wbo, title, header, rows)
        counts[title] = len(rows)

    wbo.save(OUT)
    print("wrote %s" % OUT)
    print("  courses filtered %d -> %d" % (len(courses), len(focused)))
    for k, v in counts.items():
        print("  %-18s %6d rows" % (k, v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
