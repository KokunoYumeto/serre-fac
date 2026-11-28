"""Apply the root's reviewed note repairs; source trees and old events are read-only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

BASE = Path("FAC_CHECK/run_20261128/notes_support")
CHANGES = []

def repair(file, note, old, new, reason):
    path = BASE / file
    text = path.read_text()
    start = text.index("## " + note + " ")
    end = text.find("\n## ", start + 4)
    if end < 0:
        end = len(text)
    block = text[start:end]
    if new in block:
        return
    assert block.count(old) == 1, (note, old)
    before = hashlib.sha256(text.encode()).hexdigest()
    block = block.replace(old, new)
    text = text[:start] + block + text[end:]
    path.write_text(text)
    CHANGES.append({"file":file,"note_id":note,"reason":reason,
        "old":old,"new":new,"before_sha256":before,
        "after_sha256":hashlib.sha256(text.encode()).hexdigest()})

repair("OMITTED_CHAPTER_I.md", "FAC-NOTE-I-OM11",
    "Thus this chart topology is the quotient topology used by FAC.",
    "Conversely, let W be a subset of the quotient whose inverse image q⁻¹(W) is open. Through each lift of a point of W choose a section chart of F with image contained in q⁻¹(W). Its quotient chart is contained in W. These charts cover W, proving that W is open in the chart topology. The two implications establish the quotient topology used by FAC.",
    "Supply the reverse openness implication, with the section-chart map.")
repair("OMITTED_CHAPTER_I.md", "FAC-NOTE-I-OM22",
    "For F,G⊂H, the addition map",
    "For the coherent subsheaves F,G of the coherent ambient sheaf H in the printed corollary, the addition map",
    "Retain the ambient coherence hypothesis stated at source lines 402–404.")
repair("OMITTED_CHAPTER_I.md", "FAC-NOTE-I-OM47",
    "For a cover (Vᵢ) of Y,",
    "At Y=∅, concentration on Y makes F the zero sheaf; all cochain and cohomology groups are zero, and restriction is the unique isomorphism of zero groups. For nonempty Y and a cover (Vᵢ) of Y,",
    "Handle the empty indexed cover before extending a cover to X.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-41-D",
    "The local map that the displayed duality needs is",
    "For the smooth irreducible projective variety of dimension m in the paragraph and 0≤p≤m, the local map that the displayed duality needs is",
    "Specify the exterior-power index range.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-41-D",
    "The global proof then uses coherent Serre duality",
    "For 0≤q≤m, the global proof then uses coherent Serre duality",
    "Specify the cohomological index range.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-41-D",
    "The fibrewise pairing and this reindexing have been checked here.",
    "For p>m the exterior power is zero, and for q>m the cohomology is zero by no.66. Extend the dimension terms by zero outside 0≤p,q≤m; the same index reversal then accounts for the endpoints and the zero sum at n>2m. The fibrewise pairing and this reindexing have been checked here.",
    "Account for the terms outside the duality rectangle by explicit zero extension.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-36-B",
    "Its editorial treatment remains with root.",
    "Observation O002 records the final disposition: retain the source reading and state the inherited nonempty-open scope and the empty-intersection calculation in the notes.",
    "Close the scope referral by its explicit root observation.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-36-B",
    "the editorial treatment remains with root.",
    "the notes-only disposition is recorded in O002.",
    "Remove an obsolete pending editorial status after root review.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-36-B-SCOPE",
    "**Editorial status:** notes-only referral; no editorial verdict and no source change.",
    "**Editorial status:** reviewed notes-only convention item; the printed reading is retained. Observation O002 gives the root's final scope account.",
    "Close the empty-open referral without changing any source reading.")
repair("OMITTED_CHAPTER_II.md", "FAC-N-II-36-B-SCOPE",
    "root will assess the surrounding nonempty-open construction and the wording.",
    "the surrounding construction explicitly used nonempty opens, and O002 records that scope together with this calculation.",
    "Record the completed assessment.")

receipt = BASE / "ROOT_NOTE_REPAIRS.json"
previous = json.loads(receipt.read_text())["changes"] if receipt.exists() else []
receipt.write_text(json.dumps({"utc":datetime.now(timezone.utc).isoformat(),
    "scope":"Root read all 74 Chapter I and 47 Chapter II mathematical bodies plus the scope item; independent review supplied the first four repairs. No source or historical ledger edited.",
    "changes":previous+CHANGES}, ensure_ascii=False, indent=2)+"\n")
print("note repairs applied",len(CHANGES))
