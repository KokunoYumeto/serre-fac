"""Private TeX environment used only to repair this session's incomplete runtime."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path


def private_tex_environment(private: Path | None = None) -> dict[str, str]:
    env = dict(os.environ, max_print_line="1000")
    if private is None:
        return env
    private = private.resolve()
    dist = Path(subprocess.check_output(["kpsewhich", "-var-value=TEXMFDIST"], text=True).strip())
    env.update({
        "TEXMF": "{" + str(private) + "," + str(dist) + "}",
        "TEXMFVAR": str(private / "var"),
        "TEXMFCONFIG": str(private / "config"),
        "TEXFORMATS": str(private / "web2c") + "//:",
        "MFBASES": str(private / "web2c") + "//:",
        "VARTEXFONTS": str(private / "fonts"),
    })
    return env
