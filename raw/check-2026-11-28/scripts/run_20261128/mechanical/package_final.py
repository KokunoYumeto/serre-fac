"""Create the final immutable archive after the reader and integrity closeouts."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, importlib.util, json, csv, io

def module_at(name,path):
 spec=importlib.util.spec_from_file_location(name,path)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("--root",type=Path,default=Path("FAC_CHECK"))
 parser.add_argument("--inputs",type=Path,default=Path("input"))
 parser.add_argument("--output-dir",type=Path,default=Path("export"))
 args=parser.parse_args();root=args.root
 helper=module_at("fac_final_capture",Path(__file__).with_name("package_checkpoint.py"))
 packager=helper.load_preserved_packager(root)
 decisions=json.loads((root/"run_20261128/REPORT_DECISIONS.json").read_text())
 assert decisions["completion_status"]=="complete"
 assert all(decisions[k]["status"]=="complete" for k in ("notes","pdf_review","recurrence"))
 integrity=json.loads((root/"run_20261128/mechanical/FINAL_INTEGRITY_RESULT.json").read_text())
 assert integrity["mode"]=="final" and integrity["errors"]==0 and integrity["warnings"]==0
 assert integrity["completed_pages"]==82 and integrity["corrections"]==3047
 capture_rel="run_20261128/mechanical/FINAL_ARCHIVE_CAPTURE.json"
 assert not (root/capture_rel).exists(),"Final capture already exists; no overwrite."
 assert not (args.output_dir/"FAC_CHECK.zip").exists(),"Final archive already exists; no overwrite."
 before=helper.selected_state(root,packager,capture_rel)
 files,excluded=packager.snapshot(root,capture_rel)
 after=helper.selected_state(root,packager,capture_rel)
 assert before==after and set(before)==set(files),"Files changed during capture."
 omissions=helper.verify_omissions(files,args.inputs)
 for row in omissions:files.pop(row["target_path"])
 source_names={"sources/"+p.relative_to(args.inputs/"FAC_sources").as_posix()
               for p in (args.inputs/"FAC_sources").rglob("*") if p.is_file()}
 assert source_names.issubset(files),"Complete source-tree member missing."
 original_hashes=helper.raw_input_hashes(args.inputs)
 for name,raw in files.items():
  assert name in source_names or helper.digest(raw) not in original_hashes,("Unplanned supplied copy",name)
  assert not name.endswith(".pdf") or name in helper.ALLOWED_PDFS,("Unexpected PDF",name)
  assert not name.endswith(".zip"),("Nested ZIP",name)
 privacy=[];packager.privacy_scan(files,lambda level,message:privacy.append((level,message)))
 assert not privacy,privacy
 note_record=json.loads(files["run_20261128/notes_support/NOTES_COMPLETE.json"])
 event_rows=list(csv.DictReader(io.StringIO(files["CHECK_EVENTS.tsv"].decode()),delimiter="\t"))
 capture={"utc":datetime.now(timezone.utc).isoformat(),"status":"complete",
  "printed_pages":82,"correction_rows":3047,"check_event_rows":len(event_rows),"notes":note_record["notes_count"],
  "source_files":len(source_names),"historical_input_omissions":len(omissions),
  "reconstruction_manifest":helper.MANIFEST_REL,"privacy_findings":0,
  "scope":"Complete current edition sources, all audit records, notes, programs, evidence and three final PDFs. Supplied input copies, external papers and runtime packages are excluded.",
  "integrity_result":integrity,"file_count_before_capture":len(files)}
 raw=(json.dumps(capture,ensure_ascii=False,indent=2)+"\n").encode()
 files[capture_rel]=raw
 packager.file_list=helper.make_file_list(omissions)
 archives=packager.package(files,excluded,args.output_dir/"FAC_CHECK.zip")
 inventory=helper.verify_archives(archives,args.output_dir,files,omissions)
 (root/capture_rel).write_bytes(raw)
 receipt={"archives":archives,"included_files":len(files),"historical_input_omissions":len(omissions),
  "crc_and_all_member_hashes_verified":True,"capture_utc":capture["utc"]}
 (args.output_dir/"FAC_CHECK_archive_receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
 (args.output_dir/"FAC_CHECK_FILE_LIST.tsv").write_bytes(inventory)
 print(json.dumps(receipt))
 return 0

if __name__=="__main__":raise SystemExit(main())
