#!/usr/bin/env python3
"""A requirement you can satisfy is not the same as a course you can register for."""
import csv, os
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "catalog")
courses = {r["course_id"]: r for r in csv.DictReader(open(C + "/courses.csv"))}
sats = list(csv.DictReader(open(C + "/req_satisfiers.csv")))
reqs = {r["req_id"]: r for r in csv.DictReader(open(C + "/requirements.csv"))}

econ = courses["ECON 3104"]
print("ECON 3104 prerequisite (%s edition): %s" % (econ["prereq_source_year"],
                                                   econ["prereq_raw"]))
print("  parsed: %s" % econ["prereq_logic"])
print("  source: %s\n" % econ["source_url"])

accepts = {reqs[s["req_id"]]["program_code"] for s in sats
           if s["course_id"] == "MATH 1026" and s["req_id"] in reqs}
print("%d programs accept MATH 1026 for a requirement, but it does not appear in"
      % len(accepts))
print("ECON 3104's prerequisite. Satisfying the requirement that way still leaves")
print("ECON 3104 unregisterable. First five: %s" % ", ".join(sorted(accepts)[:5]))
