# Build environment record

The installed pdfTeX binary reported TeX Live 2025/dev/Debian; the LaTeX kernel reports 2024-11-01 patch level 2. Poppler was available. The initial runtime lacked a usable filename index, generated pdfLaTeX format, language configuration and font map. The first compiler attempt stopped before reading the edition with the message "I can't find the format file pdflatex.fmt". The French language definition, French hyphenation files and ulem package were also absent.

The repair was confined to a private TeX tree. The edition source files were not modified. `scripts/tex_runtime.py` provides the private search paths; `scripts/bootstrap_tex.py` verifies the package blobs, writes a language configuration, combines the installed Computer Modern/AMS/RSFS font maps, and generates the pdfLaTeX and Metafont formats. English and French hyphenation were loaded into the pdfLaTeX format. The EC text fonts use the installed metrics and Metafont sources.

The runtime filesystem ran out of available blocks during setup. Disposable build copies and the private TeX tree were moved to temporary storage. No unrelated files were removed. The final reports contain relative edition filenames and sanitized machine paths.

## Added package files

| File | Source repository | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `french.ldf` | [deepin-community/texlive-lang](https://github.com/deepin-community/texlive-lang) | `61bb613bc0984b27bbed32b5e9e9f7b730b44fde` | `c0fd226b64cd5ffa3693e1b91f3f6488ae6cadb3fcaed3f1257425a33ada4c22` |
| `ulem.sty` | [Nat-Sci/NWU-dissertation-template](https://github.com/Nat-Sci/NWU-dissertation-template) | `85ebb066425cb90eede853d0e6c9a3ce9bbd831b` | `c97c15736b46cf13071c52070c07aa933fc8253748422d0df56e97286b563685` |
| `hyph-fr.tex` | [hyphenation/tex-hyphen](https://github.com/hyphenation/tex-hyphen) | `9d078263f41c1d3e535415aba025292c07095271` | `526cad6fe8f52fcd3caa3fcaf667cb1740cfc14bca198680e00dc343a84594de` |
| `loadhyph-fr.tex` | [hyphenation/tex-hyphen](https://github.com/hyphenation/tex-hyphen) | `5d61abb733e370a69ddbbd6f2ffa756a506348f3` | `42a59379a68359fb243cfc428bbc4347b1fb9832f82b9a29a62f79927ac2f95e` |
| `conv-utf8-ec.tex` | [hyphenation/tex-hyphen](https://github.com/hyphenation/tex-hyphen) | `379ef09f1e8cc9b928ad372c69eed1122eef60cf` | `30ca4dc24a6fd70ce2d64ff6ce021be6fd39825b2abf60c66ee5ad520005bed6` |

The French package identifies itself as version 3.6c, dated 2024-07-25. The ulem package identifies itself as 2019/11/18. Original third-party notices are preserved in the private dependency files; those dependencies are not part of the FAC source trees. The bootstrap script pins the downloaded bytes by blob hash.

## Reproduction

A complete TeX Live installation requires no private repair. Run `scripts/build_layers.py` with `--sources sources`, a disposable `--work` directory, `--records build_records/final`, and `--pdf-dir pdf`. The script compiles every layer three times in an isolated copy. On the incomplete session runtime, supply `--texmf` pointing to the private repaired tree.

To recreate that tree in another incomplete installation, run `scripts/bootstrap_tex.py --texmf <private-tree>`; normal GitHub access is required for its pinned dependency downloads. In this session, package retrieval used the available GitHub connector because direct CTAN transfer failed, then the script ran with `--offline` to verify and use the retrieved files.

## Baseline result

All nine compiler invocations returned zero. The original French trees each produced 63 PDF pages; the English tree produced 78. The final-pass logs contain no overfull boxes. Each French layer has three underfull-box warnings. The English layer has three underfull-box warnings and five hyperref warnings about tokens removed from a PDF bookmark in component 066, input line 11. Full sanitized logs, warnings, return codes, PDF page counts and an empty overfull table are retained in `build_records/baseline/`.

No page-image reading or visual PDF review was performed by the build-support worker. Those checks remain with the main reader.
