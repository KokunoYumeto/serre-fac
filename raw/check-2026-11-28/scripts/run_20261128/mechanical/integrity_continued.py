"""Run the preserved FAC integrity gates against unpacked supplied sources.

This additive entrypoint accepts --source-dir in place of --source-archive.
It retains the original inventory, exact replay, preservation, privacy and
packaging checks. The user's continuation adds terminology as a correction
kind; no existing kind or validation gate is removed. Source and audit data
remain read-only, except for the requested report and optional new archive.
"""
from __future__ import annotations

import csv
import importlib.util
import io
import sys
from pathlib import Path


def main() -> int:
    historical = Path(__file__).resolve().parents[2] / "integrity_package.py"
    spec = importlib.util.spec_from_file_location("fac_integrity_preserved", historical)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.KINDS.add("terminology")
    old_loader = module.original_sources

    def load_sources(source: Path, issue):
        if not source.is_dir():
            return old_loader(source, issue)
        original = {}
        for path in sorted(source.rglob("*")):
            if not path.is_file():
                continue
            if path.is_symlink():
                raise ValueError("supplied source directory contains a symlink")
            relative = path.relative_to(source).as_posix()
            original["sources/" + relative] = path.read_bytes()
        manifest = original.get("sources/MANIFEST.tsv", b"").decode("utf-8")
        reader = csv.DictReader(io.StringIO("\n".join(
            line for line in manifest.splitlines() if not line.startswith("#")
        )), delimiter="\t")
        for row in reader:
            relative = "sources/" + row["path_in_zip"]
            data = original.get(relative)
            if (data is None or len(data) != int(row["bytes"])
                    or module.digest(data) != row["sha256"].lower()):
                issue("error", "Source-directory manifest validation failed for " + relative + ".")
        return original

    module.original_sources = load_sources
    sys.argv = ["--source-archive" if value == "--source-dir" else value for value in sys.argv]
    return module.main()


if __name__ == "__main__":
    raise SystemExit(main())
