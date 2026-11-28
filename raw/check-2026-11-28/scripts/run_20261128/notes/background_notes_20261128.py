"""Record the named Chapter III inputs without assigning unperformed proof checks."""
from note_support_20261128 import *

ITEMS = [
("D001","250–251","58","Hilbert's zero theorem in the vanishing-sheaf argument",
 "The annihilator ideal of a homogeneous generator has no projective zero. FAC uses Hilbert's zero theorem to put powers of every coordinate in that ideal. The subsequent finite exponent argument in P3-016 takes the maximum over finitely many generators. The imported result must identify the radical with the ideal of the affine zero set over the algebraically closed field. This note records that input; the finite-power consequence and the localization maps are the checks made in P3-016.",
 "FAC no.58, source line 1951; compare its explicit use in no.43, line 1405.",
 ["Hilbert","annulateur","projective"]),
("D002","256, 261, 275","63, 68, 80","Finite graded free resolutions",
 "FAC uses a finite graded free resolution of a finite S-module, with S=K[t₀,…,tᵣ], of length at most r+1. The proof input is Hilbert's syzygy theorem in this graded setting, including homogeneous differentials. P3-025 uses the bounded length for induction, P3-034 uses the resolution to compute Ext, and P3-064 uses its alternating Euler sum. The maps checked in those notes preserve each homogeneous degree. The existence and length theorem remain carried background here.",
 "FAC no.63, line 2206; no.68, line 2406; no.80, line 3192. FAC cites [6], Chapter VIII, Theorem 6.5.",
 ["syzygies","gradué","Hilbert"]),
("D003","265–267","72","The uniqueness of the derived-functor comparison",
 "The constructed E-functors in FAC no.72 have connecting morphisms, E⁰ identified with Hom, and positive-degree effacement on the free modules used there. P3-041 checks the kernel/cokernel connecting construction and P3-042 checks its identification with the displayed Ext maps. The imported characterization must turn these compatible data into the natural comparison with the derived functors and prove its uniqueness. This universal characterization is used at its cited location; no independent proof of the whole Cartan–Eilenberg characterization is claimed.",
 "FAC no.72, lines 2620 and 2671–2683; its references are [6], Chapter III, §5 and Lemma 3.3.",
 ["Ext","foncteurs","dualité"]),
("D004","269, 273","74, 77","Regular local rings and the local resolution bound",
 "The local ring of the ambient projective space at a K-point is the localization of a polynomial ring in r affine coordinates at its point ideal. The required homological input bounds the projective dimension of a finite module by r. P3-046 applies that bound to the finite resolution and the local Ext criterion, retaining all endpoint ranges. P3-058 also uses that a regular local ring is a domain when showing that the irreducible components of a smooth variety cannot meet. These two regular-local-ring facts are named inputs; their general proofs were not reproduced.",
 "FAC no.74, line 2837, citing [6], Chapter VIII, Theorem 6.2′; no.77 begins at source line 2958; its smooth corollary is at lines 3041–3043.",
 ["régulier","dimension","syzygies"]),
("D005","269–270","75","Equations at a simple point",
 "At a simple point of the p-dimensional subvariety in projective r-space, FAC takes r−p generators of its local ideal. The needed geometric theorem identifies that number of local equations with the smooth codimension. The quotient map is εₓ:Oₓ→Oₓ,V and the equations generate ker εₓ. P3-049 checks the resulting Koszul resolution and its length after these generators and their regularity are supplied. The theorem furnishing the generators remains the background citation identified by FAC.",
 "FAC no.75, line 2864, citing [18], Theorem 1.",
 ["singularités","intersection complète","équations"]),
("D006","269–270, 273–274","75, 78","The regular-sequence input to the two Koszul calculations",
 "The local Cohen–Macaulay theorem in no.75 and the homogeneous Macaulay theorem in no.78 supply the successive non-zero-divisor property of the chosen equations and the stated pure dimension. The actual test is injectivity of multiplication by the next equation on the quotient by its predecessors. P3-048 and P3-059 check the boundary signs, the evaluation maps into Hom, and the top quotient. The exactness imported from regularity is identified separately from those sign and quotient computations. The full Cohen–Macaulay and Macaulay proofs remain background.",
 "FAC no.75, line 2864, citing [13], p.53, Proposition 2; no.78, lines 3045, 3056, 3062, citing [9], no.17, [6], Chapter VIII, Proposition 4.3, and [11].",
 ["Macaulay","Koszul","intersection complète"]),
("D007","270–271, 277","76, 81","Nakayama's lemma in the two nonvanishing arguments",
 "For the finite local module in the stated applications, multiplication by an element of the maximal ideal cannot be surjective on a nonzero module. Equivalently, the quotient by that multiple is nonzero. In P3-050 this applies to a finite nonzero top Ext module; in P3-066 it identifies the support of the hyperplane quotient at a point of the hyperplane. The maps are the indicated multiplication endomorphisms and their quotient maps. The finiteness, locality, maximal-ideal membership and nonzero-module scope are explicitly retained; Nakayama's lemma itself is carried background.",
 "FAC no.76, line 2929; no.81, line 3285; both cite [6], Chapter VIII, Proposition 5.1′.",
 ["Nakayama","support","Ext"]),
("D008","271","76","Associated primes in the normal local-domain argument",
 "FAC's normal-variety argument chooses a nonzero element f and then an element g outside the associated primes of the principal quotient. The required normal-domain input identifies the relevant associated primes of a principal ideal with the height-one primes in this setting; the finite-prime avoidance step then supplies g in the maximal ideal. Multiplication by f, followed by multiplication by g on the quotient, gives the two injective maps used in P3-051. That note checks the two quotient-dimension steps and states the commutative-algebra input; it does not independently prove the complete normal-domain associated-prime theorem.",
 "FAC no.76, source lines 2931–2949; the principal-ideal associated-prime assertion is at line 2943 and cites [12], p.136, or [9], no.37. The subsequent remark at line 2953 points to Gröbner, Moderne Algebraische Geometrie, 152.6 and 153.1. These are FAC references; their external texts were not retrieved.",
 ["normal","primaire","dimension"]),
("D009","271","76","The irregular cone example",
 "The final example needs a projective normal variety with the stipulated irregularity, its homogeneous cone and vertex local ring, and a comparison carrying the nonzero cohomology class to the local homological obstruction. P3-037 gives the explicit punctured-cone Čech comparison, while P3-052 identifies the remaining inputs and retains the vertex qualification on the projective dimension r−2. The existence, normality and full dimension calculation of the stated example are carried background. This entry does not assign them the proof-check status of the Čech map.",
 "FAC no.76, Remark (2), source line 2955: the irregular-cone example has no separately attached external citation in FAC. No external text was retrieved for the example. Footnote 6 at line 2970 belongs to the no.77 terminology for varieties k times of the first species; it is not a citation attached to this cone remark.",
 ["cône","cohomologie","normal"]),
("D010","276–277","81","Homogeneous primary decomposition",
 "FAC starts with a reduced finite primary decomposition of the zero submodule of the finite graded module. The imported theorem supplies homogeneous primary components, their associated homogeneous primes and irredundancy. P3-065 checks how these components and an explicit homogeneous irredundancy witness pass to degree-zero localizations. P3-066 uses the resulting finite list to choose the hyperplane. Existence of primary decomposition and the general associated-prime theory are carried background; the fraction maps, witness and support equality are the targeted checks.",
 "FAC no.81, source section beginning line 3244, through the primary-decomposition paragraph and the multiplication construction before line 3285.",
 ["primaire","support","hyperplan"]),
("D011","277","81","Dimension and nonemptiness of the hyperplane section",
 "For each positive-dimensional projective irreducible component of the support, the chosen hyperplane contains none of that component. The dimension input gives a nonempty intersection of dimension one less. Its proof needs the principal-ideal height theorem in the homogeneous coordinate domain together with projective nonemptiness. P3-067 records those inputs, then checks the finite-difference polynomial calculation, the separate zero-dimensional case and the zero-sheaf convention. The geometric dimension theorem remains background.",
 "FAC no.81, line 3285: the stated 'résultat connu' in the proof of Proposition 6.",
 ["hyperplan","dimension","Hilbert"]),
]

def write():
    blocks=["## F. Background inputs used in the Chapter III expansions\n\nThese entries identify the exact FAC use and the required mathematical output. A citation described as FAC's reference was read in the supplied FAC source; it does not claim that the referenced external work was retrieved or independently audited. The primary later-work sources actually retrieved have their separate addresses, checksums and exact statement locators in section D and the source register.\n"]
    events=[]
    for short,pages,no,title,body,locator,terms in ITEMS:
        nid="FAC-NOTE-"+short
        blocks.append(f"### {nid} — pp.{pages}, no.{no}: {title}\n\n{body}\n\nSource locator: {locator}\n\n{context(nid,terms)}\n\nAssessment: high confidence in the stated dependency and its scope; no independent proof of the background theorem is claimed. Event: carried as background without fault found.\n")
        events.append({"statement_id":nid,"type":"carried as background without fault found",
            "outcome":f"pp.{pages}, no.{no}: {title}. Recorded the exact FAC dependency and required output; the named general theorem remains background, with the separate targeted maps located in NOTES.md."})
    (OUT/"BACKGROUND_DEPENDENCIES.md").write_text("\n".join(blocks))
    save_events("BACKGROUND_DEPENDENCIES.events.tsv",events)
    save_queries()
    print("background records",len(ITEMS))

if __name__=="__main__":write()
