# Review round 1 -- eight defects

*A process artifact: the review prompt this round of work responded to, kept because the reasoning is more interesting than the result. Personal figures have been removed; where a number mattered to the argument it is described rather than stated.*

---


You are working in the `School Plan` repo — a scraper → parser → workbook pipeline over the
Virginia Tech catalog, scoped to one student's degree decisions. Read `README.md`,
`vt-degree-planner-spec.md`, and the `_README` tab of `vt_degree_planner.xlsx` before touching
anything. The spec's two standing rules still bind everything below:

1. **No fact enters the dataset from model memory.** Every value is traceable to a page in
   `cache/raw/`, or it reads `UNVERIFIED`.
2. **Ambiguity is recorded, not resolved.** If a page doesn't settle a question, write
   `UNVERIFIED` and add a row to `open_questions`. Do not guess and do not fill a gap with
   something plausible.

An external review found eight defects. Fix them in the order below. After each numbered item,
re-run the pipeline stage it affects and `verify.py`; do not batch all the changes and test once.

---

## 1. `focus.py` — the transitive prerequisite closure never runs

```python
COURSE_TOKEN = re.compile(r"\b[A-Z]{2,5}\s H?\d{4,5}[A-Z]?\b")
```

`\s ` is a whitespace class followed by a literal space, so the pattern requires two whitespace
characters. Course IDs use one. The pattern matches nothing, the `while frontier` loop exits on
its first pass, and the closure adds zero courses. The focused build is currently
`req_satisfiers ∪ my_record` and nothing else — 263 courses the docstring promises are absent,
including `MATH 1224`, `MATH 2224`, `MATH 3414`, `STAT 3704`, `ACIS 3554`, `BIT 4614`, `CMDA 3634`.

Use the same form `verify.py` already validates against: `r"\b[A-Z]{2,5} H?\d{4,5}[A-Z]?\b"`.

Then add the missing test to `verify.py`, because the real failure here is that a docstring made
a promise no test checked:

> For every course row in the focused build whose `prereq_raw` is not `NA`, every course ID named
> in that `prereq_raw` that exists in the full build's `courses` tab must also be present in the
> focused build's `courses` tab.

Expect the focused `courses` tab to grow from 2,551 to roughly 2,814 rows. Report the actual
number.

## 2. `requirements` — `ECONOMICS-BA` carries two overlapping requirement sets

The program has 18 `degree-audit-*` rows at `catalog_year=2024FA` and 19 `ECONOMICS-BA-R*` rows at
`catalog_year=2026-2027`, describing the same degree from two sources. Summing `credits_required`
across the program yields 248 credits for a 120-credit degree. The `_README` explains the `degree-audit-`
prefix but never warns that the sets overlap, so a reader summing the tab double-counts silently.

Add two columns to `requirements`:

- `source_tier` — `degree-audit` for rows from a student's audit, `catalog` for rows parsed from a
  catalog program page. This is a real distinction the data already makes implicitly via the
  `req_id` prefix; make it explicit and queryable.
- `req_kind` — `degree_total` for container rows like `degree-audit-R001` (the 120-credit minimum),
  `block` for rows whose credits are the sum of child requirements, `atomic` for everything else.
  Only `atomic` rows are safe to sum.

Then add `_README` rows under a new `requirements` section stating: degree-audit rows are authoritative
for what the loaded record owes; `catalog`-tier rows on `ECONOMICS-BA` exist only for catalog-year
comparison; never sum across `source_tier`; only sum `req_kind = atomic`.

Add to `verify.py`: for each `(program_code, source_tier)` pair, the sum of `credits_required`
over `req_kind = atomic` rows must not exceed that program's `total_credits_required`. Skip pairs
where either side is `UNVERIFIED` or a range.

## 3. `verify.py` — the dangling-satisfier check can never fail

```python
check(True, "req_satisfiers naming courses absent from this build: %d ..." % len(dangling))
```

Hardcoded pass. 33 `req_satisfiers.course_id` values don't resolve against `courses`. Most look
genuinely retired (`NR 2554`, `RLCL 2394`), but four are catalog placeholders (`XXXX 3954`,
`XXXX 4974`, `XXXX 4984`, `XXX 4994`) and two are graduate-level (`ADS 5525`, `ADS 5526`).

Replace it with a check that the set of dangling course IDs is exactly the set already recorded as
`topic = dangling_reference` rows in `open_questions`. Known gaps stay green; a *new* dangling
reference introduced by a future catalog re-scrape fails the gate. Keep `data/dangling_prereqs.csv`
as-is.

While there: the four `XXXX`/`XXX` placeholders are catalog typos rather than retired courses.
Give them their own `open_questions` topic (`catalog_placeholder`) so they aren't conflated with
real renumberings, and list them in `manual_lookup.md` §4.

## 4. `courses` — two columns claim per-row provenance and carry a constant

`courses.last_verified` and `courses.prereq_source_year` each hold exactly one distinct value
across all 7,676 rows. They read like per-row facts and are build-level constants. That is
harmless today and actively misleading after the first partial re-scrape, when some rows will be
stale and the column will still claim otherwise.

Set `last_verified` per row from the `fetched_at` of the specific `cache/manifest.csv` entry the
row was parsed from. If a row genuinely can't be traced to one manifest entry, leave the constant
and say so in `_README` rather than inventing a date.

## 5. `scrape.py` — the unreachable hosts are probably reachable

Every `ERR:ReadTimeout` in `cache/manifest.csv` was to a bare hostname: `registrar.vt.edu`,
`econ.vt.edu`, `pamplin.vt.edu`, `www.pathways.prov.vt.edu`. Fetching `www.registrar.vt.edu` and
`pamplin.vt.edu` from a different network succeeded on the first attempt, so treat these as a
client-side problem, not a dead source.

- Try the `www.` prefix as an automatic fallback when a bare host times out, and log both attempts.
- Raise the read timeout and follow cross-host redirects on retry.
- Drop `registrar.vt.edu/contact/undergraduate-majors--brief/restricted-majors.html` from the seed
  list — it is a genuine 404 — and locate the current restricted-majors URL from the catalog policy
  page already in `cache/raw/`.
- `catalog.vt.edu/undergraduate/academics-policies/` is also a 404; remove it.
- De-duplicate `cache/manifest.csv`: retried URLs currently log twice, so its 398 rows describe
  ~390 fetches. Keep one row per URL per run, with the final status.

Add these URLs to the seed list:

```
https://pamplin.vt.edu/students/advising/change-major.html
https://www.registrar.vt.edu/dates-deadlines/Change_of_Major_Dates.html
https://www.registrar.vt.edu/dates-deadlines/academic-calendar.html
https://econ.vt.edu/undergraduate/advising.html
```

## 6. `admission_gates` — populate it from the newly fetched pages

All 20 rows are `UNVERIFIED` in `gpa_min`, `required_courses`, `deadline` and `capacity_note`.
This is the tab that gates the entire change-of-major scenario, so an empty one makes goal G-02
unanswerable.

Once item 5 lands the Pamplin and registrar pages in `cache/raw/`, parse them into the tab. The
Pamplin gate appears to be college-wide rather than per-major — if the page states one set of
requirements for all Pamplin programs, write the same values to all 20 rows and note the shared
source, rather than fabricating per-major variation.

**Parse from the fetched page. Do not transcribe the values below.** They are a cross-check: if
your parse disagrees with them, the page has changed or the parse is wrong, and either way it
belongs in `open_questions` rather than being silently reconciled.

> Observed 2026-08-21 at `pamplin.vt.edu/students/advising/change-major.html`: minimum business
> GPA 3.0; minimum overall Virginia Tech GPA 3.0; ACIS 2115, ACIS 2116, ECON 2005 and ECON 2006
> each with C- or better, at least two taken at Virginia Tech; reviewed on a competitive basis,
> acceptance not guaranteed, space-limited. BIT 2406, MGT 3404 and MKTG 3104 are not required to
> apply but count toward the business and overall GPA if taken.
>
> Observed at `www.registrar.vt.edu/dates-deadlines/Change_of_Major_Dates.html`: Fall window opens
> Aug 3, closes Aug 16; Spring opens ~Dec 7, closes Jan 6; Summer opens late Apr, closes ~May 20.
> Eligibility requires at least 12 credit hours of graded VT coursework in a fall or spring term.

Then close the corresponding `open_questions` rows — set `status = resolved` and record the
`source_url` that resolved each. Do not delete them; the audit trail is the point.

## 7. Numeric columns that hold ranges as strings

`requirements.credits_required` holds values like `3-4`; `programs.total_credits_required` holds
`20-21`, `30-31`, `19-24`. Any downstream `float()` fails on these. Keep the published range
verbatim in the existing column — it is what the catalog says — and add `derived_credits_min` and
`derived_credits_max` alongside, per the spec's `derived_` convention. Single values populate both.

## 8. Two honesty repairs to `_README`

- **`prereq_logic` divergence.** 1,213 of 2,751 `prereq_logic` cells are byte-identical to
  `prereq_raw`, so for those the documented "when raw and parsed disagree, raw wins and the row is
  flagged" invariant can never fire. That is fine — a single-course prereq is already canonical —
  but the guarantee currently reads stronger than it is. State the actual count and what it means.
- **`programs.status`.** 61 programs are marked `considering`, including the Theatre Arts and Blue
  Planet minors. The vocabulary is right; the assignment has lost its signal. Either tighten
  `seed/program_status.csv` to programs that are actually candidates, or document that
  `considering` means "requirements were built for it" rather than "a student is weighing it."
  Whichever you choose, make `_README` say so.

---

## Acceptance criteria

- `verify.py` passes with the new checks added, and the dangling-satisfier check is capable of
  failing — demonstrate this by temporarily removing one `dangling_reference` row from
  `open_questions`, confirming the gate fails, then restoring it.
- The focused workbook's `courses` tab satisfies prerequisite closure.
- No program's atomic `credits_required` sum exceeds its `total_credits_required` within a single
  `source_tier`.
- `admission_gates` contains no `UNVERIFIED` in any field whose source page was successfully
  fetched; every remaining `UNVERIFIED` has a live `open_questions` row.
- `manual_lookup.md` regenerates and every item resolved by this work has disappeared from it.
- `git log` shows code and `cache/` committed separately, per the existing convention.

## Report at the end

State plainly: how many URLs newly fetched and how many still fail; how many rows changed per tab;
the before/after focused-course count; how many `open_questions` rows moved to `resolved` and how
many are new. If any item above could not be completed, say which and why rather than working
around it.
