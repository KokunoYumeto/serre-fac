<!-- FAC-CURRENT-README:BEGIN -->
# FAC continued audit: current package report

Report UTC: **2026-11-28 06:42:39 UTC**.

Current reporting status: **complete**.

## Recorded coverage and totals

| Field | Recorded value |
|---|---:|
| Correction-history rows | 3047 |
| Printed-page sections in the inherited page record | 82 |
| Printed pages with current-run review records | 82 |

Current-run reviewed pages: 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278.

### Correction rows by layer and kind

These totals count correction-history rows, including rows retained with a withdrawn verdict.

| Layer | Kind | Rows |
|---|---|---:|
| English | reading | 1394 |
| English | structure | 336 |
| English | terminology | 49 |
| English | translation | 154 |
| English | typesetting | 1 |
| as-printed | reading | 356 |
| as-printed | structure | 135 |
| as-printed | typesetting | 56 |
| build | typesetting | 2 |
| corrected | misprint of the original | 19 |
| corrected | reading | 353 |
| corrected | structure | 135 |
| corrected | typesetting | 57 |

### Recorded review verdicts

| Verdict or status | Rows |
|---|---:|
| amended | 58 |
| confirmed | 2985 |
| pending | 0 |
| unrecorded | 0 |
| withdrawn | 4 |

### Page membership in the correction ledger

These figures count the rows assigned to each printed page. The page-image review records are listed above.

| Layer | Pages with zero rows | Pages with zero rows whose verdict is not withdrawn |
|---|---|---|
| English | 0: none | 0: none |
| as-printed | 7: 197, 198, 199, 227, 244, 245, 272 | 7: 197, 198, 199, 227, 244, 245, 272 |
| corrected | 7: 197, 198, 199, 227, 244, 245, 272 | 7: 197, 198, 199, 227, 244, 245, 272 |

## Reader declarations

The following statuses and summaries are supplied by the main reader.

| Work item | Declared status | Declared summary |
|---|---|---|
| Notes | complete | 301 individual notes: 61 original-slip regions, 4 withdrawal/convention records, 74 Chapter I items, 47 Chapter II proof items plus 1 scope item, 72 Chapter III items, 6 own observations, 15 later comparisons using 17 retrieved primary sources, 10 programme maps and 11 background dependencies. All 301 IDs have check events; seven final context/locator repairs preserve the earlier events. Sources stayed frozen throughout notes. |
| PDF image review | complete | Three pdfLaTeX passes per layer; nine logs have zero errors, zero missing characters and zero overfull boxes. Each final PDF has 63 pages. Root inspected 31 rendered whole pages spanning all three layers and every listed final underfull location. The required set of pages with pre-fix overflow above 10 pt is empty; its absence was measured and recorded. |
| Recurrence review | complete | All 82 printed pages and the complete final source snapshot covered. Final typography, notation, terminology, cross-reference/paired-case abbreviations and English article scans have exact receipts. The 22 held/low/unresolved standard decisions remain unapplied at their listed locators. |

### Outstanding reporting checks

The report lists no completion blockers.

## Build status

Build record available: **yes**.
Build gate: **passed**.
Build-record UTC: 2026-11-28 05:29:30 UTC.
Compiler: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian).

Warning totals count entries across all three passes. The final-pass column gives the warnings remaining after cross-references stabilize. PDF_CHECK.md records their exact text and the image-review findings.

| Layer | Pass return codes | PDF pages | PDF present | Maximum overfull (pt) | Overfull above 2 pt | Warnings, all passes | Warnings, final pass | Error entries |
|---|---|---:|---|---:|---:|---:|---:|---:|
| english | 0, 0, 0 | 63 | yes | 0.0 | 0 | 621 | 10 | 0 |
| french-corrected | 0, 0, 0 | 63 | yes | 0.0 | 0 | 15 | 5 | 0 |
| french-diplomatic | 0, 0, 0 | 63 | yes | 0.0 | 0 | 15 | 5 | 0 |

## Build entrypoints

Use a complete pdfLaTeX installation with the packages declared in each preamble. From each directory below, run its command three times.

| Layer directory | Command, repeated three times |
|---|---|
| `sources/french-diplomatic/` | `pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex` |
| `sources/french-corrected/` | `pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex` |
| `sources/english/` | `pdflatex -interaction=nonstopmode -halt-on-error -file-line-error Serre_FAC_English_complete_reference_v2.tex` |

The `scripts/build_layers.py` driver performs these three-pass builds in isolated source copies and writes sanitized logs and PDFs. Its optional `--texmf` argument selects the private runtime documented in `run_20261128/mechanical/TEX_RUNTIME.md`.

## File guide

The required paths and their roles are listed below; the statuses above record the current completion state.

| Path | Role |
|---|---|
| `sources/french-diplomatic/` | French transcription with the printed readings retained. |
| `sources/french-corrected/` | French text with recorded corrections of the print. |
| `sources/english/` | English translation and its component files. |
| `CORRECTIONS.tsv` | Ordered source-change history, evidence, kinds, confidence, and review verdicts. |
| `CHECK_RECORD.md` | Notation table and the page-by-page comparison record. |
| `CHECK_EVENTS.tsv` | Statement check events with the type of checking actually recorded. |
| `RECURRENCE_CHECK.md` | Recorded searches for recurring error patterns. |
| `PDF_CHECK.md` | Build/overflow measurements and the recorded PDF image review. |
| `NOTES.md` | Separate editorial and mathematical notes with their evidence. |
| `TERMINOLOGY_LOW_CONFIDENCE.md` | Held terminology decisions and their located occurrences. |
| `OPEN_DECISIONS.md` | Recorded procedural cases, choices, and reasons. |
| `pdf/` | Compiled PDFs for the three layers, subject to the build status above. |
| `build_records/` | Sanitized compiler logs and build summaries. |
| `INTEGRITY_CHECK.md` | Mechanical replay, preservation, inventory, and privacy results. |
| `FILE_LIST.tsv` | Packaged-member sizes, hashes, and archive membership. |
| `progress.log` | Timestamped work and checkpoint record. |
| `scripts/` | Reproduction, checking, building, and packaging programs. |
| `run_20261128/` | Continued-run review and mechanical records. |
| `recovery/` | Retained earlier working helpers and documentary state. |

## Credits, notices, and historical text

Preservation rule: the source READMEs, credited names, rights notices, and protected front matter keep their original bytes. Source READMEs are carried in the complete source trees. The integrity workflow compares protected material with the supplied source files and records its result in the integrity report.

The full historical root README follows verbatim, retaining every credit and rights notice it contains. Its historical status text is accompanied by the current generated report above. This README renderer assigns no scan verdict, proof-check event, or completion declaration.

<!-- FAC-CURRENT-README:END -->
<!-- FAC-HISTORICAL-README:BEGIN -->
## Historical checkpoint README (verbatim)

The following text is the README supplied at restoration. Its dates,
counts, and statuses describe that capture. The current report is above.
The metadata records the exact historical text length and UTF-8 hash.

<!-- FAC-HISTORICAL-README:CONTENT {"characters": 9083, "sha256": "d5e0676b98d16de29d064e83a183b310f9218bf22fa60cc06a823c4de0bb2a0a"} -->
~~~~text
# FAC: three-layer audit in progress

This directory contains the working French diplomatic, French corrected, and
English source trees for the second-pass check of Jean-Pierre Serre's
*Faisceaux algébriques cohérents*, printed pages 197–278. The scan comparison
and its recorded decisions are still in progress. The files here must not be
described as a completed checked edition.

## Dated progress snapshot

This guide describes **checkpoint 02, prepared 2026-11-18 14:38:04 UTC**. Its
source and audit-record staging was frozen through printed page **272**
before subsequent sequential edits resumed.

| Measure | Checkpoint snapshot |
|---|---|
| Last completed printed page | 272 |
| Completed printed-page range | 197–272 |
| Completed pages | **76 of 82** |
| Pages still requiring the sequential first pass | 273–278: **6 pages** |
| Correction-ledger rows | **1747** |
| Final builds and PDF visual review | Pending |
| Notes phase | Pending |

These are dated checkpoint counts. The source trees, correction ledger,
page records, check events and progress log in the archive belong to this
frozen state. Recovery reports preserve their own earlier capture timestamps;
the archive's root audit records are the authoritative checkpoint state.

## Directory guide

| Path | Purpose |
|---|---|
| `sources/french-diplomatic/` | French as-printed layer, with transcription and layout repairs recorded in the ledger |
| `sources/french-corrected/` | Corrected French layer, including separately recorded original-misprint decisions |
| `sources/english/` | English entrypoint and its complete component tree |
| `CORRECTIONS.tsv` | Sequential old/new source edits, layer, printed page, line locator, evidence, kind and confidence |
| `CHECK_RECORD.md` | Notation table and the main reader's sequential page-comparison records |
| `CHECK_EVENTS.tsv` | Explicitly classified mathematical check events |
| `progress.log` | UTC start time and ordered completed-page entries |
| `NOTES.md` | Notes document; its substantive notes phase is pending at this snapshot |
| `PDF_CHECK.md` | Final build and visual-check report; completion is pending at this snapshot |
| `evidence/` | Retained problem crops associated with the audit |
| `build_records/baseline/` | Three-pass build records for the supplied original source snapshot |
| `build_records/ENVIRONMENT.md` | Compiler/runtime details, private tooling repair and pinned package provenance |
| `scripts/` | Audit support, isolated builds, runtime reproduction, integrity checks and packaging |
| `recovery/` | Working audit/page helpers, mechanical reports, and safe restoration instructions |
| `INTEGRITY_CHECK.md` | Most recently generated mechanical validation report, with its own timestamp and mode |
| `pdf/` | Destination for the three final PDFs; created by the final-build command |
| `build_records/final/` | Destination for final sanitized logs, diagnostics and build data |

The complete current source trees are retained. The original source-tree
README files and protected credit/rights lines remain intact. Existing
author and contributor credits are preserved; this working guide adds no
replacement attribution. Source-body and editorial-classification changes
are tracked through `CORRECTIONS.tsv`.

## Baseline build status

The baseline uses the supplied **original** sources, before the present audit
edits. All three pdfLaTeX passes for each layer returned zero:

| Layer | Pass return codes | Baseline PDF pages | Final-pass overfull boxes |
|---|---|---:|---:|
| French diplomatic | 0, 0, 0 | 63 | 0 |
| French corrected | 0, 0, 0 | 63 | 0 |
| English | 0, 0, 0 | 78 | 0 |

Each French baseline has three underfull-box warnings. The English baseline
has three underfull-box warnings and five hyperref bookmark-token warnings
in component 066, input line 11. The exact diagnostics and commands are in
`build_records/baseline/BUILD_REPORT.md`, `summary.json`, and the per-pass
logs. `overfull.tsv` retains the overfull-report schema and has no baseline
occurrence rows.

These compilation results concern the original source snapshot. The edited
sources still require fresh final builds and visual PDF checks. The baseline
build-support work did not inspect PDF page images or adjudicate scan readings.

## Building the final sources

Run these commands from this directory. The runtime needs Python 3,
pdfLaTeX with the source packages, and Poppler's `pdfinfo`. The script copies
the source trees into a disposable work directory and runs each entrypoint
three times without editing the delivered sources.

```sh
python scripts/build_layers.py --sources sources --work tmp/build-final \
  --records build_records/final --pdf-dir pdf
```

The entrypoints are:

| Layer | Entrypoint |
|---|---|
| French diplomatic | `sources/french-diplomatic/fac.tex` |
| French corrected | `sources/french-corrected/fac.tex` |
| English | `sources/english/Serre_FAC_English_complete_reference_v2.tex` |

Outputs are `pdf/french-diplomatic.pdf`, `pdf/french-corrected.pdf`, and
`pdf/english.pdf`. Build records retain return codes, errors, warnings, and
exact overfull sizes with source lines and PDF-page locations when available.
Use a fresh disposable work directory for a new clean build.

The session's installed TeX runtime required a private repair, documented in
`build_records/ENVIRONMENT.md`. A complete TeX Live installation can use the
command above directly. To reproduce the documented repair in a private
relative directory, with access to the pinned GitHub package blobs:

```sh
python scripts/bootstrap_tex.py --texmf tmp/texmf
python scripts/build_layers.py --sources sources --work tmp/build-final-private \
  --records build_records/final --pdf-dir pdf --texmf tmp/texmf
```

The bootstrap's `--offline` option verifies package files already present in
the private tree. Private dependencies and disposable work directories are
excluded from the edition archive.

## Work required before final completion

1. Complete the sequential scan comparison for printed pages **273–278**, in
   all three layers, and retain the corresponding page records and evidence.
2. Complete the required second readings and explicit verdicts on original
   misprints, including the supplied correction IDs. Resolve pending or
   withdrawn classifications with exact ledger history and recorded reasons.
3. Finish the recurrence checks identified during reading, including page
   seams, paragraph boundaries after displays, alphabets and signs, and
   English terminology against the supplied glossary. Mechanical candidate
   lists supply locators; the main reader supplies each reading decision.
4. Complete the notes phase and `NOTES.md` after the sequential audit, with
   the relevant mathematical check events accurately classified in
   `CHECK_EVENTS.tsv`.
5. Build the final edited source trees three times each. Review the final
   errors and warnings, exact overfull measurements and page locations, and
   the rendered PDFs. Complete `PDF_CHECK.md` with the actual build and
   visual-review results and retained problem crops.
6. Reconcile the final status statements, page coverage, counts and line
   references in the documents. Final coverage must contain every printed
   page **197–278 exactly once in order**, with no pending required reading.
7. Pass the final integrity checks: required files and PDFs, valid TSV
   schemas, exact source replay from the original archive, preservation of
   protected source material and identifiers, and the privacy scan. Package
   the complete current deliverables in ZIP files below the size limit.

## Integrity checks and packaging

Place the supplied original source archive beside this directory as
`FAC_sources.zip`; it is used for replay and is excluded from the output.
For an in-progress mechanical check:

```sh
python scripts/integrity_package.py --source-archive ../FAC_sources.zip \
  --mode checkpoint
```

This writes the timestamped `INTEGRITY_CHECK.md` and creates no ZIP. The
helper accepts an unfinished ordered page prefix in checkpoint mode. It
checks the old/new ledger against exact current source bytes; scan readings
and mathematical verification remain documented by the main reader.

After all completion work is finished, create the final archive:

```sh
python scripts/integrity_package.py --source-archive ../FAC_sources.zip \
  --mode final --output ../FAC_CHECK.zip
```

The helper refuses to overwrite an existing archive. It includes complete
current source trees, documents, evidence crops, scripts and build records;
it excludes supplied scans and inputs, full page renders, earlier archives,
bytecode and disposable build products. Each ZIP is below 499,000,000 bytes.
`FILE_LIST.tsv` records the member sizes, hashes and archive part. Local
absolute paths and literal e-mail addresses are reported as errors;
system-installation path candidates are reported separately.

Checkpoint scheduling and saving are managed separately from these scripts.
See `scripts/INTEGRITY_USAGE.md` for the full command options and replay rules.
~~~~
<!-- FAC-HISTORICAL-README:END -->
