# Three-pass build record

UTC: 2026-11-28 05:28:20 UTC

Compiler: `pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)`

The builds use an isolated source copy. The delivered sources are untouched.
Source lines come from the log; physical PDF pages come from SyncTeX when available.
The next logged page label is also retained as a locator, without asserting that it is the physical page.

| Layer | Pass return codes | PDF pages | Overfull boxes | Above 2 pt | Above 10 pt | Maximum (pt) |
|---|---|---:|---:|---:|---:|---:|
| french-diplomatic | 1, 1, 1 | None | 0 | 0 | 0 | 0.0 |
| french-corrected | 1, 1, 1 | None | 0 | 0 | 0 | 0.0 |
| english | 0, 0, 0 | 63 | 2 | 2 | 0 | 9.8804 |

## french-diplomatic

```sh
cd sources/french-diplomatic; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 2644) in paragraph at lines 623--625`
- `Underfull \hbox (badness 1019) in paragraph at lines 2311--2312`
- `Underfull \hbox (badness 1052) in paragraph at lines 2395--2396`

Final-pass errors:

- `./fac_body.tex:2462: Missing $ inserted.`
- `./fac_body.tex:2462:  ==> Fatal error occurred, no output PDF file produced!`

## french-corrected

```sh
cd sources/french-corrected; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error fac.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 2644) in paragraph at lines 623--625`
- `Underfull \hbox (badness 1019) in paragraph at lines 2311--2312`
- `Underfull \hbox (badness 1052) in paragraph at lines 2395--2396`

Final-pass errors:

- `./fac_body.tex:2462: Missing $ inserted.`
- `./fac_body.tex:2462:  ==> Fatal error occurred, no output PDF file produced!`

## english

```sh
cd sources/english; pdflatex -interaction=nonstopmode -halt-on-error -file-line-error Serre_FAC_English_complete_reference_v2.tex  # repeated three times
```

Final-pass warnings:

- `Underfull \hbox (badness 1048) in paragraph at lines 50--59`
- `Underfull \hbox (badness 1014) in paragraph at lines 31--33`
- `Underfull \hbox (badness 1460) in paragraph at lines 116--122`
- `Overfull \hbox (9.8804pt too wide) in paragraph at lines 83--7`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'math shift' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing '\new@ifnextchar' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'subscript' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'superscript' on input line 11.`
- `Package hyperref Warning: Token not allowed in a PDF string (Unicode): (hyperref)                removing 'math shift' on input line 11.`
- `Underfull \hbox (badness 1270) in paragraph at lines 24--37`
- `Overfull \hbox (9.25131pt too wide) in paragraph at lines 56--61`

Final-pass errors:

None.
