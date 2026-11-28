# Three-pass build record

UTC: 2026-11-18 12:40:15 UTC

Compiler: `pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)`

The builds use an isolated source copy. The delivered sources are untouched.
Source lines come from the log; physical PDF pages come from SyncTeX when available.
The next logged page label is also retained as a locator, without asserting that it is the physical page.

| Layer | Pass return codes | PDF pages | Overfull boxes | Above 2 pt | Above 10 pt | Maximum (pt) |
|---|---|---:|---:|---:|---:|---:|
| french-diplomatic | 0, 0, 0 | 63 | 0 | 0 | 0 | 0.0 |
| french-corrected | 0, 0, 0 | 63 | 0 | 0 | 0 | 0.0 |
| english | 0, 0, 0 | 78 | 0 | 0 | 0 | 0.0 |

## french-diplomatic

```sh
cd sources/french-diplomatic; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 2644) in paragraph at lines 651--653`
- `Underfull \hbox (badness 1052) in paragraph at lines 2490--2491`
- `Underfull \hbox (badness 4673) in paragraph at lines 3231--3232`

Final-pass errors:

None.

## french-corrected

```sh
cd sources/french-corrected; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 2644) in paragraph at lines 651--653`
- `Underfull \hbox (badness 1052) in paragraph at lines 2490--2491`
- `Underfull \hbox (badness 4673) in paragraph at lines 3231--3232`

Final-pass errors:

None.

## english

```sh
cd sources/english; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error Serre_FAC_English_complete_reference_v2.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 1014) in paragraph at lines 31--33`
- `Underfull \hbox (badness 1275) in paragraph at lines 130--5`
- `Underfull \hbox (badness 1331) in paragraph at lines 125--131`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'math shift' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing '\new@ifnextchar' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'subscript' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'superscript' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'math shift' on input line 11.`

Final-pass errors:

None.
