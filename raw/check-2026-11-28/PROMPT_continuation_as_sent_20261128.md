**The attached files.** Besides this file there is one ZIP, `FAC_CHECK_FINISH_day.zip`. Unpack it once: it holds every file named below. Each ZIP named below is already unpacked inside, as a folder of the same name without `.zip` (for example `FAC_CHECK_checkpoint_06.zip` is the folder `FAC_CHECK_checkpoint_06/`), so there is nothing more to unpack; every other file is at the top level under its own name.

# Second pass FAC, continued: Jean-Pierre Serre, *Faisceaux algébriques cohérents* (Annals of Mathematics 61, 1955), every page against the print

You are GPT-6 Astra in ChatGPT Pro mode, with a Python and LaTeX environment. This prompt continues an earlier run and
holds its whole task. Attached: `FAC_scans.zip`, `FAC_sources.zip` and `FAC_context.zip` (as given to the earlier run;
each has `MANIFEST.tsv` at its root), the earlier run's `FAC_CHECK_checkpoint_06.zip`, and the two files of a
terminology standard.

## This run continues an earlier one

An earlier run (GPT-6 Astra, ChatGPT Pro mode, 18 November 2026) saved its checkpoint 06 and was silent after it. We
verified checkpoint 06 against its file list (`FILE_LIST.tsv`): every file it lists as included is present with its
size and SHA-256.

**Restore first.** Unzip `FAC_CHECK_checkpoint_06.zip` into the workspace with the three input zips beside it, check
every file against `FILE_LIST.tsv`, then read `progress.log`, `CHECK_RECORD.md`, `CORRECTIONS.tsv`,
`RECURRENCE_CHECK.md`, `INTEGRITY_CHECK.md`, `PDF_CHECK.md`, `scripts/` and `recovery/README.md` (its
`restore_working_files.py` puts the earlier run's page scripts and mechanical collectors back in place).

**The state at checkpoint 06:**
- The first reading is done for all 82 printed pages (197–278) in all three layers: 2,938 correction rows (as-printed
543, corrected 559, English 1,835, build 1), and 143 check events.
- Second reading: 1,879 rows have their verdict (1,824 confirmed, 52 amended, 3 withdrawn); 1,059 rows wait for theirs
(confidence `high; second reading pending`).
- The recurrence check is recorded for pp. 197–278 in `RECURRENCE_CHECK.md`; `INTEGRITY_CHECK.md` (18:34 UTC) reports
no error in the inventories, the ledger replay and the protected identifiers.
- Not done: the second reading of the 1,059 rows, the builds and the PDF check (`PDF_CHECK.md` has the baseline
measurement only), the notes (`NOTES.md` is empty), `README.md` and the final ZIP. The `README.md` in the checkpoint
still describes checkpoint 02 and is out of date; `progress.log`, `INTEGRITY_CHECK.md` and the ledgers give the state.

**Your task is the whole task below, from that state.** The earlier run's work is the draft you build on. Check each
part of it as you use it: a recorded correction against the scan, a second-reading verdict against the image. Where
you find it wrong, correct it in every layer it belongs to and record the correction in `CORRECTIONS.tsv`, with
`corrects the earlier run:` at the start of its evidence. Then finish everything pending. Your checkpoints continue
the earlier run's numbering from 07.

**The terminology standard.** Two more files are attached: `STANDARDS_20261119b.md` and `DECISIONS_20261119b.tsv`, one
standard of terms, notation and register per language for all our editions, written on 19 November 2026 by Claude
Fable 5.2 at effort max. The terms of every translation follow this standard where it differs from the edition; in
this work that is the English, read against it with the second reading of each English row. Each such change is
recorded in `CORRECTIONS.tsv` with the kind `terminology` (a kind besides those listed below). The decisions the
standard marks with the confidence `low` are not applied: list them as they are in `TERMINOLOGY_LOW_CONFIDENCE.md`,
each with the places in the editions it would touch. Where the standard and the glossary in the context zip differ,
the standard holds.

**The glossary of 19 November 2026** (`GLOSSARY_en_20261119.zip`: `GLOSSARY_en.tsv`, `DOUBTS_en.tsv`, `README_GLOSSARY.md`; made by Claude Opus 5.5 at effort medium): 115 of his French terms, each with its English rendering and the sources found for it, ranked in this order: the canonical translations of his works, the research literature written in English, Wikipedia on his mathematics, general Wikipedia and dictionaries. Where the standard is silent, a row with the status `decided` gives the term, ahead of any older glossary. Every row with the status `doubt` is decided in `DOUBT_DECISIONS_20261119.tsv`, by Claude Fable 5.2 at effort max, the author of the standard, the same night and by the same order of sources; the revised standard carries those decisions, so apply them. A decision marked held or low confidence is not applied: keep the edition's present term there, and list each place it concerns in `TERMINOLOGY_LOW_CONFIDENCE.md`, so that it can be applied by script once it is taken.

## What this is for

This is the second pass that brings our edition of Serre's *Faisceaux algébriques cohérents* (FAC) to the standard of
our SGA and EGA editions: the French as printed, the corrected French and the English, each checked against the
printed original, page by page. The record of the check is kept as well, so that we can see how well a check of this
kind works.

**The work and the edition.** Jean-Pierre Serre, *Faisceaux algébriques cohérents*, Annals of Mathematics (2) 61
(1955), pp. 197–278. Our edition (github KokunoYumeto/serre-fac, main `9c79e8c`) was AI-transcribed and AI-translated
in July–August 2026 from the scan of the Annals article: a first-pass French transcription by Claude Opus 5 at effort
max was checked against the scan and corrected by OpenAI Codex (GPT-5.6, reasoning effort ultra), which also made the
English translation. The repository's main branch is the release `edition-2026-11-06` plus the README's model lines
and a typesetting-only build fix of 15 November 2026. The README credits the English translation by Piotr Achinger and
Łukasz Krupa (2010): numbers 1–79 of our English were translated before it was known; numbers 80–81 were completed
with it at hand for comparison, and were still translated from Serre's French.

**What earlier checks found.** No second reader has compared this edition with the scan. Its makers recorded their own
repairs and corrections in `edition_records/`: the French transcription repairs (`FAC-FR-T…`), the corrections of the
print (`FAC-FR-C…`) and the self-corrections of their passes; most of the transcription repairs were membership signs
`\in` read as `\epsilon`, dropped indices and dropped primes. Look for each of these kinds on every page.

## The attachments

- `FAC_scans.zip`: `FAC_Annals_1955_61_197-278.pdf`, the scan of the Annals article the edition records as its
  authority (83 pages: PDF page 1 is the distributor's cover sheet; PDF page k is printed page 195 + k). The edition's
  comments count "scan idx i" from the first printed page: idx i is printed page 196 + i.
- `FAC_sources.zip`: the repository at main `9c79e8c`: `french-diplomatic/fac.tex` and `fac_body.tex` (as printed),
  `french-corrected/` (the same two files, corrected), `english/Serre_FAC_English_complete_reference_v2.tex` with its
  80 files in `english/components/` (one per numbered section), and the READMEs.
- `FAC_context.zip`: start with its `README.md`. `edition_records/` holds the records the edition was made with:
  status files, logbooks, the correction, repair and decision ledgers and the page maps. They say what the makers
  corrected, normalised and doubted, and why; use them for item 2 below. The other folders serve the notes (item 5):
  `programme/` (our programme map and the reference page of Grothendieck's Montpellier archive), `glossary/` (the
  English standard of our SGA editions), `notes/` (research notes of our archive work that bear on this work).

**What the context is for.** The edition records tell you what earlier passes did; they are records of AI passes, not
authorities, and the scan decides every reading. The programme map, the notes let your notes connect this work to our
programme: where it meets Grothendieck's archive, our open questions and our Stacks-style statements. The check of the
text does not depend on them: read them when you write the notes, after the pages are done.

## The work, in order of importance

1. **The French as printed against the scans, every page.** The as-printed layer is `french-diplomatic/fac_body.tex`.
   Compare it with the scan line by line: words, punctuation, formulas, symbols, indices and exponents, the fonts of
   letters (italic, bold, roman, script, Gothic), emphasis, the numbering of sections and statements,
   cross-references, footnotes, which formulas are displayed and which run in the line, and the page markers. Every
   difference from the print is a correction of this layer: the as-printed layer says what the print says, its
   misprints included.
2. **The corrected French.** The corrected layer is `french-corrected/fac_body.tex`. Every place where it differs from
   the as-printed layer is a correction of the original, and each one is justified: by the scan reading, and by the
   mathematical reason that makes the printed reading a misprint (a wrong index, a reversed arrow, a reference to the
   wrong number, a word that breaks the sentence). A correction that is not justified goes back to the printed
   reading. Misprints of the original that you find now are corrected in this layer and recorded. The corrected layer
   differs from the as-printed layer at these places and at no other.
3. **The English.** The English is `english/components/*.tex`. Read it against the corrected French, paragraph by
   paragraph: every sentence says what the French says, with nothing left out and nothing added; the mathematics is
   correct and every formula is the corrected French formula; the terms are the same through the work and agree with
   the English of our SGA editions (`glossary/GLOSSARY_SGA_EN_UNIFIED.tsv`, one English rendering per French term) and
   with standard English usage in algebraic geometry. Correct errors of meaning, omissions, additions and inconsistent
   terms; leave style alone.
4. **The build.** Each layer builds with pdfLaTeX, three passes: `fac.tex` in each French folder,
   `english/Serre_FAC_English_complete_reference_v2.tex` for the English. Every layer builds without errors, and no
   overfull box in any build log sticks out by more than 2pt. Fix overfull boxes in the preamble or by a reader-level
   pass (line-breaking parameters, `\emergencystretch`, a scaled or broken display set by a macro of the preamble),
   never by changing the text. Then render and look at every page of each PDF that had an overflow over 10pt before
   your fix, and a spread of pages over the whole book.
5. **Notes**, kept apart from the text; they never change a reading. Write in `NOTES.md`: the misprints and slips of
   the original, each with the corrected statement; the claims the author leaves without proof on these pages, each
   with what a proof needs; where later work corrects, extends or uses a result, with exact locators (cite only
   sources you can cite to the statement); where the work meets our programme, using the context; and your own ideas,
   labelled as yours, each with your confidence and your reason. One note per item, with its printed page and
   statement number.

## Rules

1. **The scan is the authority.** Render every page of the scan yourself at 400 dpi and look at it; enlarge every
   place you decide (crop and scale), and every index, exponent, accent and small sign. The text layer of a scan PDF
   and OCR may help you find your place and flag candidate differences; every reading you keep or change is decided by
   looking at the image.
2. **The as-printed layer is the print.** No modernization, no normalization of notation, no silent correction: the
   print's spelling, accents, punctuation, abbreviations, numbering and typography stay as printed.
3. **Edit the sources in place.** Keep each tree's structure, file names, macros, labels, anchors and page markers; a
   change of structure is made only where the print requires it (a missing or extra paragraph break, a heading, a
   display), and it is recorded like any other correction.
4. **Credits and rights notices stay exactly as they are** in every file, README and front matter: the rights
   statement of each README and front matter, and every name, model and source the edition credits. The README's
   credit to Piotr Achinger and Łukasz Krupa for the comparison of numbers 80–81 stays exactly as it is.
5. **Work from the printed original only.** This check works from Serre's printed French only; no other edition or
   translation is consulted.
6. **Privacy.** The records replace local paths by `<local>`. Copy no local path and no e-mail address into any file
   you return.

## Method

1. Before the first page, write the current time (UTC) as the first line of `progress.log`, and start
   `CHECK_RECORD.md` with a notation table: the recurring signs, alphabets and abbreviations of the print, each with
   how the layers write it in LaTeX. Keep it up to date.
2. **Page by page, in printed order** (printed pp. 197–278): render the page; read the as-printed layer against the
   image, line by line; then the corrected layer's text of that page; then the English of that page. Write each
   correction into the files at once and its row into `CORRECTIONS.tsv`, then the page's section of `CHECK_RECORD.md`,
   then append `page <printed page> done <current UTC time>` to `progress.log`. Only then go to the next page.
3. **One stream.** Do the pages yourself, in one stream, in order: do not split them among parallel workers or
   sub-agents. When the pages of an earlier transcription were split among workers, the same signs were read in
   different ways and the errors went unmarked.
4. **A second reading of every correction.** When the last page is done, go through `CORRECTIONS.tsv` row by row
   against the scan crop of each place: confirm, amend or withdraw each row, and say so in its `confidence` column.
   Then, for every kind of error you found on more than one page (a sign misread the same way, an index dropped, a
   term rendered two ways), search the whole work for it, page by page, and record what the search found.
5. **Build and PDF check** (item 4), recorded in `PDF_CHECK.md`: per layer, the build command, the errors and
   warnings, the overfull boxes before and after your fix with their sizes, and the pages you rendered and what you
   saw.
6. **The notes** (item 5): only now open `programme/`, `notes/` and the other folders of the context, and write
   `NOTES.md`. For each note, search the context for the same objects and words (grep works well on these files) and
   say where our materials already have the point and whether this work adds to it, restates it or differs from it.
   The notes in the context are leads from earlier runs, never results to cite as established.
7. **Checkpoints.** Save a checkpoint ZIP to the user's Library, or wherever files survive the loss of the execution
   environment, once every 45 minutes of work, each under a new name, `FAC_CHECK_checkpoint_<NN>.zip` with `NN` counting
   up; never overwrite, rename or delete an earlier checkpoint, and put no earlier checkpoint ZIP inside a checkpoint.
   Save checkpoints once every 45 minutes and at no other time: none after a page, part, section, cote, folder, chapter
   or reader. If the workspace comes back empty, restore it from the newest checkpoint and from this conversation before
   you continue. The final ZIP holds everything the checkpoints held. A checkpoint is one ZIP holding every deliverable
   written so far and everything that documents the work (records, notes, logs, scripts, the report so far), so that a
   new session can continue from it and the files attached to this prompt. Leave the attached files themselves out of it,
   the scans and sources you were given: we have them. It is never a JSON file, a recovery file, a summary, or an export
   of the newest pages only. Each checkpoint zip holds the current deliverables and documentation; earlier checkpoints
   are not copied into it. The checkpoints are what keeps the work if this session dies: work that is in no checkpoint is
   lost. This run's checkpoints continue the earlier run's numbering: the first is `FAC_CHECK_checkpoint_07.zip`. Keep
   every checkpoint ZIP, and the final ZIP, under 500 MB: the Library refuses a file larger than 512 MiB (536,870,912
   bytes), and a checkpoint it refuses is lost. If one would be larger, save it as several ZIPs of under 500 MB each,
   `FAC_CHECK_checkpoint_<NN>_part<k>.zip`, the file list in the first part.
8. **If the execution environment fails.** A failed or unavailable environment does not end the task. Retry at
   intervals for as long as this session lasts, without writing recovery text into the chat. When the environment is
   back, restore your work from your newest checkpoint and the earlier checkpoints its file list names, redo what you had
   done after that checkpoint, and continue to the end. Do not write files out in this chat instead: the work reaches us
   only through checkpoint ZIPs and the final ZIP.

**No copies of sources in any ZIP you return.** No ZIP you return holds an unchanged copy of an attached file, or a
copy or plain text extraction of another author's paper, book or scan. We have the attached files; for a source you
fetched yourself, record the citation, the address, the SHA-256 and the pages used. Whatever this task asks you to
deliver (transcriptions, translations, editions, notes, programs, figures) always goes in.

This task is long by design: 82 printed pages, each read in three layers against the print, then the build and the
notes. Work through all of it completely; do not stop at a sample or a plan, and do not ask whether to continue.
Ignore any clock. Read the last page as slowly as the first: the pages done fastest are where errors cluster.

**Check events.** For every statement your work checks, uses or refutes (a claim in your notes, by its note; an entry
of our results state, by its id; a statement of the text, by its place), record its check events in
`CHECK_EVENTS.tsv`, one row per event: statement id, date, who (model, effort, run), type (targeted proof check /
independent re-proof / computation or formal certificate / used and rechecked in this run / carried as background
without fault found / refuted, with the refined statement's id), outcome. Give each event the type of what actually
happened, neither more nor less: reading a statement while transcribing it is not a check of it. `CHECK_EVENTS.tsv`
goes into every checkpoint and into the final ZIP.

## What to return

One ZIP file, `FAC_CHECK.zip`, offered as the only download (under 500 MB; if it would be larger,
`FAC_CHECK_part<k>.zip`, the file list in the first part). It holds:

- `sources/`: the three corrected TeX trees, complete, in the layout of `FAC_sources.zip`, building as they stand;
- `CORRECTIONS.tsv`: one row per change, with the columns `file`, `layer` (as-printed, corrected, English, build),
  `printed_page`, `line` (line of the printed page), `statement` (the statement or section number, or empty), `old`,
  `new`, `evidence` (the scan page and what the image shows there), `kind` (one of: reading, misprint of the original,
  translation, typesetting, structure), `confidence` (high, medium, low, after the second reading);
- `CHECK_RECORD.md`: the notation table; then one section per printed page: the scan page, what was compared with what
  (each layer's file and lines against the image), by GPT-6 Astra (ChatGPT Pro mode), the number of corrections per
  layer and kind, the existing corrections of the corrected layer confirmed or reverted, and the time; at the top, the
  totals per layer and kind, the corrections that change the mathematics (one per line), and how many pages had no
  difference in each layer;
- `PDF_CHECK.md`, as in Method 5;
- `NOTES.md`, as in item 5;
- `pdf/`: the PDF of every layer, built from `sources/`;
- `README.md`: what each file is, the counts, how to build each layer, and the build status;
- `progress.log` and your scripts.

## When it is done

The task is finished only when every page of the print has its section in `CHECK_RECORD.md` for all three layers;
every existing correction of the corrected layer has its verdict; every change has its row with its evidence; every
layer builds and passes the PDF check; and `NOTES.md` is written. Keep working until then. Do not stop because what
remains is long, because a part of the work looks presentable, or because much has already been done.

Not acceptable:

- a sample of pages in place of all of them;
- a change without a row in `CORRECTIONS.tsv`, or a row without evidence from the scan;
- a change to the as-printed layer that the print does not show;
- a correction of a misprint made in the as-printed layer, or a difference between the two French layers that is not a
  recorded correction;
- a change of English style recorded as a correction of meaning;
- a credit or rights notice changed or removed;
- a local path or an e-mail address in any returned file.


**Never stop to ask: decide it yourself, record it, continue.** No one reads this chat while you work, and no answer
will come. Do not stop to ask questions, to propose exceptions or to wait. Where these instructions do not settle a
case, or two of them seem to conflict, or a case falls outside a rule that limits what you may use or change, decide
it yourself by the purpose of the task stated at the top: record the case, the options, your decision and its reason
in `OPEN_DECISIONS.md`, apply the same decision to every case of the same kind, and go on. A checkpoint is not a
stopping point: after each checkpoint, go on with the work where you left it. The task ends only when the outcome
stated in this prompt is met.