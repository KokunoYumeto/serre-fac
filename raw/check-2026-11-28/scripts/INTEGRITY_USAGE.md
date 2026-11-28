# Integrity and packaging helper

Run commands from the deliverable root. Supply the original `FAC_sources.zip`
as `--source-archive`; it remains outside every output archive.

## Validation only

```sh
python scripts/integrity_package.py --source-archive FAC_sources.zip --mode checkpoint
```

Without `--output`, the helper writes `INTEGRITY_CHECK.md` and creates no archive.
The concise console result gives the error and warning counts. Source files,
correction decisions and check events are read without modification.

## Hourly checkpoint

```sh
python scripts/integrity_package.py --source-archive FAC_sources.zip --mode checkpoint --output FAC_CHECK_checkpoint_NN.zip
```

Choose the next unused checkpoint number at the scheduled hour. The helper
performs no scheduling or upload. Checkpoint mode accepts a completed page
prefix. `--skip-coverage`, `--skip-replay`, and `--allow-replay-discrepancies`
are available only in checkpoint mode; each relaxation remains visible in the
report. The last option retains replay diagnostics as warnings.

## Final archive

```sh
python scripts/integrity_package.py --source-archive FAC_sources.zip --mode final --output FAC_CHECK.zip
```

Final mode requires complete ordered coverage for printed pages 197-278,
the page-record fields for all three layers, the required documents and PDFs,
valid TSV schemas, no pending second readings, and exact sequential replay
of the correction ledger against the original source bytes. Protected README
files, provenance comments, credit/rights lines, author metadata, identifier
multisets and scan/page-marker sequences are also compared with the originals.

Replay uses unique occurrences first, then the recorded printed page to infer
a scope for repeated text, then all file occurrences. The reconstructed result
must match the current file exactly. The report identifies any unresolved row
or differing line span without changing it. Withdrawn rows are handled by
checking both complete-history and active-ledger replay against the current
bytes. A reported exact match establishes a file/ledger relationship; scan
readings and proof-check classifications remain documented by the reader.

## Archive contents and limits

All current deliverables are included each time, including complete source
trees, reports, scripts, build records and evidence crops. No unchanged current
deliverable is omitted. Inputs, scans, rendered images outside `evidence/`,
earlier archives, bytecode and disposable build products are excluded.

`FILE_LIST.tsv` records each member's size, SHA-256 and containing archive.
It also identifies excluded working material. Its own hash is omitted to avoid
self-reference. ZIP CRC checks run before an archive is committed. Every ZIP
is smaller than 499,000,000 bytes; larger collections are split into numbered
parts with the complete file list in the first part. Existing archive names
are never overwritten. Privacy diagnostics identify a relative filename,
line, category and hash of the candidate, without reproducing private text.
System installation paths are classified separately as warnings; local
absolute paths and literal e-mail addresses are errors.
