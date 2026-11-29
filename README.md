# Jean-Pierre Serre, *Faisceaux algébriques cohérents* (FAC, 1955)

[Français](README.fr.md)

**Read online:** FAC ([French](https://kokunoyumeto.github.io/ega-fga-sga/fr/fac/), [English](https://kokunoyumeto.github.io/ega-fga-sga/en/fac/)). On the website each statement and numbered paragraph has its own address, the references are links and the text can be searched; the site is built from this repository.


Serre's "FAC", *Annals of Mathematics* (2) 61 (1955), pp. 197–278: coherent sheaves on algebraic varieties and their
cohomology. This edition gives the paper in LaTeX: the French as printed, the corrected French and an English
translation.

| | |
|---|---|
| [French as printed (PDF, 63 pages)][dip] | the text as printed, misprints included |
| [Corrected French (PDF, 63 pages)][cor] | misprints and slips of the print corrected, each with its reason |
| [English translation (PDF, 63 pages)][en] | English, from the corrected French |
| [LaTeX sources (ZIP)][zip] | the three layers below, also browsable in this repository |

- `french-diplomatic/`: the French as printed, including its misprints;
- `french-corrected/`: the French with the misprints and slips of the print corrected;
- `english/`: the English translation.

Build each with pdfLaTeX, three passes: `fac.tex` in `french-diplomatic/` or `french-corrected/`, and
`english/Serre_FAC_English_complete_reference_v2.tex`.

## How it was made

AI-transcribed and AI-translated, July–August 2026, from the scan of the *Annals* article
([10.2307/1969915](https://doi.org/10.2307/1969915)). A first-pass French transcription (Claude Opus 5 at effort max, the
user's default then, according to the project records) was checked against the scan and corrected by OpenAI Codex
(GPT-5.6, Ultra effort), which also made the English translation.

An English translation by Piotr Achinger and Łukasz Krupa already existed (2010,
[achinger.impan.pl/fac](https://achinger.impan.pl/fac/fac.pdf)). Numbers 1–79 of this English were translated before
it was known; numbers 80–81 were completed with it at hand for comparison, and were still translated from Serre's
French.

In November 2026 GPT-6 Astra (ChatGPT Pro mode) checked the whole edition against the scan, in two runs: the first
check of 18 November read every page in all three layers, and its continuation of 28 November re-read all 82 printed
pages in printed order against new 400 dpi renders, gave every recorded change a second reading against the scan,
searched the whole work for each kind of error it found, rebuilt the three books, looked at their pages, and wrote notes
on the mathematics. The records of the check are in [raw/check-2026-11-28](raw/check-2026-11-28/README.md), with both
prompts as sent; the whole record with its scan crops is a release asset.

## Quality

The check recorded **3,047 changes**: 2,985 confirmed at the second reading, 58 amended there, 4 withdrawn.

| Layer | Reading of the print | Misprint of the original | Translation | Terminology | Typesetting | Structure | Changes |
|---|---:|---:|---:|---:|---:|---:|---:|
| French as printed | 356 | 0 | 0 | 0 | 56 | 135 | 547 |
| Corrected French | 353 | 19 | 0 | 0 | 57 | 135 | 564 |
| English | 1,394 | 0 | 154 | 49 | 1 | 336 | 1,934 |
| Build | 0 | 0 | 0 | 0 | 2 | 0 | 2 |

The corrected French now differs from the print at 19 places on 16 pages, each with its reason in
[CORRECTIONS.tsv](raw/check-2026-11-28/CORRECTIONS.tsv) and a note. Among them: on p. 276 the "shortest possible"
primary decomposition is one in which no M^α *contains* the intersection of the others (the print says "is contained
in", which does not make the decomposition irredundant); on pp. 255–258 the statements on H^r of S(n) and of O(n) get
the restriction r ≥ 1 that they need (for r = 0 the top group is H^0, and the formula fails); on p. 263 the dual is
Hom_K(M, K), where the print has Hom_S; on p. 274 statement (a) gets p ≥ 1. The as-printed layer keeps the print at
every one of these places.

The notes ([NOTES.md](raw/check-2026-11-28/NOTES.md), 301 items) give the slips of the original with the corrected
statements, the steps whose proof the paper leaves to the reader with their checks, later results with exact
locators, and links to our other work; [CHECK_EVENTS.tsv](raw/check-2026-11-28/CHECK_EVENTS.tsv) records 526 check
events, each with what was actually done. The three books build with no error and no line or formula running into the
margin.

Before this release Claude (Claude Opus 5.5 at effort max) rebuilt the three books with pdfLaTeX (no error, no overfull
box, no missing character, 63 pages each), looked at pages of each, and compared the p. 276 decision with the scan and
with the mathematics: the print reads "n'est contenu dans", which the as-printed layer keeps, and irredundancy
requires the corrected "ne contient".

Errors may remain. Please report them as GitHub issues.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Our transcription,
translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are
not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under CC0
1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes any
reproduction, translation or other use of that work. This edition is published for educational, non-profit purposes,
and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open
a GitHub issue and we will take it down.

[dip]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-fr-diplomatic.pdf
[cor]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-fr-corrected.pdf
[en]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-en.pdf
[zip]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-sources.zip
