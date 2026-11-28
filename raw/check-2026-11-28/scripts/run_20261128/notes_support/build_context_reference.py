"""Extract exact catalogue and research-run fields for the FAC context map."""
from __future__ import annotations
import importlib.util
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("fac_context_search", Path(__file__).with_name("context_search.py"))
context = importlib.util.module_from_spec(spec)
spec.loader.exec_module(context)
corpus, data, data_line = context.records()
out = context.OUTPUT
out.mkdir(parents=True, exist_ok=True)
selected = {
    "2": "H", "10": "C", "16": "P,H", "19": "T", "21": "A,C",
    "23": "A,C", "24": "P,H", "25": "P,H", "26": "A,P",
    "31": "D", "37": "A,P", "40": "V", "46": "V", "47": "E",
    "54": "E", "59": "V", "90": "H", "91": "C", "94": "A,C,E",
    "97": "H", "98": "P,H", "101": "L", "102": "C", "115": "D,E",
    "118": "D", "125": "P,H", "126": "D", "127": "D", "128": "D",
    "134-6": "D", "155": "C", "157-1": "F", "157-2": "F",
    "157-3": "F", "157-4": "F", "157-5": "F", "158": "F",
    "161-1": "T", "161-2": "T",
}
items = []
for index, row in enumerate(data["rows"]):
    if row["cote"] in selected:
        items.append(dict(file="input/FAC_context/programme/montpellier_manuscripts.html",
                          line=data_line, json_path=f"DATA.rows[{index}]",
                          map_ids=selected[row["cote"]],
                          claim_status="catalogue/programme lead; manuscript body not supplied or inspected",
                          **{key: row[key] for key in ("cote", "title", "date", "book", "chapter", "pages", "edition", "first", "second", "reader", "reader_wait", "notes", "cited")}))
context.write_tsv(out / "archive_lead_items.tsv", items,
                  ["file", "line", "json_path", "cote", "title", "date", "book", "chapter", "map_ids", "claim_status", "pages", "edition", "first", "second", "reader", "reader_wait", "notes", "cited"])
runs = []
for index, row in enumerate(data["runs"]):
    if row["run"] in ("STRATA", "TOTEX", "TOTEX2"):
        runs.append(dict(file="input/FAC_context/programme/montpellier_manuscripts.html",
                         line=data_line, json_path=f"DATA.runs[{index}]",
                         map_ids="T" if row["run"] == "STRATA" else "F",
                         claim_status="historical run metadata only; no returned proof read",
                         **{key: row[key] for key in ("run", "prog", "title", "ret", "date", "state", "n", "proved", "refuted", "known", "open", "other", "nopen")},
                         supplied_opens_json=json.dumps(row["opens"], ensure_ascii=False)))
context.write_tsv(out / "research_run_leads.tsv", runs,
                  ["file", "line", "json_path", "run", "prog", "title", "ret", "date", "state", "map_ids", "claim_status", "n", "proved", "refuted", "known", "open", "other", "nopen", "supplied_opens_json"])
table = ["# Exact selected catalogue entries", "",
         "All paths resolve in input/FAC_context/programme/montpellier_manuscripts.html:494; zero-based JSON indices. Exact historical status fields remain in archive_lead_items.tsv.", "",
         "| Cote | Exact title | JSON path | FAC map IDs |",
         "|---|---|---|---|"]
for row in items:
    title = row["title"].replace("|", r"\|").replace("\n", " ")
    table.append(f"| {row['cote']} | {title} | {row['json_path']} | {row['map_ids']} |")
(out / "CATALOGUE_LOCATORS.md").write_text("\n".join(table) + "\n")
print(json.dumps({"archive_items": len(items), "run_items": len(runs)}, ensure_ascii=False))
