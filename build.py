#!/usr/bin/env python3
"""
build.py -- data/*.csv -> vt_degree_planner.xlsx

The workbook is built to be read by an LLM, not by a person: one flat table per
tab, row 1 headers, every cell filled, no merged cells, no formulas, no colour
carrying meaning. The only formatting applied is a frozen header row and a bold
header font, both of which are ignorable by a reader that only sees values.
"""

import argparse
import csv
import os
import sys
from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(ROOT, "catalog")
DATA = CATALOG          # back-compat alias
STUDENT_OUT = None      # set by --student; None builds the catalog alone

# tab order matters: orientation first, then the student, then the catalog bulk
# (tab, file, where it comes from). "both" tabs are the catalog rows with the
# student's rows appended; "student" tabs vanish entirely from a catalog-only build.
TABS = [
    ("courses", "courses.csv", "catalog"),
    ("programs", "programs.csv", "catalog"),
    ("requirements", "requirements.csv", "both"),
    ("req_satisfiers", "req_satisfiers.csv", "both"),
    ("admission_gates", "admission_gates.csv", "catalog"),
    ("my_record", "my_record.csv", "student"),
    ("policies", "policies.csv", "catalog"),
    ("constraints", "constraints.csv", "both"),
    ("goals", "goals.csv", "student"),
    ("open_questions", "open_questions.csv", "both"),
]

README_ROWS = [
    ("section", "key", "value"),

    ("about", "purpose",
     "Machine-readable Virginia Tech catalog and policy data scoped to one student's "
     "degree decisions, plus that student's academic record. Optimised to be read by "
     "an LLM in a chat context, not by a human in Excel."),
    ("about", "build_date", str(date.today())),
    ("about", "catalog_edition_scraped", "2026-2027 (catalog.vt.edu)"),
    ("about", "pipeline", "scrape.py -> cache/raw/ -> parse.py -> data/*.csv -> "
                          "build.py -> this workbook; focus.py derives the focused build"),
    ("about", "scrape_coverage",
     "391 URLs in the plan, all fetching 200. cache/manifest.csv holds one row per URL "
     "with its most recent status and content hash; re-runs overwrite rather than "
     "append, so a git diff of that file shows what a catalog year actually changed."),
    ("about", "companion_files",
     "README.md (how to re-run), manual_lookup.md (what a human still has to check), "
     "cache/manifest.csv (url, timestamp, http status, content hash of every fetch)"),

    ("sources", "tier_1", "A student's degree audit -- authoritative for what THAT "
                          "student owes under their catalog year. Rows sourced from one "
                          "carry source_tier='audit', a source_url of AUDIT:<year> and "
                          "req_ids prefixed AUDIT-. They live in the student layer and "
                          "never enter catalog/."),
    ("sources", "tier_2", "catalog.vt.edu program pages -- degree structure, minimum "
                          "grades, credit totals. Fully scraped."),
    ("sources", "tier_3", "catalog.vt.edu course descriptions -- current prerequisite "
                          "enforcement. Fully scraped, all 142 subjects."),
    ("sources", "tier_4",
     "registrar.vt.edu -- academic calendar, change-of-major dates and the "
     "restricted-majors table, graduation policies, checksheets index. Fetched. The "
     "restricted-majors list is NOT at the URL the catalog policy page links to (a "
     "genuine 404); it is a table on the Change of Major Dates page. The checksheets "
     "index publishes nothing for Economics and nothing newer than 2023-24, so the "
     "minor-checksheet rendering of ECON 3104's prerequisite still cannot be compared."),
    ("sources", "tier_5",
     "pamplin.vt.edu change-of-major page -- fetched, and admission_gates is parsed "
     "from it. econ.vt.edu -- fetched, but it publishes no departmental "
     "satisfactory-progress rules, so that gap is real rather than a fetch failure. "
     "See open_questions topic=source_unreachable."),
    ("sources", "ipv6_note",
     "An earlier build recorded these hosts as unreachable. They were not: they publish "
     "AAAA records and the build machine's IPv6 route to VT was black-holed, so every "
     "request hung until timeout while catalog.vt.edu (no AAAA record) worked. "
     "scrape.py now prefers IPv4."),
    ("sources", "tier_6", "Third-party aggregators -- deliberately not used. Nothing in "
                          "this workbook comes from one."),
    ("sources", "timetable", "The VT Timetable of Classes is login-gated and was NOT "
                             "scraped. Every courses.terms_offered is UNVERIFIED."),

    ("conventions", "course_id", "'ECON 3104' -- subject, one space, number. Every join "
                                 "keys on this exact string."),
    ("conventions", "terms", "2026FA / 2027SP / 2027SU -- sortable, unambiguous."),
    ("conventions", "multi_value", "Pipe-delimited: PATH1A|PATH2. Never comma-delimited."),
    ("conventions", "empty_cell", "Empty means UNKNOWN -- nobody has established a value."),
    ("conventions", "NA", "'NA' means genuinely not applicable to this row."),
    ("conventions", "UNVERIFIED", "A value that matters but could not be traced to a "
                                  "fetched page. Every one has a row in open_questions."),
    ("conventions", "derived_", "Any derived column is prefixed derived_. There are no "
                                "spreadsheet formulas anywhere in this workbook."),
    ("conventions", "credit_ranges", "'120-125' means the catalog itself publishes a range."),
    ("conventions", "courses.restrictions",
     "Always pipe-delimited and never blank. ENROLLMENT:UNVERIFIED appears on every row "
     "-- VT publishes enrollment restrictions (major, class standing, instructor consent) "
     "only in the login-gated Timetable. CROSSLIST:<ids> and REPEAT:<limit> carry the "
     "facts the catalog does publish."),

    ("vocab", "programs.status",
     "current | considering | rejected | reference. Present only when a student layer "
     "is loaded. READ 'considering' AS 'requirements were built for it', NOT 'someone "
     "is weighing it': it is assigned by rule rather than by preference, so it sweeps "
     "in weak matches -- a program can qualify on a single overlapping course. "
     "'reference' is an extension to the spec's vocabulary: scraped for completeness, "
     "not a candidate. Rank candidates with derived_overlap_credits, not with status."),
    ("vocab", "programs.derived_overlap_*",
     "Present only when a student layer is loaded. derived_overlap_courses and "
     "derived_overlap_credits count how much of the loaded record's COMPLETED work a "
     "program already names in req_satisfiers -- the signal 'considering' does not "
     "carry. The inclusion rule counts in-progress courses too, so a program can sit "
     "at 'considering' with zero completed overlap. Pathways requirements have no "
     "enumerated satisfiers, so these counts are a floor, not a total."),
    ("vocab", "my_record.status", "completed | in_progress | planned | withdrawn | failed"),
    ("vocab", "my_record.credit_source", "VT | transfer | AP | DE"),
    ("vocab", "courses.confidence", "high (parsed cleanly from a cached catalog page) | "
                                    "medium (prereq references a course with no catalog "
                                    "description) | low (prereq text did not reduce to "
                                    "boolean logic)"),
    ("vocab", "requirements.min_grade", "A letter grade, 'NA' when the page states no "
                                        "requirement-specific minimum, or 'varies-by-course' "
                                        "when different satisfiers carry different minima "
                                        "(see req_satisfiers.notes)."),
    ("vocab", "req_satisfiers.notes", "required | all-of | or-alternative | option-list "
                                      "member | derived from courses.pathways_codes | "
                                      "auto-selected by rule"),
    ("vocab", "policies.scope", "university | catalog_year | major_change | pathways | "
                                "major_continuation:<program_code> | "
                                "program_graduation:<program_code> | "
                                "program_note:<program_code>"),

    ("provenance", "last_verified",
     "Per source page, not per build: each courses row takes the fetch date of the "
     "cache/manifest.csv entry for its own source_url. It currently shows a single "
     "value because the whole catalog was fetched in one pass; after a partial "
     "re-scrape the dates diverge and stale rows are visible. verify.py asserts the "
     "match row by row."),
    ("provenance", "prereq_source_year",
     "Read from each page's own '<year> Academic Catalog' masthead, not stamped from a "
     "build constant, so a partially re-scraped cache correctly shows some subjects on "
     "a newer edition than others. UNVERIFIED if a page states no edition."),
    ("requirements", "two_overlapping_sets",
     "When a student layer is loaded, its program may carry TWO requirement sets "
     "describing the same degree: AUDIT-* rows at the student's own catalog year, and "
     "catalog rows at the edition currently published. They overlap, and summing "
     "across both double-counts the degree."),
    ("requirements", "source_tier",
     "'audit' = a student's own degree audit; authoritative for what that student "
     "owes. 'catalog' = parsed from a catalog program page. Where both exist for one "
     "program, the catalog-tier rows are there for catalog-year comparison. NEVER sum "
     "across source_tier."),
    ("requirements", "req_kind",
     "'atomic' = a requirement whose credits stand on their own -- the ONLY rows safe "
     "to sum. 'degree_total' = a container stating the whole-degree minimum "
     "(AUDIT-R001). 'block' = credits that are the sum of child requirements. 'menu' = "
     "a named list of eligible alternatives lifted from a secondary table on the "
     "program page; carries no credits and is not a requirement."),
    ("requirements", "how_to_sum",
     "Filter to one program_code, one source_tier, and req_kind = 'atomic'; then sum "
     "derived_credits_min (or _max). verify.py asserts that this sum never exceeds the "
     "program's total_credits_required."),
    ("requirements", "menus",
     "Only the first course-list table on a program page states requirements. Later "
     "tables are menus of eligible courses; their entries are req_satisfiers of a "
     "req_kind='menu' row, not requirements. Where a menu's heading names exactly one "
     "requirement, its courses are also attached to that requirement (satisfier note "
     "'menu entry via <req_id>'); where it does not, the program gets an open_questions "
     "row rather than a guessed link."),
    ("conventions", "admission_gates.gpa_min",
     "gpa_min keeps the page's own wording ('3.0 business GPA; 3.0 overall VT GPA'), "
     "which is prose. derived_gpa_min_business and derived_gpa_min_overall carry the "
     "two numbers separately so nothing downstream has to parse that sentence."),
    ("conventions", "derived_credits_min_max",
     "credits_required and total_credits_required keep the catalog's own words, ranges "
     "included ('3-4', '120-125'). derived_credits_min and derived_credits_max carry "
     "the numeric bounds so nothing downstream has to float() a range. A single value "
     "populates both; a non-numeric value gives NA in both."),
    ("prereq", "two_columns",
     "prereq_raw is the catalog's own words; prereq_logic is the parsed boolean. Where "
     "they disagree, prereq_raw wins and the row is flagged into open_questions."),
    ("prereq", "how_often_they_differ",
     "Of 2,751 prerequisite strings: 1,213 have prereq_logic byte-identical to "
     "prereq_raw -- every one of them a single-course prerequisite, already canonical, "
     "where the 'raw wins' rule can never fire because there is nothing to disagree "
     "about. 1,482 were genuinely restructured (whitespace normalised, AND/OR "
     "upper-cased, precedence made explicit with parentheses). 56 are UNPARSED. So the "
     "guarantee is real but applies to the 1,538 non-trivial rows, not to all 2,751."),
    ("prereq", "grammar", "expr := term (OR term)* ; term := factor (AND factor)* ; "
                          "factor := course | '(' expr ')'. Parentheses are printed "
                          "explicitly wherever precedence matters."),
    ("prereq", "UNPARSED", "prereq_logic = UNPARSED means the raw text mixed AND and OR at "
                           "one level with no parentheses, so precedence would have been a "
                           "guess. 56 of 2,751 prerequisite strings are UNPARSED. Read "
                           "prereq_raw for those."),
    ("prereq", "no_memory", "No prerequisite in this workbook comes from model memory. "
                            "Every prereq_raw cell is the text of a page in cache/raw/."),

    ("catalog_year", "why_two_fields",
     "requirements.catalog_year is the year a requirement is frozen at. "
     "courses.prereq_source_year is the year whose prerequisite rules registration "
     "actually enforces. They differ on purpose: a course can satisfy an earlier "
     "requirement while carrying a 2026 prerequisite that blocks registration."),
    ("catalog_year", "change_of_major",
     "Every program the student is not currently in carries catalog_year = UNVERIFIED, "
     "because a transfer may land them in Fall 2026 or later and the catalog does not "
     "say which. Guessing would corrupt every credit-survival comparison."),
    ("catalog_year", "pathways_4_scope",
     "The Pathways 4 restriction to BIOL/CHEM/GEOS/ISC/NEUR/PHYS/PSYC is a College of "
     "Science rule. It is stored as a requirement row on the program, not as a property "
     "of the courses, so it disappears correctly in a Pamplin scenario."),

    ("scale", "courses_rows", "7,676 -- every undergraduate-catalog course in all 142 "
                              "subjects. Numbers >= 5000 are graduate-level and are kept "
                              "for completeness."),
    ("scale", "focused_build",
     "vt_degree_planner_focused.xlsx carries the identical schema with only the courses "
     "tab filtered: every course named by a req_satisfiers row for any program, every "
     "course on my_record, and -- transitively -- every course reachable from those "
     "through prerequisites, because a prerequisite you cannot take blocks the plan as "
     "surely as a requirement you have not met. All other tabs are byte-identical to "
     "the full build. Use it when the full courses tab will not fit in context. "
     "verify.py asserts the closure holds."),

    ("student_layer", "what_it_is",
     "The catalog tabs above stand alone. A student layer is optional: point "
     "parse.py at one with --student and it adds my_record, goals, its own "
     "constraints, its AUDIT-* requirement rows and a status/overlap column set on "
     "programs. With no layer loaded, none of that exists and the build is still "
     "complete and valid."),
    ("student_layer", "where_it_lives",
     "student/ is gitignored and never ships. student/example/ is committed and "
     "fictional -- invented so the pipeline is runnable by anyone who clones the "
     "repo. Any figures you see in a student tab came from whichever layer was "
     "loaded when this workbook was built."),
    ("student_layer", "id_prefixes",
     "OQ-* open questions are catalog findings; SQ-* are student-layer ones. "
     "requirements.source_tier = 'catalog' is parsed from a program page; 'audit' "
     "came from a student's degree audit and is authoritative for that student."),

    ("read_me_first", "open_questions",
     "open_questions is a deliverable, not a scratchpad. It is the advisor agenda. Read it "
     "before trusting any UNVERIFIED cell."),
    ("read_me_first", "biggest_conflict",
     "A degree requirement and a registration prerequisite are different things and can "
     "disagree. ECON 3104's published prerequisite is 'ECON 2005 and MATH 1226'; some "
     "degree requirements accept MATH 1026 as an alternative calculus course. Meeting the "
     "requirement that way can still leave a student unable to REGISTER for ECON 3104, "
     "which gates ECON 3204 and most 4000-level ECON electives. This is why "
     "requirements.catalog_year and courses.prereq_source_year are separate fields."),
    ("read_me_first", "pathway_requirements",
     "Requirement rows whose description names 'Pathway N' with no satisfier rows are "
     "satisfied by any course carrying PATHN in courses.pathways_codes. Satisfiers are "
     "enumerated wholesale only where a student layer asks for it, to keep "
     "req_satisfiers from exploding."),
]


def _read(fp):
    if not os.path.exists(fp):
        return [], []
    with open(fp, newline="", encoding="utf-8") as fh:
        r = csv.reader(fh)
        header = next(r, [])
        return header, list(r)


def resolve_student_out(arg):
    if arg and arg.lower() in ("none", "no", "off"):
        return None
    base = arg or "student"
    path = base if os.path.isabs(base) else os.path.join(ROOT, base)
    out = os.path.join(path, "out")
    if os.path.exists(os.path.join(out, "my_record.csv")):
        return out
    if arg:
        sys.exit("no built student layer at %s (run parse.py --student %s first)"
                 % (out, base))
    return None


def read_rows(name, source="catalog"):
    """Catalog rows, student rows, or the catalog's with the student's appended."""
    ch, crows = ([], []) if source == "student" else _read(os.path.join(CATALOG, name))
    if source == "catalog" or not STUDENT_OUT:
        if source == "student":
            return [], []
        if not ch:
            print("missing %s -- run parse.py first" % name, file=sys.stderr)
        return ch, crows
    sh, srows = _read(os.path.join(STUDENT_OUT, name))
    if not ch:
        return sh, srows
    if not sh:
        return ch, crows
    if sh != ch:                      # align the student rows onto catalog columns
        idx = [sh.index(c) if c in sh else None for c in ch]
        srows = [[(r[i] if i is not None and i < len(r) else "") for i in idx]
                 for r in srows]
    return ch, crows + srows


def programs_with_candidacy():
    """programs, plus the student's status/overlap columns when a record is loaded."""
    header, rows = read_rows("programs.csv", "catalog")
    if not STUDENT_OUT:
        return header, rows
    ch, crows = _read(os.path.join(STUDENT_OUT, "program_candidates.csv"))
    if not ch:
        return header, rows
    extra = [c for c in ch if c != "program_code"]
    by_code = {r[ch.index("program_code")]: r for r in crows}
    out = []
    for r in rows:
        m = by_code.get(r[header.index("program_code")])
        out.append(r + ([m[ch.index(c)] for c in extra] if m
                        else ["" for _ in extra]))
    return header + extra, out


def add_sheet(wb, title, header, rows, widths=None):
    ws = wb.create_sheet(title)
    ws.append(header)
    for row in rows:
        ws.append(row)
    for c in ws[1]:
        c.font = Font(bold=True)
        c.alignment = Alignment(vertical="top")
    ws.freeze_panes = "A2"
    for i, h in enumerate(header, 1):
        letter = get_column_letter(i)
        if widths and h in widths:
            ws.column_dimensions[letter].width = widths[h]
        else:
            longest = max([len(str(h))] + [len(str(r[i - 1])) for r in rows[:400]
                                           if len(r) >= i] or [10])
            ws.column_dimensions[letter].width = min(max(longest + 2, 10), 60)
    if rows and len(header) > 1:
        ref = "A1:%s%d" % (get_column_letter(len(header)), len(rows) + 1)
        t = Table(displayName="tbl_" + title, ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=False)
        try:
            ws.add_table(t)
        except ValueError:
            pass
    return ws


def build(out_path, tabs=TABS, data_dir=None):
    global DATA
    if data_dir:
        DATA = data_dir
    wb = Workbook()
    wb.remove(wb.active)

    add_sheet(wb, "_README", list(README_ROWS[0]), [list(r) for r in README_ROWS[1:]],
              widths={"section": 16, "key": 26, "value": 110})

    counts = {}
    for title, fname, source in tabs:
        if title == "programs":
            header, rows = programs_with_candidacy()
        else:
            header, rows = read_rows(fname, source)
        if not header:
            continue
        add_sheet(wb, title, header, rows)
        counts[title] = len(rows)

    wb.save(out_path)
    return counts


def main():
    global STUDENT_OUT
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--student", default=None,
                    help="path to a student layer (e.g. student/example); its out/ "
                         "directory is merged in. Omit for a catalog-only workbook.")
    args = ap.parse_args()
    STUDENT_OUT = resolve_student_out(args.student)
    print("student layer: %s" % (STUDENT_OUT or "(none -- catalog-only workbook)"))
    out = os.path.join(ROOT, "vt_degree_planner.xlsx")
    counts = build(out)
    print("wrote %s" % out)
    for k, v in counts.items():
        print("  %-18s %6d rows" % (k, v))


if __name__ == "__main__":
    main()
