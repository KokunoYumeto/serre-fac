# Jean-Pierre Serre, *Faisceaux algébriques cohérents* (FAC, 1955)

[English](README.md)

**À lire en ligne :** FAC ([français](https://kokunoyumeto.github.io/ega-fga-sga/fr/fac/), [anglais](https://kokunoyumeto.github.io/ega-fga-sga/en/fac/)). Sur le site, chaque énoncé et chaque paragraphe numéroté a sa propre adresse, les renvois sont des liens et le texte se cherche ; le site est construit à partir de ce dépôt.


« FAC » de Serre, *Annals of Mathematics* (2) 61 (1955), p. 197–278 : les faisceaux cohérents sur les variétés
algébriques et leur cohomologie. Cette édition donne l'article en LaTeX : le français tel qu'imprimé, le français
corrigé et une traduction anglaise.

| | |
|---|---|
| [Français tel qu'imprimé (PDF, 63 pages)][dip] | le texte tel qu'imprimé, coquilles comprises |
| [Français corrigé (PDF, 63 pages)][cor] | coquilles et lapsus de l'imprimé corrigés, chacun avec sa raison |
| [Traduction anglaise (PDF, 63 pages)][en] | l'anglais, traduit du français corrigé |
| [Sources LaTeX (ZIP)][zip] | les trois couches ci-dessous, aussi consultables dans ce dépôt |

- `french-diplomatic/` : le français tel qu'imprimé, coquilles comprises ;
- `french-corrected/` : le français dont les coquilles et lapsus de l'imprimé sont corrigés ;
- `english/` : la traduction anglaise.

Compiler chaque version avec pdfLaTeX, en trois passes : `fac.tex` dans `french-diplomatic/` ou `french-corrected/`, et
`english/Serre_FAC_English_complete_reference_v2.tex`.

## Comment elle a été faite

Transcription et traduction produites par IA, juillet–août 2026, à partir de la numérisation de l'article des
*Annals* ([10.2307/1969915](https://doi.org/10.2307/1969915)). Une première transcription française (Claude Opus 5,
effort max, le réglage par défaut de l'utilisateur à l'époque, d'après les registres du projet) a été vérifiée sur la
numérisation et corrigée par OpenAI Codex (GPT-5.6, effort Ultra), qui a aussi fait la traduction anglaise.

Une traduction anglaise de Piotr Achinger et Łukasz Krupa existait déjà (2010,
[achinger.impan.pl/fac](https://achinger.impan.pl/fac/fac.pdf)). Les numéros 1–79 de cet anglais ont été traduits
avant qu'on la connaisse ; les numéros 80–81 ont été achevés en l'ayant sous la main pour comparaison, toujours en
traduisant le français de Serre.

En novembre 2026, GPT-6 Astra (mode Pro de ChatGPT) a contrôlé toute l'édition sur la numérisation, en deux passes :
le premier contrôle, le 18 novembre, a lu chaque page dans les trois couches ; sa suite, le 28 novembre, a relu les 82
pages imprimées dans l'ordre de l'imprimé sur de nouveaux rendus à 400 dpi, soumis chaque modification relevée à une
seconde lecture sur la numérisation, recherché dans tout l'article chaque type d'erreur trouvé, recompilé les trois
livres, regardé leurs pages et écrit des notes sur les mathématiques. Les relevés du contrôle sont dans
[raw/check-2026-11-28](raw/check-2026-11-28/README.md), avec les deux prompts tels qu'envoyés ; le relevé complet, avec
ses extraits de la numérisation, est joint à la publication (release).

## Qualité

Le contrôle a relevé **3 047 modifications** : 2 985 confirmées à la seconde lecture, 58 amendées à cette occasion, 4
retirées.

| Couche | Lecture de l'imprimé | Coquille de l'original | Traduction | Terminologie | Typographie | Structure | Modifications |
|---|---:|---:|---:|---:|---:|---:|---:|
| Français tel qu'imprimé | 356 | 0 | 0 | 0 | 56 | 135 | 547 |
| Français corrigé | 353 | 19 | 0 | 0 | 57 | 135 | 564 |
| Anglais | 1 394 | 0 | 154 | 49 | 1 | 336 | 1 934 |
| Compilation | 0 | 0 | 0 | 0 | 2 | 0 | 2 |

Le français corrigé diffère maintenant de l'imprimé en 19 endroits sur 16 pages, chacun avec sa raison dans
[CORRECTIONS.tsv](raw/check-2026-11-28/CORRECTIONS.tsv) et une note. Entre autres : p. 276, la décomposition primaire
« la plus courte possible » est celle où aucun des M^α ne *contient* l'intersection des autres (l'imprimé porte « n'est
contenu dans », ce qui ne rend pas la décomposition irredondante) ; p. 255–258, les énoncés sur H^r de S(n) et de O(n)
reçoivent la restriction r ≥ 1 dont ils ont besoin (pour r = 0 le groupe supérieur est H^0 et la formule est fausse) ;
p. 263, le dual est Hom_K(M, K), là où l'imprimé porte Hom_S ; p. 274, l'énoncé (a) reçoit p ≥ 1. La couche « tel
qu'imprimé » garde l'imprimé à chacun de ces endroits.

Les notes ([NOTES.md](raw/check-2026-11-28/NOTES.md), 301 entrées) donnent les lapsus de l'original avec les énoncés
corrigés, les étapes dont l'article laisse la preuve au lecteur avec leurs vérifications, des résultats ultérieurs avec
des références précises et les liens avec nos autres travaux ; [CHECK_EVENTS.tsv](raw/check-2026-11-28/CHECK_EVENTS.tsv)
consigne 526 événements de vérification, chacun avec ce qui a réellement été fait. Les trois livres compilent sans
erreur et sans ligne ni formule qui déborde dans la marge.

Avant cette publication, Claude (Claude Opus 5.5, effort max) a recompilé les trois livres avec pdfLaTeX (aucune
erreur, aucune boîte trop pleine, aucun caractère manquant, 63 pages chacun), regardé des pages de chacun et comparé la
décision de la p. 276 à la numérisation et aux mathématiques : l'imprimé porte « n'est contenu dans », que la couche
« tel qu'imprimé » conserve, et l'irredondance exige le « ne contient » du français corrigé.

Des erreurs peuvent subsister. Merci de les signaler par une issue GitHub.

## Droits

Les droits sur l'œuvre originale appartiennent à son auteur ou à ses représentants ou ayants droit. Notre transcription, notre traduction, nos corrections et notre composition ont été produites par IA. Elles n'ont pas d'auteur humain et, selon notre compréhension, ne sont pas protégées par le droit d'auteur ; là où un droit nous appartiendrait malgré tout, il est versé au domaine public sous CC0 1.0. Tout ce travail reproduit ou traduit l'œuvre originale : rien ici n'accorde de licence ni n'autorise une reproduction, une traduction ou un autre usage de cette œuvre. Cette édition est publiée à des fins éducatives et non lucratives, et nous ne revendiquons aucun droit que nous ne détenons pas. Si vous détenez des droits sur cette œuvre et vous opposez à sa publication ici, veuillez ouvrir une issue GitHub et nous la retirerons.

[dip]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-fr-diplomatic.pdf
[cor]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-fr-corrected.pdf
[en]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-en.pdf
[zip]: https://github.com/KokunoYumeto/serre-fac/releases/download/edition-2026-11-28/fac-sources.zip
