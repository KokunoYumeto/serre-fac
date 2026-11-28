"""Repair an incomplete TeX runtime in a private tree, without editing FAC.

Standard complete TeX Live installations do not need this helper.
Run with --texmf DIRECTORY.  --offline reuses the previously obtained packages.
Package files retain their original notices.  The private tree is an environment
dependency, not part of the edition.  Hashes below are Git blob hashes.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import subprocess
import urllib.request
from pathlib import Path
from tex_runtime import private_tex_environment

PACKAGES = {
    "french.ldf": ("deepin-community/texlive-lang", "61bb613bc0984b27bbed32b5e9e9f7b730b44fde"),
    "ulem.sty": ("Nat-Sci/NWU-dissertation-template", "85ebb066425cb90eede853d0e6c9a3ce9bbd831b"),
    "hyph-fr.tex": ("hyphenation/tex-hyphen", "9d078263f41c1d3e535415aba025292c07095271"),
    "loadhyph-fr.tex": ("hyphenation/tex-hyphen", "5d61abb733e370a69ddbbd6f2ffa756a506348f3"),
    "conv-utf8-ec.tex": ("hyphenation/tex-hyphen", "379ef09f1e8cc9b928ad372c69eed1122eef60cf"),
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--texmf", type=Path, required=True)
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    private = args.texmf.resolve()
    deps = private / "tex/generic/fac-deps"
    deps.mkdir(parents=True, exist_ok=True)
    for filename, (repo, sha) in PACKAGES.items():
        destination = deps / filename
        if not args.offline:
            url = f"https://api.github.com/repos/{repo}/git/blobs/{sha}"
            with urllib.request.urlopen(url) as response:
                payload = json.load(response)
            destination.write_bytes(base64.b64decode(payload["content"]))
        data = destination.read_bytes()
        got = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if got != sha:
            raise ValueError(f"package blob hash mismatch: {filename}: {got}")
    config = private / "tex/generic/config"
    config.mkdir(parents=True, exist_ok=True)
    (config / "language.dat").write_text("english hyphen.tex\n=usenglish\n=american\nfrench loadhyph-fr.tex\n=francais\n=patois\nnohyphenation zerohyph.tex\n")
    formats = private / "web2c"
    formats.mkdir(parents=True, exist_ok=True)
    env = private_tex_environment(private)
    dist = Path(subprocess.check_output(["kpsewhich", "-var-value=TEXMFDIST"], text=True).strip())
    maps = []
    for filename in ("cm.map", "cmextra.map", "latxfont.map", "symbols.map", "euler.map", "rsfs.map"):
        matches = list((dist / "fonts/map").rglob(filename))
        if len(matches) != 1:
            raise ValueError(f"expected one font map: {filename}")
        maps.append(matches[0].read_text())
    pdfmap = private / "fonts/map/pdftex/fac-runtime/pdftex.map"
    pdfmap.parent.mkdir(parents=True, exist_ok=True)
    pdfmap.write_text("\n".join(maps))
    command = ["pdftex", "-ini", "-etex", "-interaction=nonstopmode", "-halt-on-error", "-jobname=pdflatex", "-progname=pdflatex", "pdflatex.ini"]
    run = subprocess.run(command, cwd=formats, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (formats / "bootstrap-console.txt").write_text(run.stdout)
    print(run.stdout[-6000:])
    if run.returncode:
        return run.returncode
    command = ["mf-nowin", "-ini", "-interaction=nonstopmode", "-halt-on-error", "-jobname=mf", "-progname=mf", "mf.ini"]
    run = subprocess.run(command, cwd=formats, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (formats / "bootstrap-mf-console.txt").write_text(run.stdout)
    print(run.stdout[-3000:])
    return run.returncode


if __name__ == "__main__":
    raise SystemExit(main())
