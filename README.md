# VTCatalog

A pipeline that turns Virginia Tech's course catalog into queryable tables, and
keeps a record of everything it could not establish. It reads CourseLeaf — the
CMS behind a large share of US university catalogs — so the school-specific parts
live in a config file rather than in the code. The output is 7,676 courses, 260
programs and 10,720 requirement-to-course mappings, each row carrying the URL it
came from and the date it was fetched.

## The design rules

**A requirement year and a prerequisite year are different things, and they get
different columns.** Your degree requirements are frozen at the catalog year you
entered under. Prerequisites are enforced *as currently published* — registration
checks today's rules. So a course can satisfy a 2024 requirement while carrying a
2026 prerequisite that blocks you from registering for it. Collapsing those into
one "catalog year" column hides exactly the conflict you needed to see, which is
why `requirements.catalog_year` and `courses.prereq_source_year` are separate.

**No prerequisite comes from model memory.** Every `prereq_raw` cell is the text
of a page in `cache/raw/`, or it reads `UNVERIFIED`. A fabricated prerequisite
does not announce itself — it quietly produces a schedule that will not register.

**A parser that guesses is worse than one that admits it can't.** 56 of 2,751
prerequisite strings mix AND and OR at one level with no parentheses — `A and B
or C`. Precedence there would be a guess, so `prereq_logic` reads `UNPARSED` and
only `prereq_raw` survives. The other 2,695 parse into an explicit boolean.

**Ambiguity becomes a row, not a resolution.** Where a page doesn't settle a
question, the cell reads `UNVERIFIED` and `open_questions` gets an entry saying
what is unknown, why it matters and who could answer it. There are 200 such rows.
That table is a deliverable, not a scratchpad.

## A worked query

> I need a calculus course. My program accepts `MATH 1026`. Does that cost me
> anything later?

```python
econ = courses["ECON 3104"]                       # catalog/courses.csv
accepts = {reqs[s["req_id"]]["program_code"] for s in sats
           if s["course_id"] == "MATH 1026"}      # catalog/req_satisfiers.csv
```

```
ECON 3104 prerequisite (2026-2027 edition): ECON 2005 and MATH 1226
23 programs accept MATH 1026 for a requirement, but it does not appear in
ECON 3104's prerequisite.
```

Yes. Twenty-three programs count `MATH 1026` toward a requirement, but `ECON
3104` is enforced against `MATH 1226` — a different course. Take `MATH 1026` and
the requirement is met and the door is shut; `ECON 3104` gates `ECON 3204` and
most 4000-level economics electives. Full version in [`examples/`](examples/).

## Coverage

| | |
| --- | --- |
| Courses | 7,676 across 141 subjects |
| Programs | 260 — 3 colleges plus every university-wide minor |
| Requirements | 5,991 atomic rows |
| Requirement-to-course mappings | 10,720 |
| Policies | 403, each with a source URL |
| Pages fetched | 453, all HTTP 200, hashed in `cache/manifest.csv` |
| Integrity checks | 111 passing on the catalog alone; 131 with the example record (`verify.py`) |
| Catalog edition | 2026-2027 |

## Limitations

Read these before using the data for anything.

- **Every `terms_offered` value is `UNVERIFIED`.** All 7,676 of them. Offering
  data lives in the Timetable of Classes, which is behind a login, and this
  project does not scrape it. Nothing here tells you whether a course actually
  runs in a given term. That has to be checked by hand.
- **Every `courses.restrictions` value is `ENROLLMENT:UNVERIFIED`.** Major and
  class-standing restrictions are Timetable data too.
- **200 open questions remain**, including 56 prerequisites that could not be
  parsed into boolean logic, 44 requirement blocks whose "one of / all of"
  structure the page never states, and 29 requirements that name courses with no
  description page.
- **It is a parse of a website, not an official record.** The catalog contradicts
  itself in places; where it does, both readings are recorded rather than
  reconciled. Verify against the official catalog and your advisor before
  registering for anything.
- **One catalog edition, one point in time.** VT publishes a new edition
  annually. Re-run the scraper and diff `cache/manifest.csv` to see what moved.

## Running it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scrape.py            # ~453 requests at 1/second, about 8 minutes
.venv/bin/python parse.py             # cache/raw/ -> catalog/*.csv
.venv/bin/python build.py             # -> vt_degree_planner.xlsx
.venv/bin/python focus.py             # -> the focused workbook
.venv/bin/python verify.py            # 111 integrity checks
```

The workbooks are build outputs and are gitignored; `build.py` regenerates them
from the committed tables in `catalog/`, so you do not need to re-scrape to get
them.

**Adding your own record.** `parse.py --student <dir>` layers a student's
transcript and degree audit over the catalog, adding `my_record`, `goals`, their
audit requirements and a candidacy/overlap view of `programs`. With no student
layer the build is still complete and valid — that is the mode the public dataset
ships in. `student/example/` is a committed **fictional** record so the whole
pipeline runs for anyone; `student/` is gitignored.

**Pointing it at another school.** Everything Virginia Tech specific lives in
`config/vt.yaml`: base URL, college slugs, catalog edition, seed pages. Pass
`--config` to use another. `config/example-other-school.yaml` shows the shape for
a second CourseLeaf school — **it is untested. Nothing here has ever been run
against it.** Expect to adjust slugs and patterns, and expect the requirement
parser to need attention if that school's templates differ from VT's.

## Scraping posture

One request per second, single-threaded, no parallelism. Nothing already in
`cache/raw/` is re-fetched.

The default User-Agent identifies the crawler and links back to this repository.
`scrape.py` fetches `robots.txt` before crawling and enforces it: of 453 planned
URLs, none is disallowed. VT's `robots.txt` disallows CMS and admin paths
(`/admin/`, `/courseadmin/`, `/courseleaf/`, `/cim/`); this pipeline touches none
of them.

**A finding about the site, not a technique:** `catalog.vt.edu` answers user
agents it does not recognise with an empty HTTP 202. That includes the
descriptive default agent — so with it, `robots.txt` is itself unreadable. The
scraper handles this explicitly: it logs that robots.txt could not be retrieved
and why, and **fails open** rather than reporting a check it did not perform.
`--browser-ua` sends a browser token instead, prints a notice when it does, and
makes robots.txt readable. Which agent to send is a decision the operator makes
deliberately; it is not the default.

### Contact with Virginia Tech

<!-- PLACEHOLDER -- fill in if and when VT is contacted. Do not write anything
     here that claims permission has been granted. -->

*No contact with Virginia Tech has been made about this project, and no
permission has been sought or granted. If that changes, VT's response goes here
verbatim.*

## What ships, and what doesn't

`cache/raw/` — 38 MB of VT's copyrighted catalog HTML — is gitignored and not
redistributed. `cache/manifest.csv` is committed: every URL with its timestamp,
HTTP status and content hash, which is what makes the derived tables checkable
and rebuildable.

`scripts/make_public.py` assembles the shipping tree from an explicit allowlist
and then scans it for personal data, exiting non-zero on any hit. It runs in CI.

## Disclaimer

- **Source:** `catalog.vt.edu`, `registrar.vt.edu` and departmental pages,
  2026-2027 catalog edition, fetched August 2026.
- **Not affiliated with Virginia Tech.** Not endorsed by, connected to, or
  produced on behalf of the university. "Virginia Tech" and "Hokie" are the
  university's marks.
- **No warranty**, express or implied, as to accuracy, completeness or fitness
  for any purpose.
- **Verify against official sources before registering for anything or making a
  decision about your degree.** This is a parse of a website. The official
  catalog and your academic advisor are authoritative; this is not.

Code is MIT ([`LICENSE`](LICENSE)). The derived tables are factual data — see
[`DATA_LICENSE`](DATA_LICENSE). Design rationale in
[`docs/DESIGN.md`](docs/DESIGN.md); schema in [`docs/SCHEMA.md`](docs/SCHEMA.md).
# VT-Catalog-Repo
