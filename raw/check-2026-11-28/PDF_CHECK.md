# PDF build and visual check

Baseline builds are being measured independently of the text comparison. Final builds and visual checks remain pending.

## Continuation closeout — 28 November 2026

Completed: 2026-11-28T05:36:35.888155+00:00. The opening baseline sentence above describes the restored checkpoint, not the present status.

### Compilation and fixes

All three layers were compiled with pdfLaTeX for three passes each, using the delivered sources in isolated working copies. The final run is recorded in `build_records/final/`; the previous run remains in `build_records/attempt_20261128_01/`. The reproducible build helper is `scripts/build_layers.py`. Standard TeX dependencies and the compiler version are recorded with the runtime preparation; no text was changed to repair line lengths.

```sh
python scripts/build_layers.py --sources sources --work <local>/build --records build_records/final --pdf-dir pdf --texmf <local>/texmf
```

Per-layer entrypoints (run three times in the corresponding source folder):

```sh
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error Serre_FAC_English_complete_reference_v2.tex
```

The first command applies to each French tree; the second applies to the English tree.

| Stage | French diplomatic | Corrected French | English |
|---|---|---|---|
| Supplied baseline, three logs each | 0 errors, 0 overfull boxes | 0 errors, 0 overfull boxes | 0 errors, 0 overfull boxes |
| First continued build | each pass stopped at an internal blank line in an aligned formula | same internal blank line error | successful; 9.8804 pt and 9.25131 pt overflows |
| Final build, every pass | 0 errors, 0 overfull boxes | 0 errors, 0 overfull boxes | 0 errors, 0 overfull boxes |
| Final PDF pages | 63 | 63 | 63 |

Rows 3045–3046 remove the illegal paragraph break between the two rows of the differential/augmentation display at printed p.262; its wording and formulas stay intact. Row 3047 raises English `\emergencystretch` from 3em to 5em and sets `\tolerance=2000`, matching the French paragraph parameters. The two English overflows concerned the Ext discussion across printed pp.260–261 and the Euler-characteristic argument at p.275, respectively; their final physical PDF pages 49 and 60 were additionally rendered and inspected.

The all-nine-log check is `run_20261128/mechanical/FINAL_BUILD_GATES.json`: every return code is zero, every overfull count is zero, and no missing-character message occurs. English pass 1 has initial undefined-reference warnings; passes 2 and 3 resolve them all. Final-pass residual warnings are underfull boxes and English bookmark-string conversion warnings; their exact messages follow in the embedded build report. They affect line justification or PDF outline text and do not indicate a missing printed glyph.

### Rendered pages and observed layout

The main reader inspected the whole-page 200-dpi rasters of physical pages **1, 9, 17, 24, 32, 40, 48, 55, 63 in each layer**, plus **page 51 in each French layer and pages 49 and 60 in English**: 31 distinct page images. These are physical edition-PDF pages, not printed Annals page numbers. The render manifest, page selection, exact hashes, and individual reader outcomes are in `run_20261128/mechanical/pdf_visual_final_01/`.

Title matter, running prose, dense inline sums, index strings, multilevel subscripts, exact sequences, large binomial coefficients, the repaired two-row differential/augmentation display, footnotes, and bibliography entries remain readable. Every inspected page has clear margins and no clipping, line collision, or broken display. The more widely spaced lines reported as underfull remain legible; no textual adjustment was made. The English bibliography extends onto physical p.63 and retains its hanging entries.

The supplied baseline and the first continued build contain **no box above 10 pt**. The inventory of required formerly-above-10-pt pages is therefore empty, as verified from the logs rather than inferred from absent metadata. The two smaller continued-run overflows were nevertheless inspected after repair. There are zero unresolved source-to-page mappings. The deterministic nine-page spread in every layer meets the whole-book sampling requirement. This layout review is separate from the completed 400-dpi, 82-page scan comparison.

### Exact final build report

# Three-pass build record

UTC: 2026-11-28 05:29:30 UTC

Compiler: `pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)`

The builds use an isolated source copy. The delivered sources are untouched.
Source lines come from the log; physical PDF pages come from SyncTeX when available.
The next logged page label is also retained as a locator, without asserting that it is the physical page.

| Layer | Pass return codes | PDF pages | Overfull boxes | Above 2 pt | Above 10 pt | Maximum (pt) |
|---|---|---:|---:|---:|---:|---:|
| french-diplomatic | 0, 0, 0 | 63 | 0 | 0 | 0 | 0.0 |
| french-corrected | 0, 0, 0 | 63 | 0 | 0 | 0 | 0.0 |
| english | 0, 0, 0 | 63 | 0 | 0 | 0 | 0.0 |

## french-diplomatic

```sh
cd sources/french-diplomatic; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 2644) in paragraph at lines 623--625`
- `Underfull \hbox (badness 1019) in paragraph at lines 2311--2312`
- `Underfull \hbox (badness 1052) in paragraph at lines 2395--2396`
- `Underfull \hbox (badness 1478) in paragraph at lines 2949--2950`
- `Underfull \hbox (badness 4673) in paragraph at lines 3127--3128`

Final-pass errors:

None.

## french-corrected

```sh
cd sources/french-corrected; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 2644) in paragraph at lines 623--625`
- `Underfull \hbox (badness 1019) in paragraph at lines 2311--2312`
- `Underfull \hbox (badness 1052) in paragraph at lines 2395--2396`
- `Underfull \hbox (badness 1478) in paragraph at lines 2949--2950`
- `Underfull \hbox (badness 4673) in paragraph at lines 3127--3128`

Final-pass errors:

None.

## english

```sh
cd sources/english; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error Serre_FAC_English_complete_reference_v2.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 1048) in paragraph at lines 50--59`
- `Underfull \hbox (badness 1014) in paragraph at lines 31--33`
- `Underfull \hbox (badness 1460) in paragraph at lines 116--122`
- `Underfull \hbox (badness 5787) in paragraph at lines 83--7`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'math shift' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing '\new@ifnextchar' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'subscript' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'superscript' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'math shift' on input line 11.`
- `Underfull \hbox (badness 10000) in paragraph at lines 56--61`

Final-pass errors:

None.
