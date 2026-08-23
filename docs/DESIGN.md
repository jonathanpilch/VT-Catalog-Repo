# Design

Why this pipeline is shaped the way it is. The build spec it grew out of was
written for one student's degree decisions; what survives here is the reasoning,
which is not personal.

## The problem

A university catalog is published as prose for humans and rendered by a CMS that
was not designed to be queried. The facts a student actually needs — can I
register for this, does this course count toward that requirement, what happens
to my credits if I switch majors — are spread across course descriptions, program
pages, policy pages and a login-gated timetable, and those sources contradict
each other.

The goal is a dataset that answers those questions, is traceable back to a
specific fetched page, and is honest about what it does not know.

## Two rules that matter more than the rest

**1. No fact enters the dataset from model memory.** Every prerequisite cell is
either traceable to a page in `cache/raw/` or reads `UNVERIFIED`. A fabricated
prerequisite does not announce itself — it silently produces a schedule that
will not register. Visible holes beat plausible fiction.

**2. Ambiguity is recorded, not resolved.** Where a page does not settle a
question, the cell reads `UNVERIFIED` and a row goes into `open_questions`.
Where two sources disagree, both readings are preserved and the disagreement is
recorded. `open_questions` is a deliverable, not a scratchpad.

These are the rules that make the rest of the design make sense. Several
decisions below look over-cautious until you take the rules seriously.

## Source authority

These sources contradict each other, so the tier a fact came from is recorded.

1. **A student's degree audit** — authoritative for *that student's*
   requirements under their catalog year. Overrides everything below on what
   they owe. Lives in the student layer, never in `catalog/`.
2. **Catalog program pages** — degree structure, minimum grades, credit totals.
3. **Catalog course descriptions** — current prerequisite enforcement.
4. **Registrar** — checksheets, minor sheets, university policy. Minor
   checksheets state prerequisite chains unusually clearly.
5. **Department and college advising pages** — practical sequencing guidance and
   change-of-major gates. Not authoritative on requirements.
6. **Third-party aggregators** — offering-pattern hints only. Deliberately
   unused here: they mangle boolean logic.

## The thesis: requirement year and prerequisite year are different fields

A student's requirements are frozen at the catalog year they entered under.
Prerequisites, however, are enforced *as currently published* — registration
checks today's rules.

So a course can satisfy a 2024 requirement while carrying a prerequisite added
in 2026 that blocks registration. Collapsing these into one "catalog year"
column loses exactly the conflict a student most needs to see. Hence
`requirements.catalog_year` and `courses.prereq_source_year` as separate fields.

A change of major may also move a student to a later catalog year, which can
change core requirements, Pathways handling and credit totals. Which year a
transfer lands in is not stated anywhere in the catalog, so it is `UNVERIFIED`
rather than guessed.

## Prerequisites: two columns, and a parser that refuses to guess

`prereq_raw` is the catalog's own words. `prereq_logic` is a boolean expression
parsed from it by recursive descent:

```
expr   := term (OR term)*
term   := factor (AND factor)*
factor := course | '(' expr ')'
```

Where the raw text mixes AND and OR at one level with no parentheses — `A and B
or C` — precedence would be a guess. Those read `UNPARSED` and keep only
`prereq_raw`. In the Virginia Tech build that is 56 of 2,751 prerequisite
strings, about 2%.

This is the single clearest illustration of rule 2. A parser that silently
picked a precedence would look more complete and be less useful.

## Requirements are atomic, and not all of them can be summed

One row per atomic requirement, not per requirement block, with a join table
(`req_satisfiers`) mapping requirements to the courses that satisfy them. That
join is what makes double-counting answerable rather than guessable.

CourseLeaf pages state the same credits at two levels in two mirror-image
shapes: a prose-only total over rows carrying the credit column, and a
credit-column total over prose-only sub-rows. Summing both counts the same
credits twice. The rule that resolves it: **the level carrying the credit column
is the summable one**, because that is the column the page's own subtotal rows
add up. The other level is marked `req_kind = block`.

Only the first course-list table on a program page states requirements. Later
tables are menus of eligible courses; their entries become satisfiers of a
`req_kind = menu` row, not requirements in their own right. Treating them as
requirements once inflated an 18-credit minor to 501 credits.

## Conventions

- **Course IDs canonical everywhere:** `ECON 3104` — subject, one space, number.
  Every join keys on this string.
- **Terms as `2026FA`, `2027SP`, `2027SU`** — sortable, unambiguous.
- **Multi-value cells pipe-delimited:** `PATH1A|PATH2`. Commas fight CSV export.
- **Empty means unknown. `NA` means genuinely not applicable.** The distinction
  drives `open_questions`.
- **`UNVERIFIED`** means a value that matters but could not be traced to a
  fetched page. Every one has an `open_questions` row.
- **Minimal formulas.** Anything derived is prefixed `derived_`. There are no
  spreadsheet formulas in the workbook; cached formula values go stale and
  mislead.
- Store structured facts and links, not catalog prose.

## Layering

`catalog/` is the public artifact and contains no student-derived column or row.
The student layer is separate, optional, and gitignored; `student/example/` is a
committed fictional record so the pipeline runs for anyone.

This was not the original shape. The student's record started as a first-class
part of the schema, which is precisely what made it hard to remove later. The
separation exists so the interesting half can be published without the private
half having to be scrubbed out of it.

## What this deliberately does not do

- **It does not scrape the timetable.** Offering data is login-gated. Every
  `terms_offered` reads `UNVERIFIED` rather than being inferred from a sample
  schedule or a third-party site.
- **It does not resolve source conflicts.** Where the catalog and a checksheet
  disagree, both are recorded.
- **It does not redistribute the catalog.** `cache/raw/` is the publisher's
  copyrighted HTML and is gitignored. `cache/manifest.csv` — URLs, timestamps,
  statuses, content hashes — is the reproducibility artifact and is the
  project's own data.
