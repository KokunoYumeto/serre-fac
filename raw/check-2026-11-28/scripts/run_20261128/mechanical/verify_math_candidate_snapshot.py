"""Check candidate fields, edit replay, grouping and independent status receipts."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[3])
    p.add_argument("--snapshot", default="run_20261128/mechanical/mathematical_change_candidates_02")
    args = p.parse_args()
    root = args.root.resolve()
    snapshot = Path(args.snapshot)
    assert not snapshot.is_absolute() and ".." not in snapshot.parts
    out = root/snapshot
    data = json.loads((out/"ALL_ROWS.json").read_text())
    inventory = data["rows"]
    with (root/"CORRECTIONS.tsv").open() as f:
        ledger = list(csv.DictReader(f, delimiter="\t"))
    with (root/"run_20261128/mechanical/math_change_preparation/row_status.tsv").open() as f:
        status = {int(x["row_ordinal"]): x for x in csv.DictReader(f, delimiter="\t")}
    assert len(inventory) == len(ledger) == len(status) == 3047
    assert [x["row"] for x in inventory] == list(range(1, 3048))
    category_counts = {}
    for x, original in zip(inventory, ledger):
        assert all(x[k] == v for k, v in original.items())
        assert x["current_recorded_verdict"] == status[x["row"]]["status_with_accepted_build_fallback"]
        old, new = x["old"], x["new"]
        pieces, cursor = [], 0
        for edit in x["character_edits"]:
            a, b = edit["old_range"]
            c, d = edit["new_range"]
            assert old[a:b] == edit["old"] and new[c:d] == edit["new"]
            pieces += [old[cursor:a], edit["new"]]
            cursor = b
        pieces += [old[cursor:]]
        assert "".join(pieces) == new
        if x["candidate"]:
            continue
        category = x["category"]
        category_counts[category] = category_counts.get(category, 0) + 1
        if category == "excluded_build_parameters":
            assert x["layer"] == "build"
        elif category == "excluded_whitespace_only":
            assert "%" not in old+new
            assert re.sub(r"\s", "", old) == re.sub(r"\s", "", new)
        elif category == "excluded_prose_emphasis_only":
            witness = x["exclusion_witness"]
            strings = []
            for text, name in [(old, "old_removed_wrappers"), (new, "new_removed_wrappers")]:
                for item in witness[name]:
                    content = item["content_exact"]
                    assert not re.search(r"[\\$_^=<>+]|[∈∉⊂⊆⊕⊗→←↔≅≈≤≥]", content)
                    source = item["wrapper"] + "{" + content + "}"
                    assert source in text
                    text = text.replace(source, content, 1)
                strings.append(re.sub(r"\s", "", text))
            assert strings[0] == strings[1]
        elif category == "excluded_prose_diacritic_only":
            def no_marks(text):
                return "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn")
            assert no_marks(old) == no_marks(new)
        elif category == "excluded_prose_case_only":
            assert old.lower() == new.lower()
        else:
            raise AssertionError("unrecognized exclusion")
    with (out/"CANDIDATES.tsv").open() as f:
        candidates = list(csv.DictReader(f, delimiter="\t"))
    assert [int(x["row"]) for x in candidates] == [x["row"] for x in inventory if x["candidate"]]
    groups = json.loads((out/"EXACT_REPAIR_GROUPS.json").read_text())
    seen = []
    for group in groups:
        for n in group["rows"]:
            x = inventory[n-1]
            assert x["exact_repair_group"] == group["group_id"]
            assert (x["printed_page"], x["old"], x["new"]) == (group["printed_page"], group["old"], group["new"])
            seen.append(n)
    assert sorted(seen) == list(range(1, 3048))
    assert all(inventory[n-1]["candidate"] for n in [25, 39, 3019, 3020])
    for item in data["metadata"]["inputs"]:
        assert sha(root/item["file"]) == item["sha256"]
    report = {"utc": datetime.now(timezone.utc).isoformat(), "row_count": 3047, "exact_original_field_checks": 3047, "exact_character_replay_checks": 3047, "effective_verdict_matches_independent_audit": 3047, "candidate_tsv_matches_json": True, "exact_repair_groups_partition_all_rows": True, "exclusion_witness_checks": category_counts, "font_wrapper_pitfalls_rows_25_39_retained": True, "cochain_membership_rows_3019_3020_retained": True, "input_hashes_still_match": True, "semantic_classification": "Pending root review; no mathematical equivalence or correctness inferred.", "reference_status_file": "run_20261128/mechanical/math_change_preparation/row_status.tsv", "reference_status_sha256": sha(root/"run_20261128/mechanical/math_change_preparation/row_status.tsv"), "helper": "scripts/run_20261128/mechanical/verify_math_candidate_snapshot.py", "helper_sha256": sha(Path(__file__))}
    target = out/"INDEPENDENT_VALIDATION.json"
    assert not target.exists()
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
