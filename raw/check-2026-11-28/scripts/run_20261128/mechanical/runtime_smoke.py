"""Compile a generic one-page dependency check without opening edition bodies.

Run from the workspace with --texmf pointing to the private tree, --work to
a disposable directory and --report to an output directory for sanitized
records. This validates the compiler environment; FAC build results are
recorded separately after editorial review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


DOCUMENT = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[english,french]{babel}
\usepackage{amsmath,amssymb,amsfonts,mathrsfs,mathtools}
\usepackage{tikz,tikz-cd,geometry,enumitem,etoolbox,adjustbox}
\usepackage[normalem]{ulem}
\usepackage[colorlinks=true]{hyperref}
\usetikzlibrary{arrows.meta,positioning}
\begin{document}
\section*{Vérification de l'environnement}
Éléments, français, coïncidence et polynômes. \uline{Texte souligné.}
\[\mathscr{F}_{x}\otimes\mathcal{O}_{x}\longrightarrow
\mathfrak{m}_{x},\qquad \mathbb{Z}\hookrightarrow\mathbb{Q}.\]
\begin{tikzcd} A\arrow[r,"f"]\arrow[d,"g"'] & B\arrow[d,"h"]\\
C\arrow[r,"k"'] & D\end{tikzcd}
\begin{enumerate}[label=\alph*)]\item Première ligne.\item Deuxième ligne.\end{enumerate}
\selectlanguage{english}English paragraph with a \href{https://www.latex-project.org/}{link}.
\begin{adjustbox}{max width=\linewidth}\(x_1+\cdots+x_n\)\end{adjustbox}
\end{document}
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--texmf", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from tex_runtime import private_tex_environment
    from build_layers import sanitize, warning_messages

    args.work.mkdir(parents=True, exist_ok=True)
    args.report.mkdir(parents=True, exist_ok=True)
    source = args.work / "runtime-smoke.tex"
    source.write_text(DOCUMENT, encoding="utf-8")
    env = private_tex_environment(args.texmf)
    runs = []
    for index in range(1, 4):
        proc = subprocess.run([
            "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
            "-file-line-error", source.name,
        ], cwd=args.work, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        clean = sanitize(proc.stdout, [Path.cwd(), args.work, args.texmf])
        (args.report / f"runtime-smoke.pass{index}.console.txt").write_text(clean)
        log_file = args.work / "runtime-smoke.log"
        log = sanitize(log_file.read_text(errors="replace"), [Path.cwd(), args.work, args.texmf])
        (args.report / f"runtime-smoke.pass{index}.log").write_text(log)
        runs.append({"pass": index, "returncode": proc.returncode, "warnings": warning_messages(log)})
        if proc.returncode:
            break
    pdf = args.work / "runtime-smoke.pdf"
    page_count = None
    if pdf.exists():
        info = subprocess.run(["pdfinfo", str(pdf)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        match = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
        page_count = int(match[1]) if match else None
    report = {
        "utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "compiler": subprocess.check_output(["pdflatex", "--version"], text=True).splitlines()[0],
        "generic_document_sha256": hashlib.sha256(DOCUMENT.encode()).hexdigest(),
        "edition_bodies_opened": False,
        "passes": runs,
        "pdf_pages": page_count,
        "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest() if pdf.exists() else None,
    }
    (args.report / "runtime-smoke.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))
    return int(any(run["returncode"] for run in runs) or page_count != 1)


if __name__ == "__main__":
    raise SystemExit(main())
