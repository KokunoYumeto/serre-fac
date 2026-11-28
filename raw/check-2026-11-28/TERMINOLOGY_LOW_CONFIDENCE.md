# Terminology decisions held, low-confidence, or unresolved

Current FAC locator capture: 2026-11-28 05:29:56 UTC.

## Scope and application status

This report preserves the exact decision wording and supplied status/confidence fields for every held or low-confidence entry identified in the supplied revision-b materials. It also retains the two undecided Chinese entries and the Chinese representable-functor entry awaiting a book check. No held, low-confidence, or unresolved change was applied by this report.

The supplied FAC source tree contains French as printed, corrected French, and English. Every held/low/unresolved record listed here names Chinese, Japanese, Korean, Spanish, Brazilian Portuguese, or German; the count of FAC translation files in each record's named language is **0**. The relevant `en` and `all` decision rows contain no held or low-confidence entry. French/English lexical occurrence groups below locate the named terms in the actual FAC text without assigning a mathematical sense or prescribing a replacement.

All source occurrences below have exact file/line/column locators and hashes in `run_20261128/terminology/final_02/held_low_fac_occurrences.tsv`. They use source-page markers for French and the component's supplied authority range for English. A zero count means zero matches of the explicitly listed lexical queries in this capture.

## Counts and the retained revision-b discrepancy

`DECISIONS_20261119b.tsv` has 70 data rows: 42 high, 28 medium, and 0 low. Four rows contain a hold. `DOUBT_DECISIONS_20261119.tsv` contributes six explicitly held rows, seven explicitly low-confidence rows, two undecided rows, and one additional row whose basis awaits a book check. Two low-confidence prose notices are retained from the standard, giving **22 records** here. Rows appearing in both input tables remain separately identified.

The opening 67-row/2-low count in the standard describes its earlier version. The footer at line 225 calls Chinese limit vocabulary and Korean fibre low-confidence. Revised decision-table lines 52 and 56 each carry confidence `medium`; their exact fields are provided with that footer entry below. This report preserves both records and applies neither language decision to the FAC source trees.

## Record index

| Source locator | Language | Recorded flag | FAC lexical group | French as printed | Corrected French | English |
|---|---|---|---|---:|---:|---:|
| DECISIONS_20261119b.tsv:24 | es | held | G01 | 21 | 21 | 19 |
| DECISIONS_20261119b.tsv:49 | zh-Hans | held | G02 | 0 | 0 | 0 |
| DECISIONS_20261119b.tsv:50 | zh-Hans | held | G05 | 0 | 0 | 0 |
| DECISIONS_20261119b.tsv:51 | zh-Hans | held | G06 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:3 | zh | held | G02 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:4 | zh | held | G03 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:5 | zh | secondhand witness awaiting book check; no explicit held/low label | G04 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:6 | zh | held | G07 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:7 | zh | held | G05 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:10 | zh | undecided | G08 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:11 | zh | undecided | G09 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:26 | zh | low confidence | G10 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:40 | ja | low confidence | G08 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:44 | ja | low confidence | G11 | 6 | 6 | 6 |
| DOUBT_DECISIONS_20261119.tsv:108 | es | held | G12 | 21 | 21 | 19 |
| DOUBT_DECISIONS_20261119.tsv:111 | es | held | G13 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:114 | es | low confidence | G14 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:131 | pt-BR | low confidence | G15 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:133 | pt-BR | low confidence | G14 | 0 | 0 | 0 |
| DOUBT_DECISIONS_20261119.tsv:146 | de | low confidence | G16 | 0 | 0 | 0 |
| STANDARDS_20261119b.md:162-163 | zh-Hans | low-confidence prose notice | G10 | 0 | 0 | 0 |
| STANDARDS_20261119b.md:225 | zh-Hans; ko | low-confidence prose notice | G17 | 25 | 25 | 25 |

## Exact supplied records

The blocks below reproduce the supplied fields. A confidence/status field absent from an input row remains absent; the report does not create a confidence judgment. Edition counts, edition names, and documentary locators inside those fields are retained as supplied. The tables provide aggregate edition references for these decisions; no additional edition files or line locators have been invented.

### DECISIONS_20261119b.tsv:24 — es — corps, champ

Retained flag: held. FAC occurrence group: **G01**. Translation files in the row's named language: **0**.

```json
{
  "language": "es",
  "concept": "corps, champ",
  "renderings_in_our_editions_with_counts": "EGA / SGA 1, 7 I, 7 II: cuerpo 1,153 / 487; campo 11 / 11",
  "canon_attestation": "silent",
  "decision": "campo for corps; stack for champ. Held: the editions keep cuerpo and campo until Cosechas y Siembras (Navarro and Carmona) is checked.",
  "reason": "Level 2: \"sobre un campo\", \"campo finito\" and the like 143 in 8 papers, cuerpo 3 in 2. Level 1 exists and was not read.",
  "confidence": "medium",
  "replaces_and_why": "replaces \"cuerpo for corps, campo for champ\" of 19 Nov: the research literature writes campo for the field"
}
```

### DECISIONS_20261119b.tsv:49 — zh-Hans — espace annelé

Retained flag: held. FAC occurrence group: **G02**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh-Hans",
  "concept": "espace annelé",
  "renderings_in_our_editions_with_counts": "EGA / Stacks: 赋环空间 190 / 74; 环层空间 0 / 136; 带环空间 3 / 24; 环积空间 0 / 0",
  "canon_attestation": "CURATED_TERM_EVIDENCE.csv: 环层空间 (陈华一, Arakelov monograph §2.3, pp. 17-18; confidence high); 环积空间 and 赋环空间 rejected",
  "decision": "环层空间 on what can be read. Stacks changes now. The EGA keeps its present term until the published Chinese EGA is checked: if it has 环积空间, that form holds in EGA, FGA and SGA.",
  "reason": "Canon; Stacks itself is split 136 to 98, so both editions change.",
  "confidence": "medium",
  "replaces_and_why": "adds the hold: level 1 (the published translation) is known second-hand; to check against the book"
}
```

### DECISIONS_20261119b.tsv:50 — zh-Hans — lisse

Retained flag: held. FAC occurrence group: **G05**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh-Hans",
  "concept": "lisse",
  "renderings_in_our_editions_with_counts": "EGA / Stacks: 光滑 32 / 3,253; 平滑 313 / 23",
  "canon_attestation": "OFFICIAL_ATTESTATIONS.csv: 光滑概形 (数学名词 1993, no. 04.1115); CURATED_TERM_EVIDENCE.csv: 光滑态射 (杨奇林 §4.23), 平滑态射 recorded as the register of the published Chinese EGA",
  "decision": "光滑 on what can be read. The EGA keeps 平滑 until the published Chinese EGA is checked: if it has 平滑, that form holds in EGA, FGA and SGA and Stacks keeps 光滑.",
  "reason": "The national term and the research usage.",
  "confidence": "medium",
  "replaces_and_why": "adds the hold, as espace annelé; to check against the book"
}
```

### DECISIONS_20261119b.tsv:51 — zh-Hans — propre

Retained flag: held. FAC occurrence group: **G06**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh-Hans",
  "concept": "propre",
  "renderings_in_our_editions_with_counts": "EGA / Stacks: 固有 179 / 1,465; 紧合 133 / 1; 逆紧 49 / 90",
  "canon_attestation": "CURATED_TERM_EVIDENCE.csv: 固有态射 (李文威 §10.2, pp. 298-301); 紧合态射 recorded as the register of the published Chinese EGA",
  "decision": "固有态射 on what can be read. The EGA keeps its present terms until the published Chinese EGA is checked: if it has 紧合, that form holds in EGA, FGA and SGA.",
  "reason": "Canon; the EGA is split 179 to 133.",
  "confidence": "medium",
  "replaces_and_why": "adds the hold, as espace annelé; to check against the book"
}
```

### DOUBT_DECISIONS_20261119.tsv:3 — zh — espace annelé

Retained flag: held. FAC occurrence group: **G02**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "espace annelé",
  "decision": "环层空间",
  "basis": "level 2 (陈华一, monograph); level 1 环积空间 is known second-hand only: to check against the book (《代数几何学原理 I》); if the book has it, 环积空间 holds in EGA, FGA and SGA",
  "changes_the_standard": "no; held in the EGA until the book is checked (Stacks changes now)"
}
```

### DOUBT_DECISIONS_20261119.tsv:4 — zh — espace localement annelé

Retained flag: held. FAC occurrence group: **G03**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "espace localement annelé",
  "decision": "局部环层空间",
  "basis": "follows espace annelé; to check against the book",
  "changes_the_standard": "no; held in the EGA until the book is checked"
}
```

### DOUBT_DECISIONS_20261119.tsv:5 — zh — foncteur représentable

Retained flag: secondhand witness awaiting book check; no explicit held/low label. FAC occurrence group: **G04**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "foncteur représentable",
  "decision": "可表函子",
  "basis": "level 2 (11 in 5 sources) and the EGA; level 1 可表识函子 second-hand: to check against the book",
  "changes_the_standard": "new (not in the standard)"
}
```

### DOUBT_DECISIONS_20261119.tsv:6 — zh — propre (morphisme)

Retained flag: held. FAC occurrence group: **G07**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "propre (morphisme)",
  "decision": "固有态射",
  "basis": "level 2 (李文威); level 1 紧合 second-hand (the publisher's table of contents of volume II has \"5.4 紧合态射\"): to check against the book; if confirmed, 紧合 holds in EGA, FGA and SGA",
  "changes_the_standard": "no; held in the EGA until the book is checked"
}
```

### DOUBT_DECISIONS_20261119.tsv:7 — zh — lisse

Retained flag: held. FAC occurrence group: **G05**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "lisse",
  "decision": "光滑",
  "basis": "level 2 (295 in 11 sources) and the national list of 1993; level 1 平滑 second-hand: to check against the book; if confirmed, 平滑 holds in EGA, FGA and SGA",
  "changes_the_standard": "no; held in the EGA until the book is checked"
}
```

### DOUBT_DECISIONS_20261119.tsv:10 — zh — radiciel

Retained flag: undecided. FAC occurrence group: **G08**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "radiciel",
  "decision": "the edition's present term stays",
  "basis": "no level 2-3 witness for the morphism sense (纯不可分 is the field sense; 根性 is a proposal without evidence); to check against the book",
  "changes_the_standard": "new (not in the standard); undecided"
}
```

### DOUBT_DECISIONS_20261119.tsv:11 — zh — universellement fermé

Retained flag: undecided. FAC occurrence group: **G09**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "universellement fermé",
  "decision": "泛闭 in the EGA; the present terms elsewhere",
  "basis": "no level 2-3 witness; our editions have 泛闭 84 and 万有闭 132, and the published EGA has 广泛闭 in its table of contents: to check against the book",
  "changes_the_standard": "new (not in the standard); undecided"
}
```

### DOUBT_DECISIONS_20261119.tsv:26 — zh — motif

Retained flag: low confidence. FAC occurrence group: **G10**. Translation files in the row's named language: **0**.

```json
{
  "language": "zh",
  "french_term": "motif",
  "decision": "Motive (Latin script)",
  "basis": "level 2 (徐克舰 2012, on his motives); 动机 is also the ordinary word for motivation",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### DOUBT_DECISIONS_20261119.tsv:40 — ja — radiciel

Retained flag: low confidence. FAC occurrence group: **G08**. Translation files in the row's named language: **0**.

```json
{
  "language": "ja",
  "french_term": "radiciel",
  "decision": "根基的",
  "basis": "no witness; the edition's term stays",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### DOUBT_DECISIONS_20261119.tsv:44 — ja — filtrant

Retained flag: low confidence. FAC occurrence group: **G11**. Translation files in the row's named language: **0**.

```json
{
  "language": "ja",
  "french_term": "filtrant",
  "decision": "フィルター付き",
  "basis": "no level-2 form; level 3 has 有向, which renders \"directed\"; edition majority",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### DOUBT_DECISIONS_20261119.tsv:108 — es — corps (commutatif)

Retained flag: held. FAC occurrence group: **G12**. Translation files in the row's named language: **0**.

```json
{
  "language": "es",
  "french_term": "corps (commutatif)",
  "decision": "campo",
  "basis": "level 2: \"sobre un campo\", \"campo finito\" and the like 143 in 8 papers, cuerpo 3 in 2 (recount); level 3 agrees; level 1 (Cosechas y Siembras, Navarro and Carmona) was not read: to check against the book",
  "changes_the_standard": "yes: replaces cuerpo; held until the book is checked"
}
```

### DOUBT_DECISIONS_20261119.tsv:111 — es — champ

Retained flag: held. FAC occurrence group: **G13**. Translation files in the row's named language: **0**.

```json
{
  "language": "es",
  "french_term": "champ",
  "decision": "stack",
  "basis": "follows corps, since campo cannot be both; one paper has stack by the glossary's count; to check against the book",
  "changes_the_standard": "yes: replaces campo; held until the book is checked"
}
```

### DOUBT_DECISIONS_20261119.tsv:114 — es — anneau de valuation

Retained flag: low confidence. FAC occurrence group: **G14**. Translation files in the row's named language: **0**.

```json
{
  "language": "es",
  "french_term": "anneau de valuation",
  "decision": "anillo de valuación",
  "basis": "level 2 (2 in one paper); the editions have valoración 158",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### DOUBT_DECISIONS_20261119.tsv:131 — pt-BR — schéma en groupes

Retained flag: low confidence. FAC occurrence group: **G15**. Translation files in the row's named language: **0**.

```json
{
  "language": "pt-BR",
  "french_term": "schéma en groupes",
  "decision": "esquema em grupos",
  "basis": "his form; level 3 has one place of esquema de grupos; no level-2 witness",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### DOUBT_DECISIONS_20261119.tsv:133 — pt-BR — anneau de valuation

Retained flag: low confidence. FAC occurrence group: **G14**. Translation files in the row's named language: **0**.

```json
{
  "language": "pt-BR",
  "french_term": "anneau de valuation",
  "decision": "anel de valoração",
  "basis": "no outside witness (none of the three forms is in the canon corpus); edition majority 49, 40, 19",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### DOUBT_DECISIONS_20261119.tsv:146 — de — multiplicité (modulaire)

Retained flag: low confidence. FAC occurrence group: **G16**. Translation files in the row's named language: **0**.

```json
{
  "language": "de",
  "french_term": "multiplicité (modulaire)",
  "decision": "Multiplizität",
  "basis": "the level-2 count of Mannigfaltigkeit (46 in 7) is the manifold; Multiplizität 2 in 1",
  "changes_the_standard": "new (not in the standard); low confidence"
}
```

### STANDARDS_20261119b.md:162-163 — zh-Hans — motif

Retained flag: low-confidence prose notice. FAC occurrence group: **G10**. Translation files in the row's named language: **0**.

```json
{
  "lines_162_163": "  - New: 景 (site), 导出子 (dérivateur), 逆像 (image réciproque), 覆叠 (revêtement), pro-有限, 可表函子, Motive in Latin\n    script for motif (low confidence)."
}
```

### STANDARDS_20261119b.md:225 — zh-Hans; ko — Chinese limit vocabulary; Korean fibre

Retained flag: low-confidence prose notice. FAC occurrence group: **G17**. Translation files in the row's named language: **0**.

```json
{
  "line": "- Chinese limit vocabulary (no canon row) and the Korean fibre: decided with low confidence."
}
```

The corresponding revised table records retain these edition locators and confidence fields:

```json
[
  {
    "source": "DECISIONS_20261119b.tsv:52",
    "language": "zh-Hans",
    "concept": "limites",
    "renderings_in_our_editions_with_counts": "EGA / Stacks: 归纳极限 179 / 0; 余极限 26 / 1,096; 逆极限 115 / 39; 射影极限 0 / 0",
    "canon_attestation": "silent (no row for 余极限, 逆极限 or 正向极限 in CURATED_TERM_EVIDENCE.csv or OFFICIAL_ATTESTATIONS.csv)",
    "decision": "归纳极限, 投射极限 (归纳系, 投射系) for the French pair; 余极限 for the Stacks word colimit",
    "reason": "Level 2: 李文威《代数学方法》 I, ch. 2, defines the pair 归纳极限 / 投射极限.",
    "confidence": "medium",
    "replaces_and_why": "replaces \"逆极限 kept\" of 19 Nov: a level-2 witness was found"
  },
  {
    "source": "DECISIONS_20261119b.tsv:56",
    "language": "ko",
    "concept": "fibre of a morphism",
    "renderings_in_our_editions_with_counts": "EGA / Stacks: 섬유 36 / 2,118 (of which 섬유곱 4 / 761); \"의 올\" 15 / 568; 올곱 0 / 228",
    "canon_attestation": "ko-kr TERM_LEDGER.jsonl: 올 preferred, alternatives 섬유, 파이버, status \"externally supported with local conflict\" (KMS dictionary: fiber: 파이버, 올); ag_ko terms.jsonl: 사상의 섬유",
    "decision": "올 for the fibre; 올곱 for the fibre product",
    "reason": "Level 3: Korean Wikipedia has 올 154 and 올곱 12; the canon ledger calls 섬유곱 a provisional local register.",
    "confidence": "medium",
    "replaces_and_why": "replaces \"섬유곱\" of 19 Nov: level 3 has 올곱, and it pairs with 올"
  }
]
```

## FAC lexical occurrence groups

Every row below gives exact observed spelling and source location. The searches include the displayed singular/plural forms only. Source synonyms, formula-only references, and inferred conceptual correspondences are not added to these literal counts.

### G01 — corps, champ

French queries: `corps`, `champ`, `champs`.

English queries: `field`, `fields`, `stack`, `stacks`.

| File | Source line:column | Printed page or component range | Exact match |
|---|---|---|---|
| `sources/french-diplomatic/fac_body.tex` | 37:430 | 198 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 37:451 | 198 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1064:51 | 222 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1109:164 | 224 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1111:152 | 224 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1115:267 | 224 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1242:13 | 228 | `Corps` |
| `sources/french-diplomatic/fac_body.tex` | 1261:635 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1261:1023 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1261:1105 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1265:421 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1267:116 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1267:136 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:72 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:182 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:261 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:549 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:571 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1347:1116 | 233 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1401:16 | 235 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 3257:233 | 277 | `corps` |
| `sources/french-corrected/fac_body.tex` | 37:430 | 198 | `corps` |
| `sources/french-corrected/fac_body.tex` | 37:451 | 198 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1064:51 | 222 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1109:164 | 224 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1111:152 | 224 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1115:267 | 224 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1242:13 | 228 | `Corps` |
| `sources/french-corrected/fac_body.tex` | 1261:635 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1261:1023 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1261:1105 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1265:421 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1267:116 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1267:136 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:72 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:182 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:261 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:549 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:571 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1347:1116 | 233 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1401:16 | 235 | `corps` |
| `sources/french-corrected/fac_body.tex` | 3257:233 | 277 | `corps` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 35:473 | 197--200 | `field` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 35:486 | 197--200 | `field` |
| `sources/english/components/028_II_1_30_spaces_condition_A.tex` | 12:90 | 222--224 | `field` |
| `sources/english/components/029_II_1_31_locally_closed_affine_subsets.tex` | 14:142 | 224--225 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 8:13 | 228--230 | `Field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 37:36 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 41:165 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 48:91 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 48:328 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 48:359 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 50:96 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 50:206 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 50:284 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 53:28 | 228--230 | `field` |
| `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex` | 20:28 | 234--236 | `field` |
| `sources/english/components/079_III_6_81_degree_characteristic_function.tex` | 68:1 | 276--277 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 41:72 | 228--230 | `fields` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 53:50 | 228--230 | `fields` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 24:435 | 233 | `fields` |

### G02 — espace annelé

French queries: `espace annelé`, `espaces annelés`.

English queries: `ringed space`, `ringed spaces`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G03 — espace localement annelé

French queries: `espace localement annelé`, `espaces localement annelés`.

English queries: `locally ringed space`, `locally ringed spaces`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G04 — foncteur représentable

French queries: `foncteur représentable`, `foncteurs représentables`.

English queries: `representable functor`, `representable functors`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G05 — lisse

French queries: `lisse`, `lisses`.

English queries: `smooth`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G06 — propre

French queries: `propre`, `propres`.

English queries: `proper`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G07 — propre (morphisme)

French queries: `propre`, `propres`.

English queries: `proper`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G08 — radiciel

French queries: `radiciel`, `radicielle`, `radiciels`, `radicielles`.

English queries: `radicial`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G09 — universellement fermé

French queries: `universellement fermé`, `universellement fermée`.

English queries: `universally closed`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G10 — motif

French queries: `motif`, `motifs`.

English queries: `motive`, `motives`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G11 — filtrant

French queries: `filtrant`, `filtrante`, `filtrants`, `filtrantes`.

English queries: `filtered`, `filtering`, `directed`.

| File | Source line:column | Printed page or component range | Exact match |
|---|---|---|---|
| `sources/french-diplomatic/fac_body.tex` | 114:356 | 200 | `filtrant` |
| `sources/french-diplomatic/fac_body.tex` | 120:88 | 200 | `filtrant` |
| `sources/french-diplomatic/fac_body.tex` | 641:574 | 215 | `filtrant` |
| `sources/french-diplomatic/fac_body.tex` | 645:249 | 215 | `filtrant` |
| `sources/french-diplomatic/fac_body.tex` | 1090:26 | 223 | `filtrant` |
| `sources/french-corrected/fac_body.tex` | 114:356 | 200 | `filtrant` |
| `sources/french-corrected/fac_body.tex` | 120:88 | 200 | `filtrant` |
| `sources/french-corrected/fac_body.tex` | 641:574 | 215 | `filtrant` |
| `sources/french-corrected/fac_body.tex` | 645:249 | 215 | `filtrant` |
| `sources/french-corrected/fac_body.tex` | 1090:26 | 223 | `filtrant` |
| `sources/french-diplomatic/fac_body.tex` | 639:313 | 215 | `filtrante` |
| `sources/french-corrected/fac_body.tex` | 639:313 | 215 | `filtrante` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 116:363 | 197--200 | `filtering` |
| `sources/english/components/002_I_1_3_construction_of_sheaves.tex` | 12:101 | 200--201 | `filtering` |
| `sources/english/components/020_I_3_22_cohomology_groups_of_X.tex` | 9:207 | 215 | `filtering` |
| `sources/english/components/020_I_3_22_cohomology_groups_of_X.tex` | 13:475 | 215 | `filtering` |
| `sources/english/components/020_I_3_22_cohomology_groups_of_X.tex` | 22:225 | 215 | `filtering` |
| `sources/english/components/028_II_1_30_spaces_condition_A.tex` | 48:25 | 222--224 | `filtering` |

### G12 — corps (commutatif)

French queries: `corps`.

English queries: `field`, `fields`.

| File | Source line:column | Printed page or component range | Exact match |
|---|---|---|---|
| `sources/french-diplomatic/fac_body.tex` | 37:430 | 198 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 37:451 | 198 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1064:51 | 222 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1109:164 | 224 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1111:152 | 224 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1115:267 | 224 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1242:13 | 228 | `Corps` |
| `sources/french-diplomatic/fac_body.tex` | 1261:635 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1261:1023 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1261:1105 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1265:421 | 229 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1267:116 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1267:136 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:72 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:182 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:261 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:549 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1269:571 | 230 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1347:1116 | 233 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 1401:16 | 235 | `corps` |
| `sources/french-diplomatic/fac_body.tex` | 3257:233 | 277 | `corps` |
| `sources/french-corrected/fac_body.tex` | 37:430 | 198 | `corps` |
| `sources/french-corrected/fac_body.tex` | 37:451 | 198 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1064:51 | 222 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1109:164 | 224 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1111:152 | 224 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1115:267 | 224 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1242:13 | 228 | `Corps` |
| `sources/french-corrected/fac_body.tex` | 1261:635 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1261:1023 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1261:1105 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1265:421 | 229 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1267:116 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1267:136 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:72 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:182 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:261 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:549 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1269:571 | 230 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1347:1116 | 233 | `corps` |
| `sources/french-corrected/fac_body.tex` | 1401:16 | 235 | `corps` |
| `sources/french-corrected/fac_body.tex` | 3257:233 | 277 | `corps` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 35:473 | 197--200 | `field` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 35:486 | 197--200 | `field` |
| `sources/english/components/028_II_1_30_spaces_condition_A.tex` | 12:90 | 222--224 | `field` |
| `sources/english/components/029_II_1_31_locally_closed_affine_subsets.tex` | 14:142 | 224--225 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 8:13 | 228--230 | `Field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 37:36 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 41:165 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 48:91 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 48:328 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 48:359 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 50:96 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 50:206 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 50:284 | 228--230 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 53:28 | 228--230 | `field` |
| `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex` | 20:28 | 234--236 | `field` |
| `sources/english/components/079_III_6_81_degree_characteristic_function.tex` | 68:1 | 276--277 | `field` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 41:72 | 228--230 | `fields` |
| `sources/english/components/034_II_1_36_rational_function_field.tex` | 53:50 | 228--230 | `fields` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 24:435 | 233 | `fields` |

### G13 — champ

French queries: `champ`, `champs`.

English queries: `stack`, `stacks`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G14 — anneau de valuation

French queries: `anneau de valuation`, `anneaux de valuation`.

English queries: `valuation ring`, `valuation rings`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G15 — schéma en groupes

French queries: `schéma en groupes`, `schémas en groupes`.

English queries: `group scheme`, `group schemes`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G16 — multiplicité (modulaire)

French queries: `multiplicité modulaire`, `multiplicités modulaires`, `multiplicité`, `multiplicités`.

English queries: `modular multiplicity`, `modular multiplicities`, `multiplicity`, `multiplicities`.

Observed lexical occurrences: **0 French as printed; 0 corrected French; 0 English**.

### G17 — Chinese limit vocabulary; Korean fibre

French queries: `limite inductive`, `limites inductives`, `limite projective`, `limites projectives`, `fibre`, `fibres`.

English queries: `inductive limit`, `inductive limits`, `direct limit`, `direct limits`, `inverse limit`, `inverse limits`, `projective limit`, `projective limits`, `fiber`, `fibers`.

| File | Source line:column | Printed page or component range | Exact match |
|---|---|---|---|
| `sources/french-diplomatic/fac_body.tex` | 114:290 | 200 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 120:53 | 200 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 137:264 | 200 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 253:656 | 205 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 645:159 | 215 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 649:77 | 215 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 724:712 | 216 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 746:11 | 217 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 1051:148 | 222 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 2089:151 | 254 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 2260:758 | 257 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 114:290 | 200 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 120:53 | 200 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 137:264 | 200 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 253:656 | 205 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 645:159 | 215 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 649:77 | 215 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 724:710 | 216 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 746:11 | 217 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 1051:148 | 222 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 2089:151 | 254 | `limite inductive` |
| `sources/french-corrected/fac_body.tex` | 2260:758 | 257 | `limite inductive` |
| `sources/french-diplomatic/fac_body.tex` | 269:784 | 205 | `limites inductives` |
| `sources/french-diplomatic/fac_body.tex` | 2089:328 | 254 | `limites inductives` |
| `sources/french-corrected/fac_body.tex` | 269:784 | 205 | `limites inductives` |
| `sources/french-corrected/fac_body.tex` | 2089:328 | 254 | `limites inductives` |
| `sources/french-diplomatic/fac_body.tex` | 1215:367 | 227 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1339:50 | 233 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1339:109 | 233 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1339:203 | 233 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1341:359 | 233 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1694:110 | 242 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1699:90 | 243 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 2369:66 | 260 | `fibre` |
| `sources/french-diplomatic/fac_body.tex` | 3332:88 | 278 | `Fibre` |
| `sources/french-corrected/fac_body.tex` | 1215:367 | 227 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 1339:50 | 233 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 1339:109 | 233 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 1339:203 | 233 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 1341:359 | 233 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 1694:110 | 242 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 1699:90 | 243 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 2369:66 | 260 | `fibre` |
| `sources/french-corrected/fac_body.tex` | 3332:88 | 278 | `Fibre` |
| `sources/french-diplomatic/fac_body.tex` | 1339:502 | 233 | `fibres` |
| `sources/french-diplomatic/fac_body.tex` | 1673:52 | 242 | `fibres` |
| `sources/french-diplomatic/fac_body.tex` | 1701:237 | 243 | `fibres` |
| `sources/french-corrected/fac_body.tex` | 1339:502 | 233 | `fibres` |
| `sources/french-corrected/fac_body.tex` | 1673:52 | 242 | `fibres` |
| `sources/french-corrected/fac_body.tex` | 1701:237 | 243 | `fibres` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 29:1028 | 197--200 | `direct limit` |
| `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex` | 116:308 | 197--200 | `direct limit` |
| `sources/english/components/002_I_1_3_construction_of_sheaves.tex` | 12:79 | 200--201 | `direct limit` |
| `sources/english/components/002_I_1_3_construction_of_sheaves.tex` | 32:162 | 200--201 | `direct limit` |
| `sources/english/components/007_I_1_8_homomorphisms.tex` | 28:16 | 204--205 | `direct limit` |
| `sources/english/components/020_I_3_22_cohomology_groups_of_X.tex` | 22:149 | 215 | `direct limit` |
| `sources/english/components/020_I_3_22_cohomology_groups_of_X.tex` | 29:50 | 215 | `direct limit` |
| `sources/english/components/022_I_3_24_exact_sequence_general_case.tex` | 49:51 | 216--217 | `direct limit` |
| `sources/english/components/022_I_3_24_exact_sequence_general_case.tex` | 51:9 | 216--217 | `direct limit` |
| `sources/english/components/027_I_4_29_applications.tex` | 101:119 | 221--222 | `direct limit` |
| `sources/english/components/059_III_3_61_complexes_Ck_and_C.tex` | 82:32 | 253--254 | `direct limit` |
| `sources/english/components/062_III_3_64_comparison_cohomology_groups.tex` | 29:61 | 257--258 | `direct limit` |
| `sources/english/components/009_I_1_10_tensor_product.tex` | 23:97 | 205--206 | `direct limits` |
| `sources/english/components/059_III_3_61_complexes_Ck_and_C.tex` | 85:32 | 253--254 | `direct limits` |
| `sources/english/components/032_II_1_34_algebraic_variety_structure.tex` | 64:373 | 226--228 | `fiber` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 7:62 | 233 | `fiber` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 8:50 | 233 | `fiber` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 8:135 | 233 | `fiber` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 11:352 | 233 | `fiber` |
| `sources/english/components/048_II_4_50_projective_modules_vector_fiber_spaces.tex` | 9:62 | 242--243 | `fiber` |
| `sources/english/components/048_II_4_50_projective_modules_vector_fiber_spaces.tex` | 55:42 | 242--243 | `fiber` |
| `sources/english/components/048_II_4_50_projective_modules_vector_fiber_spaces.tex` | 60:19 | 242--243 | `fiber` |
| `sources/english/components/048_II_4_50_projective_modules_vector_fiber_spaces.tex` | 69:54 | 242--243 | `fiber` |
| `sources/english/components/064_III_3_66_coherent_sheaves_projective_varieties.tex` | 78:9 | 259--260 | `fiber` |
| `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex` | 8:396 | 233 | `fibers` |

## Reproduction and later application

The paired machine-readable decision and occurrence files are in `run_20261128/terminology/final_02/`. `held_low_decisions.tsv` carries exact source fields and stable input locators; `held_low_searches.tsv` carries every regular expression, including zero-result searches; `held_low_fac_occurrences.tsv` carries exact text positions, matched strings, context, and source hashes. These records support a later separately authorized decision without applying any held choice now.

The accompanying `remaining_standard_candidates.tsv` and `remaining_standard_candidate_files.tsv` are the current lexical/register queries for the main reader's recurrence pass. Context-only matches and the five French respectivement counterparts retain their flags from the earlier inventories; they are not automatically replacement instructions.

The report script writes only this terminology report and a new capture directory. It reads no scans, programme materials, or notes, and edits no edition source or correction ledger.
