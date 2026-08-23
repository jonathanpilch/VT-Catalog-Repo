#!/usr/bin/env python3
"""
make_public.py -- assemble the shipping tree, then prove it is clean.

Copies an ALLOWLIST of paths into ../vtcatalog-public/. An allowlist, not a
denylist: anything not named here does not ship. A denylist fails silently the
first time someone adds a file nobody thought to exclude, and this repository
grew out of one person's degree audit -- the failure mode is a transcript leak.

Then it scans the assembled tree for personal data and exits non-zero on any hit.

    python scripts/make_public.py                # assemble and scan
    python scripts/make_public.py --scan-only .  # scan a tree in place (CI)
"""

import argparse
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(os.path.dirname(ROOT), "vtcatalog-public")

# --------------------------------------------------------------------- allowlist

ALLOW_FILES = [
    "README.md", "LICENSE", "DATA_LICENSE", "requirements.txt", ".gitignore",
    "scrape.py", "parse.py", "build.py", "focus.py", "manual_lookup.py",
    "verify.py",
    "cache/manifest.csv",
]
ALLOW_TREES = [
    "catalog",            # the derived tables -- facts, no student data
    "seed",               # catalog-level hand-authored rows
    "config",
    "docs",
    "examples",
    "scripts",
    ".github",
    "student/example",    # the fictional record only
]
# Never copied even from inside an allowed tree.
EXCLUDE_NAMES = {"__pycache__", ".DS_Store", "out"}
EXCLUDE_SUFFIXES = (".xlsx", ".pptx", ".pyc", ".log")


# ------------------------------------------------------------------- pii patterns

# Each entry: (label, compiled pattern, [(path_suffix, line_substring), ...] allowed).
# Exceptions are narrow on purpose -- a specific file plus a specific string.
# Broadening a pattern to make the scan pass defeats the scan.
def _p(rx):
    return re.compile(rx, re.I)


PATTERNS = [
    ("owner name", _p(r"\bjonathan\b|\bpilch\b"), []),
    ("owner email", _p(r"jonathandpilch|[\w.+-]+@gmail\.com"), []),
    ("recorded GPA", _p(r"\b2\.9[0-9]{2}\b|\b3\.0[0-9]{2}\b"), [
        # VT publishes a flat 3.0 Pamplin transfer floor; "3.000" never appears,
        # but a future edition could word it that way. No exception granted --
        # this list is empty deliberately, and stays empty unless a real hit
        # proves otherwise.
    ]),
    ("calculus course + grade token", _p(
        r"MATH\s*10?2[56]\b[^\n]{0,60}?(\bF\b|\bW\b|\bTR\b)"), [
        # The example record documents its own fictional withdrawal, and the
        # catalog's own prerequisite text pairs these course numbers with letters.
        ("student/example/my_record.csv", "MATH 1225,2025FA,withdrawn"),
        ("docs/DESIGN.md", "MATH 1026"),
    ]),
    ("outside institution", _p(r"J\s*Sargeant\s*Reynolds|\bReynolds\b|\bMTH263\b"), []),
    # Narrative backstop. Every pattern above looks for an IDENTIFIER -- a name, an
    # address, a GPA, a course paired with a grade. None of them catches a sentence
    # that simply describes one particular person's record using ordinary words and
    # a real catalog course code. That is how a stale programs.status doc reached the
    # first assembled tree: "any minor naming a course the student has completed ...
    # whose whole overlap is CINE 2054". Prose about a specific record does not
    # belong in a catalog artifact, so flag the phrasings that give it away.
    ("prose describing a specific record", _p(
        r"\bthis student\b"
        r"|whose whole overlap is"
        r"|the student has (?:completed|taken|passed|failed)"
        r"|has completed or has in progress"
        r"|the student's (?:current|next|own record|transcript)"
        r"|\bthe owner(?:'s)? (?:record|transcript|coursework)"), []),
    ("audit vocabulary", _p(r"\bECAS\b|\bDARS\b|Hokie\s*Spa"), [
        # Virginia Tech's own published policy wording, paraphrased with a link.
        # These name a university system, not a person.
        ("seed/policies.csv", "Hokie SPA's Degree Menu"),
        ("seed/policies.csv", "Hokie Spa Change of Major module"),
        ("catalog/policies.csv", "Hokie SPA's Degree Menu"),
        ("catalog/policies.csv", "Hokie Spa Change of Major module"),
        # The regex that lifts VT's eligibility sentence has to match its wording.
        ("parse.py", 'r"credit hours.{0,180}?Hokie Spa)"'),
        # "Economics (ECAS) Minor" is Virginia Tech's own published program name.
        ("catalog/programs.csv", "MINOR-ECONOMICS,Economics (ECAS) Minor"),
        # "Hokie Spa" is quoted verbatim from the registrar's change-of-major page.
        ("catalog/admission_gates.csv", "may request a new primary major on Hokie Spa"),
        # DARS names a source tier and an id prefix in the schema, not a person.
        ("docs/SCHEMA.md", "DARS-* requirement"),
        ("docs/SCHEMA.md", "'dars' came from a student's degree audit"),
        ("build.py", "DARS-* requirement"),
        ("build.py", "'dars' came from a student's degree audit"),
    ]),
    ("credit-count tell", _p(r"\b(53|55)\s+credits?\b|\b72\s+attempted\b"), [
        # VT's satisfactory-progress policy has checkpoints at 36/72/96 attempted
        # credits. "72 attempted" here is the university's rule, not a transcript.
        ("seed/policies.csv", "at 72 attempted credits"),
        ("catalog/policies.csv", "at 72 attempted credits"),
    ]),
    ("workbook or deck path", _p(r"[\w./-]+\.(xlsx|pptx)\b"), [
        # Naming the artifact build.py produces is fine; shipping one is not, and
        # the tree scan below enforces that separately.
        ("README.md", "vt_degree_planner.xlsx"),
        ("README.md", "vt_degree_planner_focused.xlsx"),
        (".gitignore", "*.xlsx"),
        (".gitignore", "~$*.xlsx"),
        (".gitignore", "*.pptx"),
        (".gitignore", "~$*.pptx"),
        ("build.py", "vt_degree_planner.xlsx"),
        ("build.py", "vt_degree_planner_focused.xlsx"),
        ("focus.py", "vt_degree_planner.xlsx"),
        ("focus.py", "vt_degree_planner_focused.xlsx"),
        ("verify.py", "vt_degree_planner.xlsx"),
        ("verify.py", "vt_degree_planner_focused.xlsx"),
        ("docs/SCHEMA.md", "vt_degree_planner"),
        (".github/workflows/verify.yml", "xlsx"),
        ("docs/history/2026-08-21-review-fixes.md", "vt_degree_planner.xlsx"),
        ("docs/history/2026-08-22-add-clahs.md", "vt_degree_planner.xlsx"),
        ("catalog/manual_lookup.md", "vt_degree_planner"),
        ("scrape.py", "back vt_degree_planner.xlsx"),
    ]),
    ("raw cache path", _p(r"cache/raw/"), [
        # Referring to the directory is necessary; shipping it is what matters.
        ("README.md", "cache/raw/"), ("DATA_LICENSE", "cache/raw/"),
        ("docs/DESIGN.md", "cache/raw/"), (".gitignore", "cache/raw/"),
        ("scrape.py", "cache/raw/"), ("parse.py", "cache/raw/"),
        ("scripts/make_public.py", "cache/raw/"),
        ("catalog/open_questions.csv", "cache/raw/"),
        ("catalog/manual_lookup.md", "cache/raw/"),
        ("docs/SCHEMA.md", "cache/raw/"),
        ("build.py", "cache/raw/"),
        (".github/workflows/verify.yml", "cache/raw/"),
        # The manifest's whole job is recording where each page was cached; every
        # row's cache_path column is a cache/raw/ path by construction.
        ("cache/manifest.csv", "cache/raw/"),
        ("docs/history/2026-08-21-review-fixes.md", "cache/raw/"),
        ("docs/history/2026-08-22-add-clahs.md", "cache/raw/"),
    ]),
]

TEXT_SUFFIXES = (".py", ".md", ".csv", ".yaml", ".yml", ".json", ".txt", ".cfg",
                 ".toml", ".gitignore", "")


# This file defines the patterns, so it necessarily contains them. Scanning it
# would flag its own source every time. Nothing else is exempt wholesale.
SELF = "scripts/make_public.py"


def allowed(rel, line, exceptions):
    rel = rel.replace(os.sep, "/")
    if rel.endswith(SELF):
        return True
    return any(rel.endswith(path) and frag in line for path, frag in exceptions)


def scan(tree):
    hits = []
    for dirpath, dirnames, filenames in os.walk(tree):
        dirnames[:] = [d for d in dirnames
                       if d not in EXCLUDE_NAMES and d not in (".git", ".venv")]
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, tree)
            if fn.endswith((".xlsx", ".pptx")):
                hits.append((rel, 0, "binary artifact", fn))
                continue
            if not (fn.endswith(TEXT_SUFFIXES) or "." not in fn):
                continue
            try:
                with open(fp, encoding="utf-8", errors="replace") as fh:
                    for n, line in enumerate(fh, 1):
                        for label, rx, exceptions in PATTERNS:
                            if rx.search(line) and not allowed(rel, line, exceptions):
                                hits.append((rel, n, label, line.strip()[:150]))
            except OSError:
                continue
    return hits


def structural_checks(tree):
    """Things that must not exist in the tree at all."""
    bad = []
    if os.path.isdir(os.path.join(tree, "cache", "raw")):
        bad.append("cache/raw/ is present")
    for dirpath, dirnames, filenames in os.walk(tree):
        dirnames[:] = [d for d in dirnames if d not in (".git", ".venv")]
        for fn in filenames:
            if fn.endswith((".xlsx", ".pptx")):
                bad.append(os.path.relpath(os.path.join(dirpath, fn), tree))
    for entry in os.listdir(os.path.join(tree, "student")) \
            if os.path.isdir(os.path.join(tree, "student")) else []:
        if entry != "example":
            bad.append("student/%s ships (only student/example may)" % entry)
    return bad


def copy_tree():
    if os.path.exists(DEST):
        shutil.rmtree(DEST)
    os.makedirs(DEST)
    n = 0
    for rel in ALLOW_FILES:
        src = os.path.join(ROOT, rel)
        if not os.path.exists(src):
            print("  missing (skipped): %s" % rel)
            continue
        dst = os.path.join(DEST, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        n += 1
    for tree in ALLOW_TREES:
        src = os.path.join(ROOT, tree)
        if not os.path.isdir(src):
            print("  missing (skipped): %s/" % tree)
            continue
        for dirpath, dirnames, filenames in os.walk(src):
            dirnames[:] = [d for d in dirnames if d not in EXCLUDE_NAMES]
            for fn in filenames:
                if fn in EXCLUDE_NAMES or fn.endswith(EXCLUDE_SUFFIXES):
                    continue
                s = os.path.join(dirpath, fn)
                rel = os.path.relpath(s, ROOT)
                d = os.path.join(DEST, rel)
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copy2(s, d)
                n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scan-only", metavar="TREE", default=None,
                    help="scan an existing tree instead of assembling one")
    args = ap.parse_args()

    if args.scan_only:
        tree = os.path.abspath(args.scan_only)
        print("scanning %s (no copy)" % tree)
    else:
        print("assembling %s" % DEST)
        print("  %d files copied from the allowlist" % copy_tree())
        tree = DEST

    problems = structural_checks(tree)
    hits = scan(tree)

    if problems:
        print("\nSTRUCTURAL PROBLEMS (%d):" % len(problems))
        for p in problems:
            print("  %s" % p)
    if hits:
        print("\nPII SCAN HITS (%d):" % len(hits))
        for rel, n, label, text in hits:
            print("  %s:%s  [%s]  %s" % (rel, n, label, text))

    if problems or hits:
        print("\nFAIL -- tree is not clean. Fix each hit, or add a narrowly-scoped "
              "exception in PATTERNS with a comment saying why.")
        return 1
    print("\nOK -- tree is clean (%d patterns checked, no hits)." % len(PATTERNS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
