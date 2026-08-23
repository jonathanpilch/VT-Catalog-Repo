# Worked example

**Question.** I need a calculus course. My program accepts `MATH 1026`. Does that
choice cost me anything later?

**Query.** ([`requirement_vs_prerequisite.py`](requirement_vs_prerequisite.py))

```python
econ = courses["ECON 3104"]                       # catalog/courses.csv
accepts = {reqs[s["req_id"]]["program_code"] for s in sats
           if s["course_id"] == "MATH 1026"}      # catalog/req_satisfiers.csv
```

**Answer.**

```
ECON 3104 prerequisite (2026-2027 edition): ECON 2005 and MATH 1226
  parsed: ECON 2005 AND MATH 1226

23 programs accept MATH 1026 for a requirement, but it does not appear in
ECON 3104's prerequisite. Satisfying the requirement that way still leaves
ECON 3104 unregisterable.
```

Yes, it costs you something. Twenty-three programs will count `MATH 1026` toward
a requirement, but `ECON 3104` is enforced against `MATH 1226` — a different
course. Take `MATH 1026` and the requirement is met and the door is shut. `ECON
3104` gates `ECON 3204` and most 4000-level economics electives.

**Source.** <https://catalog.vt.edu/course-descriptions/econ/> — fetched and
hashed in [`cache/manifest.csv`](../cache/manifest.csv), rebuildable with
`scrape.py`.

This is the whole thesis in one query: a requirement you can satisfy and a course
you can register for are different questions, answered by different fields
(`requirements.catalog_year` vs `courses.prereq_source_year`), and a dataset that
collapses them hides exactly the conflict you needed to see.
