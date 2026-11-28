"""Write attributed Chapter I proof-note proposals and separate event proposals.

Only notes_support outputs are written. FAC sources and main records are read
without mutation. Each note retains exact source-span hashes and per-item
searches of the supplied programme, using the shared context corpus reader.
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "run_20261128/notes_support"
SOURCE = "sources/french-corrected/fac_body.tex"
WHO = "GPT-6 Astra Pro; effort not exposed; FAC-20261128-01; mechanical-support subagent"
NOTES = []

SEARCH = {
    "sheaf": [r"\bfaisceaux?\b|\bsheaf\b|\bsheaves\b", r"\bstalks?\b|\bgerm(?:e|es|s)?\b"],
    "gluing": [r"\brecollement\b|\bgluing\b", r"\bdescente\b|\bdescent\b"],
    "module": [r"\bmodules?\b", r"\bAbelian\b|\babélien\w*\b"],
    "tensor": [r"tensor|tensoriel", r"\bcolimits?\b|limites?\s+inductives?"],
    "hom": [r"\bHom\b", r"\bstalks?\b|\bgerm(?:e|es|s)?\b"],
    "coherence": [r"cohérent|coherent|coherence|cohérence", r"finite.{0,10}present|présentation\s+finie"],
    "oka": [r"\bOka\b|holomorph", r"cohérent|coherent|coherence|cohérence"],
    "cech": [r"Čech|Cech|Tch[eéè]ch", r"refinement|raffinement|recouvrement"],
    "homotopy": [r"homotop", r"cochain|cocha[îi]ne"],
    "filtered": [r"filtered|filtrant|colimit|limites?\s+inductives?", r"exactness|exactitude"],
    "paracompact": [r"paracompact", r"shrinking|rétrécissement|relèvement|lifting"],
    "double": [r"double\s+complex|complexes?\s+doubles?", r"homolog|cohomolog"],
    "acyclic": [r"acyclic|acyclique", r"covering|recouvrement"],
}


def note(title, section, spans, groups, body, *, event=None,
         kind="targeted proof check", confidence="high"):
    number = len(NOTES) + 1
    NOTES.append(dict(id=f"FAC-NOTE-I-OM{number:02d}", title=title,
                      section=section, source_spans=spans, search_groups=groups,
                      body=body.strip(), event=event or title,
                      event_type=kind, confidence=confidence))


note("A separated base and a nonseparated space of germs", 1, [(104,104)], ["sheaf"], r"""
The observation at no. 1 points to germs of functions without exhibiting the two inseparable points. Take the sheaf of germs of continuous real-valued functions on the real line. Let a be the germ at 0 of the zero function and b the germ of the function u(t)=0 for t≥0 and u(t)=t for t<0. Every neighborhood of 0 contains negative t, so a and b are distinct germs. Their local-section neighborhoods intersect over every sufficiently small positive t, where the two representing functions coincide. Hence no disjoint neighborhoods separate a and b in the space of germs. The projection to the real line and the two local sections are the explicit maps used by this example.

Own check: the two germs, their inequality, and the intersection of every pair of basic neighborhoods were checked directly. The example supplies the missing witness in the FAC observation.
""", event="Constructed two distinct continuous-function germs over 0 whose every basic neighborhood pair intersects; checked the local-section maps and neighborhood argument.")

note("Sections form local charts, and evaluation recovers the stalk", 2, [(108,114)], ["sheaf"], r"""
For a local-homeomorphism chart π:V→W through s(x), continuity of s permits shrinking W so that s(W)⊂V. There s=(π|V)⁻¹, so s(W) is open. Such chart sections give a basis of the étalé space. The evaluation map
\[
\Phi:\varinjlim_{U\ni x}\Gamma(U,\mathfrak F)\longrightarrow\mathfrak F_x,
\qquad[U,s]\longmapsto s(x)
\]
is surjective by a chart through any chosen element of the fibre. Two sections with the same value at x agree after both images are restricted to one chart; this proves injectivity and independence of representatives. The inverse sends f to the germ of the inverse chart through f. Addition and negation commute with evaluation, by axiom (II).

Own check: both inverse composites, the common-neighborhood step and the group operations were checked. This also gives the local equality criterion used repeatedly later in Chapter I.
""", event="Checked chart sections, openness of their images, and the mutually inverse evaluation/chart-germ maps between the filtered section limit and the stalk.")

note("The presheaf construction satisfies the two sheaf axioms", 3, [(116,129)], ["sheaf"], r"""
Use the representatives [t,U] defined in FAC. At a common germ of [t,U] and [u,V], equality in the filtered limit supplies a neighborhood W⊂U∩V on which the two representatives have the same restriction. Thus [t|W,W] lies in the intersection, proving the basis axiom. The projection maps [t,U] bijectively to U; its inverse is x↦[t]ₓ. The same basis calculation makes both maps continuous. For addition, restrict representatives t and u to a common open set and use the representative t+u; negation uses −t. These descriptions make the fibrewise group operations continuous.

Own check: basis intersections, the chart inverse and continuity of the two operations were checked. No injectivity of the original map from presheaf sections to sheaf sections was used.
""", event="Checked the basis intersection argument for equal germs, the chart inverse, and continuity of addition and negation in the associated-sheaf construction.")

note("The canonical system of sections reconstructs its sheaf", 3, [(150,156)], ["sheaf","gluing"], r"""
For the system U↦Γ(U,𝔉), send the germ [U,s] to s(x) over x. The inverse is the germ of any chart section through that element, as in OM02. On a basic open [s,U] this map is exactly the section s, so it is a homeomorphism over X and an isomorphism on every fibre. Compatible sections glue by defining s(x) from any member of the covering that contains x; equality on overlaps gives a well-defined continuous section. A section that restricts to zero on a covering is zero at every point. These are precisely the separation and gluing conditions invoked by the immediate deduction.

Own check: the reconstruction maps and their two composites were checked; the local-to-global section argument was written out.
""", event="Expanded the immediate canonical-section-system argument by explicit germ evaluation, inverse charts, separation and gluing.")

note("Sections of the sheaf of germs of arbitrary functions", 3, [(158,158)], ["sheaf"], r"""
In FAC's example the original sections on U are all functions U→G. A compatible family of such functions has the unique union as a function on U, and a function locally zero is pointwise zero. The map t↦(x↦[t]ₓ) therefore identifies this presheaf with the sheaf's section system. Its inverse takes a germ-valued section, chooses local representing functions, and glues them: equality of germs makes the local functions equal on a smaller neighborhood, which ensures agreement pointwise.

Own check: the union and local-representative constructions are inverse. This verifies the stated rapid check of the two conditions without imposing continuity on the original arbitrary G-valued functions.
""", event="Checked the sheaf-of-all-functions example by union of compatible functions and reconstruction from local germ representatives.")

note("Uniqueness in gluing sheaves", 4, [(164,168)], ["gluing","sheaf"], r"""
For two glued objects (𝔉,ηᵢ) and (𝔉′,η′ᵢ), the only possible comparison over Uᵢ is (η′ᵢ)⁻¹ηᵢ. On Uᵢ∩Uⱼ the transition identity ηᵢ=θᵢⱼηⱼ and its primed counterpart give equality of these comparisons. They therefore glue to a map 𝔉→𝔉′. The maps ηᵢ⁻¹η′ᵢ glue in the reverse direction, and both composites are the identity on every Uᵢ, hence everywhere.

Own check: the comparison maps agree on overlaps and their composites are identities. This expands the word “évidente” for uniqueness.
""", event="Checked uniqueness of gluing by local maps (eta_i')^{-1}eta_i, their overlap identity and their inverse composites.")

note("The evaluation maps in the gluing construction", 4, [(170,173)], ["gluing","sheaf"], r"""
For U⊂Uᵢ, evaluate a compatible system (sₖ) at its i-coordinate. Its inverse sends a section s on U to the family θₖᵢ(s|U∩Uₖ). The cocycle identity θₖⱼθⱼᵢ=θₖᵢ gives compatibility of the family; evaluation returns s because θᵢᵢ=1. Conversely, compatibility already says sₖ=θₖᵢ(sᵢ), so the other composite returns the original family. Restriction of a family is coordinatewise restriction, and these evaluation maps commute with it. Passing to germs supplies the chart isomorphisms ηᵢ; the same cocycle calculation gives ηᵢ=θᵢⱼηⱼ.

Own check: the two inverse maps, restriction compatibility and the transition equation were checked explicitly. These are the suppressed compatibility verifications in the construction.
""", event="Checked evaluation/insertion inverses for compatible section families and the gluing transition identity.")

note("Construction of extension by zero across a closed subspace", 5, [(175,193)], ["sheaf","gluing"], r"""
For the closed inclusion i:Y→X, use the system U↦Γ(U∩Y,𝔊). Its stalk is 𝔊ₓ for x∈Y, because the intersections U∩Y are cofinal among Y-neighborhoods. Its stalk is zero at x∉Y, using the open neighborhood X−Y. A section over U is represented by its section on U∩Y and the zero values elsewhere. Near a point of Y, a local section agreeing at that point agrees on a smaller Y-neighborhood; outside Y both representatives are zero. This proves the continuity needed for the inverse restriction map. Over X−Y the inverse chart of the zero element proves continuity directly.

Own check: the stalk identifications, restriction/extension inverse maps, and the neighborhood argument were checked. The use of closedness occurs explicitly in the neighborhood X−Y.
""", event="Expanded existence of closed extension by zero via U↦Gamma(U intersect Y,G), with stalk and restriction/extension inverse checks.")

note("The integer-sheaf action on an abelian sheaf", 6, [(207,207)], ["module","sheaf"], r"""
The action of the constant integer sheaf is (n,f)↦nf in the fibre, where positive n uses repeated addition, zero uses the zero section and negative n uses negation. A local section of the integer sheaf is locally constant. On a neighborhood where it equals one fixed integer, the action is a fixed finite composite of the continuous operations in axiom (II); it is therefore continuous. The module axioms hold fibrewise by the abelian-group identities.

Own check: the scalar action and its continuity are explicit. This supplies the construction behind the passage from abelian sheaves to integer-module sheaves.
""", event="Checked continuity and the fibrewise axioms of the locally constant integer action on an abelian sheaf.")

note("The subsheaf criterion", 7, [(210,218)], ["sheaf","module"], r"""
For a germ g in the proposed fibrewise submodule, the condition on local sections supplies a section of 𝔉 through g whose values remain in the submodules on a neighborhood. Its image is an open chart contained in 𝔊. Hence 𝔊 is open in the étalé space 𝔉, and π|𝔊 remains a local homeomorphism. The submodule property closes these charts under addition, negation and scalar multiplication; their continuity follows by restriction from 𝔉.

Own check: the open-chart construction and every restricted structure map were checked. This is the claim introduced by “Il est clair”.
""", event="Checked that the local-section criterion makes the fibrewise submodule union open, with inherited continuous module operations.")

note("Quotient sheaves and their local section lifts", 7, [(220,226)], ["sheaf","module"], r"""
Let q:𝔉→⊔ₓ𝔉ₓ/𝔊ₓ be the fibrewise quotient. A local section s of 𝔉 gives a candidate chart q∘s. Two such charts have equal value at x exactly when s−t has its germ in 𝔊ₓ; the subsheaf criterion then makes them equal near x. This gives well-defined local-homeomorphism charts for the quotient. The inverse image under q of the image of a chart is a union of translates by local sections of 𝔊, hence is open. Thus this chart topology is the quotient topology used by FAC. A quotient section near x agrees with one chart through its value at x, yielding the asserted local lift.

Own check: the chart compatibility, quotient-topology comparison maps and local lift were checked.
""", event="Checked quotient-sheaf charts, equality with the quotient topology and existence of local section lifts.")

note("A concrete obstruction to a global quotient lift", 7, [(226,231)], ["sheaf","gluing"], r"""
Take X to be the circle, 𝔅 the sheaf of continuous real-valued functions, and 𝔠 the sheaf of continuous circle-valued functions under multiplication. The morphism β(u)=exp(2πiu) has the locally constant integer sheaf as kernel and has local lifts on arcs. The identity map of the circle is a global section of 𝔠. A real lift u would make u(exp(2πit))−t an integer-valued continuous function on [0,1], hence constant. Its values at 0 and 1 differ by −1, contradicting constancy. Thus the local quotient maps and the displayed global-sections map exhibit precisely the failure asserted in FAC.

Own check: kernel, local lifting and the endpoint obstruction were checked. This is an explicit witness for the statement deferred to no. 24.
""", event="Constructed the circle exponential exact sheaf sequence and checked that the identity circle-valued section has no global real lift.")

note("Continuity of a fibrewise homomorphism through local sections", 8, [(234,234)], ["sheaf","hom"], r"""
A continuous map of étalé spaces carries each continuous section to a section by composition. Conversely, the chart maps s:U→𝔉 have open images and form a basis. On s(U), a fibrewise map φ satisfying the stated section condition is (φ∘s)∘(π|s(U)), a composite of continuous maps. These formulas on the open chart cover prove continuity of φ. For the inclusion of a subsheaf and projection to a quotient, the corresponding section maps are exactly those constructed in OM10 and OM11.

Own check: both implications are supplied by explicit chart factorizations.
""", event="Checked the equivalence between continuity and preservation of local sections using open étalé charts.")

note("The direct-sum sheaf and its section coordinates", 9, [(256,256)], ["sheaf","module"], r"""
The space used by FAC is the fibre product 𝔉×ₓ𝔊. Around (f,g) over x choose section charts s:U→𝔉 and t:U→𝔊 on one common neighborhood. The map y↦(s(y),t(y)) is a chart of the fibre product over U, proving the sheaf axiom. The two projections send a section to its two coordinate sections; the inverse sends (s,t) to y↦(s(y),t(y)). Both composites are identities, and fibrewise addition and scalar multiplication commute with the projections.

Own check: the chart and the inverse section-coordinate maps establish the immediate assertion in no. 9.
""", event="Checked direct-sum sheaf charts and the inverse projection/pairing maps on sections.")

note("Tensor products and filtered germs", 10, [(267,275)], ["tensor","sheaf"], r"""
At x the comparison sends [U,Σsᵢ⊗tᵢ] to Σ[sᵢ]ₓ⊗[tᵢ]ₓ, with coefficient ring lim A(U)=Aₓ. Its inverse represents each of the finitely many tensor factors and coefficients on a common neighborhood U and forms the corresponding tensor there. A balancing relation (sa)⊗t=s⊗(at), an additive relation, or an equality of representatives involves finitely many germs, so it holds on one further common neighborhood. The inverse therefore respects all defining tensor relations. Both composites fix pure tensors and hence all elements.

Own check: the finite-representative and relation arguments prove the exact comparison used by the construction. Tensor products here are characterized by their balanced-bilinear universal property; no assertion from the cited external exercise was imported without this check.
""", event="Checked the mutually inverse finite-representative maps between the filtered tensor system and the tensor product of stalks.")

note("Functoriality and right exactness of sheaf tensor products", 10, [(277,294)], ["tensor","module"], r"""
The morphism φ⊗ψ is specified on each pure tensor by f⊗g↦φ(f)⊗ψ(g); balancedness follows from linearity, and local representing sections prove continuity. For a cokernel F/F′, the maps
\[
\overline f\otimes g\longmapsto [f\otimes g],\qquad
[f\otimes g]\longmapsto\overline f\otimes g
\]
identify (F/F′)⊗G with (F⊗G)/im(F′⊗G). Changing f by an element of F′ changes the first representative by the displayed image; the reverse map kills that image. Applying these fibrewise maps gives the right-exact sequence stated by FAC. The identity and composition laws follow on pure tensors.

Own check: the induced maps, their well-definedness and inverse composites were checked. This expands the transfer of the usual module properties to sheaves.
""", event="Checked tensor functoriality on pure tensors and the explicit quotient/tensor isomorphism yielding right exactness.")

note("The stalk of the Hom sheaf: a concrete kernel", 11, [(305,307)], ["hom","sheaf"], r"""
Use X={0}∪{1/n:n≥1} with its subspace topology, A the constant integer sheaf, F=⊕ₙA and G=A. Each singleton {1/n} is open and closed. Let eₙ be its locally constant indicator, and define φ:F→G by multiplication by eₙ on the nth summand. At 0 every eₙ has zero germ, so φ₀:F₀→G₀ is zero. On every neighborhood of 0 some 1/n remains, and φ on the nth summand has value 1 there; hence the germ of the local morphism φ in Hom(F,G)₀ is nonzero. Under FAC's map ρ it goes to the zero stalk homomorphism.

Own check: the scalar maps, their assembly through the direct sum, and the two germ calculations were checked. This supplies an explicit witness for the general non-bijectivity assertion. FAC's later finite-presentation comparison is a separate numbered result whose hypotheses remain in force there.
""", event="Constructed a nonzero germ of a Hom-sheaf section mapping to the zero stalk homomorphism, using a convergent sequence and clopen indicators.")

note("The two Hom functor variables", 11, [(309,326)], ["hom","sheaf"], r"""
For φ:F′→F and ψ:G→G′, a local homomorphism u:F|U→G|U is sent to ψ|U∘u∘φ|U. Restriction commutes with this composition, so passage to germs defines the asserted Hom-sheaf morphism. Evaluation at x sends its germ to ψₓuₓφₓ, showing compatibility with ρ. Identity maps and composition are checked by associativity of these explicitly typed composites.

Own check: restriction compatibility, stalk evaluation and the identity/composition maps were checked.
""", event="Checked the Hom-sheaf morphism u↦psi u phi, its restriction compatibility and its stalk-evaluation square.")

note("A local finite presentation from coherence", 12, [(362,364)], ["coherence","module"], r"""
Choose finitely many local generators sᵢ of F and the surjection u:Aᵖ→F, (aᵢ)↦Σaᵢsᵢ. Coherence makes R=ker u finitely generated near the point. Choose its generators rⱼ and define v:Aᑫ→Aᵖ by sending the jth basis section to rⱼ. Its image is exactly R, so the induced map coker v→F is an isomorphism on each stalk, with inverse sending an element to any coefficient vector modulo R. Different choices of coefficients differ by R.

Own check: the two maps and the cokernel identification expand the immediate proof of Proposition 2.
""", event="Constructed a local presentation from generators and relation generators, with the explicit cokernel-to-sheaf inverse.")

note("Relations in a finite-type subsheaf of a coherent sheaf", 12, [(366,368)], ["coherence","module"], r"""
For sections s₁,…,sₚ of G⊂F, the maps Aᵖ→G and Aᵖ→F have the same kernel: a coefficient vector maps to zero in G exactly when its image in F is zero, because G→F is a fibrewise injection. Thus R_G(s)=R_F(s), with the identity coefficient-vector map in both directions. The latter is locally finitely generated by coherence of F. Together with the stated finite-type property of G, this verifies both defining conditions of coherence.

Own check: the kernel identification and transfer of the defining two conditions were checked.
""", event="Checked equality of relation kernels under the subsheaf injection and the coherence conclusion for the finite-type subsheaf.")

note("Generators in a sheaf extension", 13, [(383,383)], ["coherence","module"], r"""
In the exact sequence 0→F→G→H→0, take local generators nⱼ of F and sᵢ of H, with chosen local lifts s′ᵢ in G. For a germ g∈G_y, write β(g)=Σaᵢsᵢ(y). Then g−Σaᵢs′ᵢ(y) belongs to ker β=im α, so it equals Σbⱼα(nⱼ(y)). This expresses g as a combination of the displayed finite list s′ᵢ and α(nⱼ).

Own check: the subtraction and lifting argument gives the finite-type assertion introduced by “Il est alors clair”. The remainder of FAC's relation-generator proof is outside this particular abbreviated step.
""", event="Expanded the clear finite-generation step in an extension by lifting quotient generators and expressing the remaining kernel element.")

note("Kernels, cokernels, sums and intersections of coherent sheaves", 13, [(388,405)], ["coherence","module"], r"""
For φ:F→G, its image I is finite type because it is a quotient of F; the inclusion I→G identifies I with a finite-type subsheaf of a coherent sheaf, so OM20 applies. The two displayed exact sequences then give ker φ and coker φ by FAC Theorem 1. Finite direct sums use the split exact sequence 0→F→F⊕G→G→0 with the inclusion and projection from OM14 and the same theorem. For F,G⊂H, the addition map F⊕G→H has image F+G. The intersection is ker(F→H/G), with inclusion f↦f; its inverse from that kernel is the same germ viewed in G as well. These maps verify the precise applications of the coherence results.

Own check: images, kernels, split-sequence and intersection maps were checked. FAC Theorem 1 is used as the already supplied extension-coherence result; this item checks its applications rather than claiming a new independent proof of that theorem.
""", event="Checked exact image/kernel/cokernel sequences and the sum/intersection maps used with FAC Theorem 1 and Proposition 3.")

note("The ring sheaf is finite type over itself", 15, [(439,441)], ["coherence","module"], r"""
The single unit section 1 generates A on each open set: the map A→A sending a to a·1 is the identity, with itself as inverse. Its continuity is part of the unit-section convention stated at the start of §2. Thus the finite-type condition in coherence is already satisfied, leaving exactly the condition on relation sheaves that FAC states next.

Own check: the generator map and identity composite were checked.
""", event="Checked the unit-section generator map A→A and the reduction of ring-sheaf coherence to its relation condition.")

note("Oka's coherence theorem, invoked as an external result", 15, [(443,443)], ["oka"], r"""
FAC invokes coherence of the sheaf of holomorphic-function germs on a complex analytic manifold, referring to [3], exposé XV, and [5], §5. A proof must establish local finite generation of the sheaf of relations among every finite family of holomorphic functions. In a coordinate polydisc, this is the analytic relation theorem; a full proof requires its convergence-sensitive division argument and the resulting finite relation generators. The required output is a common-neighborhood finite list, together with the map generating every nearby relation kernel.

Status: this item records precisely what FAC imports and what its proof must supply. No external edition was opened and no independent proof of Oka's theorem was carried out here. The main reviewer owns external-source verification.
""", kind="carried as background without fault found", confidence="high for the identified proof obligation; theorem not independently checked here", event="Recorded FAC's invocation of Oka coherence and the required local finite relation-generation theorem; external proof not checked in this support note.")

note("The algebraic ring-sheaf coherence claim deferred to no. 37", 15, [(445,445)], ["coherence","sheaf"], r"""
FAC's second example explicitly sends the proof of coherence of the local-ring sheaf on an algebraic variety to no. 37, Proposition 1. The required construction is the local map Oᵖ→O, (aᵢ)↦Σaᵢfᵢ, followed by finite generators of its kernel on one neighborhood. This note records the forward proof dependency and its exact target; Chapter II's dedicated note supplies the finite affine algebra argument and its local sheaf maps.

Status: deferred FAC proof identified. The proposition's proof is handled in the Chapter II support file, so this item assigns no independent re-proof credit to the forward reference.
""", kind="carried as background without fault found", event="Recorded the explicit no.15→no.37 Proposition1 proof dependency and its relation-kernel target; ChapterII owns the proof check.")

note("Finite-type submodules of a finite free coherent sheaf", 15, [(465,465)], ["coherence","module"], r"""
For the coherent ring sheaf A, finite direct sums make Aᵖ coherent. A finite-type subsheaf G→Aᵖ then has the same relation kernels as its image in Aᵖ, as in OM20, and is coherent. In the reverse direction, finite type is condition (a) in FAC's definition of coherence. The comparison map is the given inclusion, and the relation-kernel comparison is the identity on coefficient vectors.

Own check: the omitted Proposition 8 argument is reduced to these explicit maps and the definition.
""", event="Checked Proposition8 by the inclusion in coherent A^p and the identity comparison of relation kernels.")

note("Changing coefficients through a quotient ring sheaf", 16, [(474,474)], ["coherence","module"], r"""
Let π:A→A/J be the quotient, acting on the stated A/J-module F. The same sections sᵢ generate over either ring: Σaᵢsᵢ=Σπ(aᵢ)sᵢ, and every quotient coefficient has a local lift. For relations, coefficient reduction gives R_A(s)→R_{A/J}(s). A quotient relation has locally lifted coefficients aᵢ; its evaluation on F is already zero, since J annihilates F, so the lifted vector belongs to R_A(s). The kernel consists exactly of Jᵖ. This supplies the surjection of relation sheaves used in the displayed proof.

Own check: the generator comparison and exact coefficient-reduction map were checked; the later applications of coherence in FAC remain the cited numbered results.
""", event="Checked finite generators under A→A/J and the surjection R_A(s)→R_{A/J}(s) with kernel J^p.")

note("Finite type under closed extension", 17, [(478,482)], ["sheaf","module"], r"""
For U⊂X and V=U∩Y, extend the map Aᵖ|V→F|V by its original stalk maps on Y and zero maps elsewhere. This gives (A^X)ᵖ|U→F^X|U. Restriction to Y reverses the construction. At points of Y, surjectivity is the original one; outside Y, both the target and its required generators are zero. A finite local generator list therefore extends and restricts through these inverse morphism constructions.

Own check: the extension/restriction maps and the stalkwise surjectivity test prove Proposition 10's immediate conclusion.
""", event="Checked finite type under closed extension via inverse extension/restriction of finite generator maps.")

note("Coherence under closed extension", 17, [(484,490)], ["coherence","sheaf"], r"""
For a finite section family s on V=U∩Y, let s^X denote its extension. The relation sheaf R_{A^X}(s^X) has stalk R_A(s) at points of Y and zero stalk elsewhere. The coefficient-vector identity on Y and the zero maps outside Y identify it with (R_A(s))^X; these maps commute with the generator morphisms. Proposition 10 transfers finite type for both F and each relation sheaf. Restriction reverses the same identifications. Taking F=A gives the stated ring-sheaf corollary.

Own check: the relation-sheaf isomorphism and the two directions through the defining coherence conditions were checked. This expands “On démontre de même”.
""", event="Checked closed-extension coherence through the explicit isomorphism R_{A^X}(s^X)=(R_A(s))^X and Proposition10.")

note("The constant-sheaf construction", 1, [(106,106)], ["sheaf","module"], r"""
For the stated space X×G with G discrete, U×{g} projects homeomorphically to U. On the fibre product of two copies, addition is (x,g,h)↦(x,g+h), and negation is (x,g)↦(x,−g). Every group coordinate is discrete, so these maps are continuous on each open piece U×{g}×{h}. These are the two axioms in no. 1, checked directly for the example.

Own check: the projection charts and both continuous structure maps were verified. This unflagged construction was added by reading the surrounding source, beyond the keyword list.
""", event="Checked the constant-sheaf example through product charts and the explicit discrete-coordinate group operations.")

note("Ring and module structures from section systems", 6, [(199,205)], ["module","sheaf"], r"""
For the ring systems in no. 6, a product of two germs is represented on a common open set by the product of their representatives; additive and multiplicative identities are independent of representatives because equal germs agree after restriction. Multiplication is continuous on local section charts by the chart associated with the product section. Compatible units give the unit section. For module systems the same construction uses (a,s)↦as, with the ring and module restrictions commuting with this operation. Taking germs of sections recovers the original ring or module fibre by OM02.

Own check: the operations on representatives, independence after shrinking and chart continuity were checked. These give the structures asserted without a separate proof in no. 6.
""", event="Checked ring multiplication, units and scalar action in the associated-sheaf construction on common-neighborhood representatives.")

note("Transposing a simplicial operation with restrictions", 19, [(527,542)], ["cech","homotopy"], r"""
For h(s)=Σₜcₛᵗt, the source support condition gives Uₛ⊂Uₜ. Thus (ᵗhf)ₛ=Σₜcₛᵗfₜ|Uₛ has the required target. For two operations, expand the two finite sums. The coefficient of the final simplex is the product of the two integer coefficients, while restriction from Uᵤ through Uₜ to Uₛ equals restriction directly to Uₛ. The resulting expression is exactly ᵗ(h₁h₂)=ᵗh₂·ᵗh₁ with the order stated in FAC. Addition and the identity are obtained by adding coefficients and taking the Kronecker-delta coefficients.

Own check: the domains of every restriction and the reversed composition order were checked. This expands all three identities introduced as immediate.
""", event="Checked the three transpose identities by coefficient expansion and transitivity of the explicitly typed restriction maps.")

note("The two coboundary operations square to zero", 20, [(554,569)], ["cech","homotopy"], r"""
In ∂²(i₀,…,iₚ₊₂), deleting positions a<b occurs twice: deleting b after a has coefficient (−1)ᵃ(−1)ᵇ⁻¹, and deleting a after b has coefficient (−1)ᵇ(−1)ᵃ. Their sum is zero. These pairs account for every term. In the transposed cochain calculation, both terms restrict the same component to the same final intersection, so their sections also cancel. Thus d²=0 with FAC's restriction maps and signs.

Own check: the pairwise cancellation proves the identity for arbitrary degree. The finite integer-chain calculation in the support script checks this formula on all ordered tuples over three vertices through degree four as an additional sign check.
""", event="Checked boundary and coboundary square-zero identities by the paired-deletion cancellation, retaining all restriction maps.")

note("The differential preserves alternating cochains", 20, [(577,577)], ["cech","homotopy"], r"""
The defining zero and sign equations are preserved by addition and negation, so alternating cochains form the stated subgroup. Under a swap of adjacent indices, the terms of df that omit neither swapped index acquire the minus sign from alternation of f. The two terms omitting one of them exchange positions with opposite boundary signs. Hence df changes sign. On a tuple with repeated indices, terms omitting neither repeat vanish; the two remaining faces are related by the permutation that moves one repeated position to the other, and their boundary signs cancel. Consequently df also vanishes on repeated tuples, including over coefficient groups with 2-torsion.

Own check: the transposition and repeated-index cases were checked separately; this proves the stated subcomplex property without division by factorials.
""", event="Checked preservation of alternation by adjacent-transposition signs and cancellation on repeated-index tuples.")

note("An explicit integral homotopy for the alternating projector", 20, [(584,595)], ["cech","homotopy"], r"""
Use FAC's ordered-tuple chain map a=h: it sorts a tuple with its permutation sign and sends repeated tuples to zero. Deleting a vertex before or after sorting has the same oriented face, so ∂a=a∂; a fixes vertices and a²=a. An explicit carrier-preserving homotopy is obtained recursively. Set k₀=0. For a basis n-simplex s, put
\[
z_s=s-a(s)-k_{n-1}(\partial s),\qquad
k_n(s)=v(s)*z_s,
\]
where v(s) is the least vertex of s and v* means prepend v to every tuple. Induction gives ∂zₛ=0. The cone identity ∂(v*z)=z−v*∂z therefore gives ∂kₙ(s)+kₙ₋₁∂s=s−a(s). Every tuple used has vertices among those of s, so transposition is valid for the original cover intersections. The transpose P=ᵗa fixes an alternating cochain and sends every cochain to its alternating extension from increasing tuples; P²=P. The displayed homotopy transposes to 1−P=Hd+dH.

Own check: the recursion, cone identity, carrier condition and projector identities were checked. This gives the construction for the existence assertion referred to [7], and proves that inclusion and P induce inverse cohomology maps. The finite support calculation verifies the integer identities through degree four.
""", event="Constructed and checked the carrier-preserving recursive cone homotopy for FAC's sorting projector, including its transposed inverse cohomology maps.")

note("Independence of the refinement map", 21, [(605,631)], ["cech","homotopy"], r"""
For the two refinement choices τ and τ′, define the chain prism
\[
P(i_0,\ldots,i_n)=\sum_{h=0}^{n}(-1)^h
(\tau i_0,\ldots,\tau i_h,\tau' i_h,\ldots,\tau' i_n).
\]
In ∂P+P∂, faces away from the change between τ and τ′ cancel in pairs. The faces at successive changes cancel with each other; the two endpoints remain, giving τ′_*−τ_*. Every mixed intersection contains U_{i₀…iₙ}, since each Uᵢ lies in both selected cover members, so all transposed restrictions exist. The transpose is precisely FAC's k, and the identity becomes dk+kd=τ′−τ. On a cocycle, the difference is the boundary d(kf).

Own check: the endpoint signs, intermediate cancellations and domains were checked in arbitrary degree; integer-chain checks through degree four accompany this argument.
""", event="Checked the refinement prism formula, its endpoint signs and valid restriction domains, proving equality of the induced maps.")

note("Refinement composition and cofinal representatives", 22, [(639,649)], ["cech","filtered"], r"""
Compose the chosen index maps for U≺V and V≺W. Restriction transitivity makes the resulting cochain map equal to the direct refinement map for the composite choice. OM36 makes its cohomology map independent of that choice. Identity index maps give identity maps, and mutual refinements therefore give inverse cohomology maps. For a cofinal family, send its limit class [V,a] to the same representative in the full limit. To reverse this map, refine any representative (U,a) by a member V of the family and use its image there. Two choices become equal after a common further refinement in the family. These constructions prove both inverse composites. Finite and locally finite covers give the special cofinal families under the covering properties named by FAC.

Deleting duplicate members of a covering also has explicit refinement maps: send i to the open set Uᵢ, and for each distinct member W choose an index i_W with Uᵢ_W=W. Their cohomology composites are identities by the same choice-independence calculation. The distinct-member covers lie in the set of subsets of the topology of X; this supplies the set of representatives used in the definition.

Own check: the composition maps, representative-level inverse, choice independence and duplicate-removal refinement maps were checked.
""", event="Checked composition/identity of refinement maps and the explicit inverse on representatives for restriction to a cofinal family.")

note("Functoriality and finite sums in sheaf cohomology", 23, [(656,673)], ["sheaf","cech"], r"""
A sheaf morphism φ acts on each cochain component by fₛ↦φ∘fₛ. It commutes with restrictions and finite alternating sums, hence with d and all refinement maps. Composition, addition and identities therefore hold already on cochains and pass to cohomology and the filtered limit. For F=G₁⊕G₂, the inclusions ιᵢ and projections πᵢ satisfy πᵢιⱼ=δᵢⱼ and ι₁π₁+ι₂π₂=1. Applying the verified cochain operations preserves these equations. They give the mutually inverse maps between Hᑫ(F) and Hᑫ(G₁)⊕Hᑫ(G₂).

Own check: the commuting maps and both finite-sum inverse composites were checked.
""", event="Checked cochain functoriality and the inclusion/projection identities giving the finite direct-sum cohomology isomorphism.")

note("Exactness of cochains up to the image complex", 24, [(675,687)], ["sheaf","cech"], r"""
On every intersection, the map Γ(A)→Γ(B) is injective. A section b of B mapping to zero has every germ in im α; its local lifts in A agree on overlaps because α is injective, so they glue to a unique lift. This proves kernel=im for sections, and coordinatewise for the product defining each cochain group. Define C₀ as the actual image of C(B)→C(C); the map onto C₀ is surjective by that definition. Because β commutes with d, this image is a subcomplex, giving the short exact sequence of complexes used by FAC.

Own check: local kernel lifts, their gluing and the coordinatewise image-complex maps were checked.
""", event="Checked section and cochain left exactness by unique local kernel lifts and verified the image subcomplex C0.")

note("The usual connecting homomorphism written on representatives", 24, [(685,693)], ["cech","double"], r"""
For a cocycle c∈C₀ᑫ(C), choose b∈Cᑫ(B) with βb=c. Then βdb=dc=0, so there is a unique a∈Cᑫ⁺¹(A) with αa=db. Injectivity of α gives da=0. Define δ[c]=[a]. Replacing b by b+αu changes a by du; replacing c by c+dv and lifting v changes b by a term whose differential changes a only by a boundary. Thus δ is well defined. The equalities ker δ=im β, ker α*=im δ, and the neighboring kernel=image statements follow by reversing these same lift equations. This is the connecting operator called customary in FAC.

Own check: existence, independence of both representative choices and the three exactness steps were checked explicitly.
""", event="Constructed the connecting map by alpha(a)=d(b), checked independence of choices and the neighboring exactness equations.")

note("Refinements and the liftable-cochain subcomplex", 24, [(695,724)], ["cech","homotopy"], r"""
Write a liftable cochain as c=βb. A refinement sends it to τc=β(τb). The prism operator of OM36 sends it to kc=β(kb), because every term is an integer coefficient times a restriction, both commuting with β. Thus both refinement maps and their comparison homotopy preserve C₀. Their induced maps on H₀ are independent of the index choice. In the connecting construction, the refined lift τb gives α(τa)=d(τb), so δ commutes with refinement as well.

Own check: these three commuting formulas verify the passage to the H₀ limit and its connecting map.
""", event="Checked preservation of C0 by refinements and prism homotopies, and naturality of the connecting map using refined lifts.")

note("Exactness after filtered passage to the limit", 24, [(746,755)], ["filtered"], r"""
Represent an element in the kernel of a limiting map by x at one stage. Its image is zero in the limit, so it becomes zero at a later stage by the defining equivalence relation. Exactness at that stage supplies a preimage y, whose limit class maps to the original class. A composition already zero at every stage is zero on representatives. This proves kernel=image in the limiting sequence; the same representative argument gives injectivity at the first term. Applied to cover refinements, a common later stage is obtained from a common refinement.

Own check: the finite representative argument proves the exactness assertion cited to [7], including the precise comparison maps.
""", event="Checked exactness of the filtered limit on representatives by moving a zero image to one later stage and lifting there.")

note("The omitted degree-zero comparison and the initial exact sequence", 24, [(763,781)], ["cech","sheaf"], r"""
A degree-zero cocycle is a global section c. Choose local lifts bₓ of c after covering X by small neighborhoods; this places its restricted 0-cocycle in C₀, proving surjectivity of H₀⁰→H⁰. Injectivity follows because a degree-zero cocycle has no incoming boundary: a representative vanishing after refinement has each local section zero and is itself zero. For degree one, a liftable cocycle that becomes a boundary df can be moved to a common stage where that equation holds, then refined so that the 0-cochain f lifts; it is now a boundary in C₀. These are exactly the bijection in degree zero and injection in degree one needed to replace H₀ by H in the initial segment of the long exact sequence. The final surjectivity corollary follows from its kernel=image equation when its displayed obstruction group is zero.

Own check: the degree-zero maps, the degree-one refinement step and the exact-sequence splice were checked. This expands “On démontre de même” and the following immediate consequence.
""", event="Checked H0^0→H^0 bijectivity, the refined primitive proving H0^1→H^1 injectivity, and the resulting initial exact sequence.")

note("From the higher-cochain lifting lemma to the comparison isomorphism", 25, [(806,815)], ["paracompact","cech"], r"""
For surjectivity, represent a class by a cocycle c on one cover and apply FAC's lifting lemma to c. Its refined cocycle lies in C₀, giving a preimage class. For injectivity, start with a C₀-cocycle whose image becomes zero in H(C); move to a common refinement on which it equals df. Apply the same lemma in degree q−1 to f. After that refinement, f belongs to C₀ and the original class is zero in H₀. Degree zero uses the preceding note. All maps are the canonical refinement maps already checked.

Own check: the two representative constructions prove the immediate consequence once the stated lifting lemma is supplied; the topological ingredient in that lemma is recorded separately below.
""", event="Checked both inverse/class-kernel arguments deriving the H0^q→H^q isomorphism from the higher-cochain lifting lemma.")

note("The simultaneous-neighborhood step in the paracompact lifting proof", 25, [(817,827)], ["paracompact","sheaf"], r"""
FAC first uses a locally finite cover (Vⱼ) and a shrinking (Wⱼ) with closure(Wⱼ)⊂Vⱼ. The existence of that shrinking is the topological background input: its proof must produce a same-index open cover and these closure inclusions from Hausdorff paracompactness.

For the subsequent step, fix x. Local finiteness leaves only finitely many Vⱼ meeting some initial neighborhood N. For the finitely many tuples whose V-intersections contain x, local quotient lifting gives finitely many lift neighborhoods; intersect them. Intersect further with each Vⱼ and Wⱼ that contains x. For any remaining Wⱼ with x∉Vⱼ, the closure inclusion gives x∉closure(Wⱼ); intersect with the complements of those finitely many closures. Call the resulting neighborhood Uₓ. It satisfies (a), (b), and (c). In the proof's nonempty intersection Uₓ₀∩…∩Uₓq, condition (b) puts Uₓ₀ in every V_{τxₖ}; condition (c) then supplies the lift on Uₓ₀ and restriction supplies the required cochain component.

Own check: the finite-intersection construction and the final lift restrictions were checked. The general paracompact shrinking theorem is identified as background, with no independent re-proof credit assigned here.
""", event="Checked the finite neighborhood construction satisfying(a)-(c) and the resulting restricted lifts; paracompact shrinking remains an explicitly identified background input.")

note("The algebraic-variety exact sequence deferred to no. 47", 25, [(837,837)], ["coherence","cech"], r"""
The sentence at the end of no. 25 explicitly postpones the comparison H₀ᑫ→Hᑫ for an algebraic variety with coherent kernel to no. 47. Its proof needs liftable representatives after refinement, or an equivalent construction that identifies the same H₀ classes and connecting map. This is an internal forward dependency, with the precise target no. 47 rather than a proof supplied on page 218. The Chapter II support note covers the affine-acyclic-cover route used there.

Status: dependency and required comparison map identified. The proof event belongs to the Chapter II item, and this forward reference receives background status only.
""", kind="carried as background without fault found", event="Recorded the no.25→no.47 deferred proof dependency and the exact H0-to-H comparison that it must supply.")

note("Cohomology of a sheaf concentrated on a closed subspace", 26, [(839,853)], ["sheaf","cech"], r"""
For a cover (Vᵢ) of Y, choose open Wᵢ⊂X with Wᵢ∩Y=Vᵢ and put Uᵢ=Wᵢ∪(X−Y). These Uᵢ cover X and induce the original cover of Y. On each intersection, restriction Γ(U_s,F)→Γ(U_s∩Y,F|Y) has the inverse extension map from OM08. These maps commute with all restrictions, so they are inverse cochain maps. Every Y-cover is reached by the displayed construction; representative classes on refinements then give inverse maps on the limiting cohomology groups.

Own check: the cover construction and the two cochain maps establish the comparisons that FAC compresses into its two facts.
""", event="Checked the cover extension U_i=W_i union(X-Y), inverse restriction/extension maps on each cochain component and their limiting comparison.")

note("The quotient step in the first-quadrant double-complex argument", 27, [(879,898)], ["double"], r"""
The subcomplex K_{II} has term ker(d′:K^{0,q}→K^{1,q}); anticommutation gives d′d″x=−d″d′x=0, so it is stable. In the row quotient, its degree-zero term is K^{0,q}/ker d′, whose map to K^{1,q} is injective. At higher horizontal degrees, the quotient row has the same kernels and images as the original row. Thus the vanishing of the positive horizontal cohomology in FAC's proposition makes every quotient row acyclic. The short exact sequence K_{II}→K→K/K_{II} then has the usual lift-defined connecting maps of OM40. FAC's bounded-total-degree filtration argument proves the quotient total complex acyclic and identifies the inclusion's inverse on cohomology by exactness.

Own check: the subcomplex, quotient-row kernel/image calculations and the exact-sequence reduction were checked. The displayed finite diagonal filtration in FAC supplies the subsequent induction.
""", event="Checked stability of KII, exactness of the quotient rows and the short-exact-complex reduction used in the double-complex proposition.")

note("The sign in the double-cover total differential", 28, [(921,951)], ["double","cech"], r"""
The two raw cover differentials commute: deleting a U-index and a V-index in either order gives the same restricted section with coefficient (−1)^{a+b}. Within either block, paired deletions give square zero. FAC sets d′=d_U and d″=(-1)^p d_V on bidegree(p,q). Thus d′d″ has coefficient (-1)^p, while d″d′ has coefficient (-1)^{p+1}, on the same composite d_Ud_V. Their sum is zero. Also (d″)²=d_V² because p stays fixed in a vertical step.

Own check: the restriction maps, both raw commutations and the changed sign after a horizontal step were checked explicitly.
""", event="Checked commuting cover restrictions and the factor(-1)^p that makes the total differentials anticommute.")

note("Row cohomology and the augmentation from the second covering", 28, [(953,971)], ["double","cech"], r"""
For fixed q, the horizontal complex is the product over V-simplices s′ of C•(U_{s′},F). The map on cohomology sends a product cocycle to its component classes. Its kernel consists of product boundaries: choose a primitive in each component and collect them into the product cochain. Thus kernels and images give the displayed product of cohomology groups. In horizontal degree zero, each compatible family of local sections glues to a unique section on V_{s′}. Its inverse is restriction, giving (ι″f)_{i₀,s′}=f_{s′}|Uᵢ₀∩Vₛ′. At p=0 the vertical sign is +1, so ι″ commutes with the remaining differential.

Own check: the componentwise map, its inverse kernel calculation and the gluing/restriction augmentation were checked. Choosing a primitive in each component uses the same ordinary choice of representatives implicit in product arguments here.
""", event="Checked the product cohomology map and the explicit gluing/restriction inverse for iota-double-prime, including its differential.")

note("The augmentation from the first covering", 28, [(973,973)], ["double","cech"], r"""
For fixed U-simplex s, the vertical complex has differential (-1)^p d_V. Its kernel and image agree with those of d_V, since multiplication by (-1)^p is an invertible scalar. A vertical zero-cocycle therefore glues to a section on U_s. The inverse is (ι′f)_{s,j₀}=f_s|Uₛ∩Vⱼ₀. Horizontal restriction commutes with this formula, giving the asserted cochain isomorphism C(U,F)→C_I(U,V;F). In all vertical degrees the corresponding product-cohomology map is the component map from OM50, with the scalar explicitly accounted for by multiplication by (-1)^p.

Own check: the scalar inverse and gluing/restriction maps were checked, expanding the statement by symmetry.
""", event="Checked the first-cover augmentation by gluing vertical zero-cocycles and accounted explicitly for the fixed(-1)^p scalar.")

note("Applying horizontal acyclicity to the double covering", 29, [(977,979)], ["double","acyclic"], r"""
Under the vanishing condition in FAC Proposition 3, OM50 identifies every positive horizontal cohomology row with a product of zero groups. OM48 then makes inclusion C_{II}→Tot C a cohomology isomorphism. Compose this inclusion with the checked cochain isomorphism ι″:C(V,F)→C_{II}. This composite is exactly the map named in Proposition 3; the inverse on cohomology first uses the inverse of the inclusion and then the gluing inverse of ι″.

Own check: the two typed maps and their composition identify the map to which the earlier propositions apply.
""", event="Checked that the map in Proposition3 is the composite of iota-double-prime and the acyclic-row inclusion, with the corresponding inverse maps.")

note("A cover containing its whole space is acyclic in positive degrees", 29, [(983,985)], ["acyclic","homotopy"], r"""
Choose an index * whose cover member is Y itself. Define (hf)_{i₀…i_{q−1}}=f_{*,i₀,…,i_{q−1}}, restricting to the same intersection; insertion of * changes no open intersection. Expanding d gives dh+hd=1 in positive degrees: the first deleted face gives f, and every other term cancels the corresponding term of hd. In degree zero the augmentation is the global section determined by compatibility. Thus every positive cocycle is the boundary d(hf). This supplies a direct contraction behind the comparison with the one-set cover used in FAC.

Own check: the insertion map, domains and cancellation were checked.
""", event="Checked an explicit insertion contraction for a covering that contains Y as one member, proving its positive cohomology vanishing.")

note("The mixed cochain comparison in Proposition 4", 29, [(996,1032)], ["double","homotopy"], r"""
For the n-cocycle f and refinement choice τ:J→I used by FAC, set gᵖ_{I,J}=f_{I,τJ}|U_I∩V_J, with p+1 U-indices and n−p V-indices. All restrictions exist from Vⱼ⊂U_{τj}. Expanding df=0 on the concatenated tuple gives
\[
\sum_{a=0}^{p}(-1)^a f_{I\setminus i_a,\tau J}
=(-1)^p\sum_b(-1)^b f_{I,\tau(J\setminus j_b)}.
\]
This is d′gᵖ⁻¹=d″gᵖ with exactly the total-complex sign. At the first endpoint, the omitted U-block yields d″g⁰=ι″(τf); at the last endpoint, the omitted V-block yields d′gⁿ⁻¹=(-1)^nι′f. Hence the alternating sum of the gᵖ has differential ι″(τf)−ι′f. For n=0, the two zero-cocycles agree directly by their common glued section.

Own check: the concatenated cocycle expansion, endpoint signs, restrictions and telescoping sum were checked in arbitrary degree. The support computation also checks the identities for generic coboundaries in degrees one through four, with integer coefficients.
""", event="Checked FAC's mixed g^p formulas by expanding the concatenated cocycle identity, including endpoint signs and the n=0 case.")

note("The acyclic-cover comparison and the limiting theorem", 29, [(1034,1051)], ["acyclic","filtered"], r"""
In Proposition 5, the opposite row computation makes ι′ a cohomology isomorphism, while Proposition 4 identifies ι″ with an isomorphism and gives ι″∘σ=ι′. Thus σ=(ι″)⁻¹ι′, with inverse (ι′)⁻¹ι″. For Theorem 1, refine a representative cover by a member Vᵅ of the stated cofinal family that also refines U. The inverse of σ(Vᵅ,U) sends its cohomology class back to Hⁿ(U,F). Moving to a common further member shows independence of this choice, by the refinement composition identities. The two composites with the canonical map to Hⁿ(X,F) fix representatives.

Own check: the explicit composite, inverse and representative-level limiting inverse were checked. These expand the two direct consequences cited in the text.
""", event="Checked sigma=(iota-double-prime)^{-1}iota-prime, its inverse and the cofinal representative inverse in Theorem1.")

note("The probable weakening in the final remark: its exact proof obligation", 29, [(1053,1055)], ["filtered","double"], r"""
The printed author labels the replacement by condition(b′) “probable”. A proof through the preceding double-complex method must control passage from the component limits of local cover cohomology to the limit of their products, and then the total cohomology. This support note does not assign a proved status to that remark.

The relevant exchange map can have a concrete kernel. For integers a,n≥0 take A_{a,n}=Z for n≥a and zero for n<a, with the transition a→a+1 killing just coordinate n=a. Each fixed-n direct limit is zero. Put P_a=∏_{n≥a}Z with the tail-projection transition. Its limit is ∏_{n≥0}Z/⊕_{n≥0}Z: a sequence represents zero exactly when some tail is zero, and two sequences become equal exactly when their difference has finite support. The canonical map
\[
\varinjlim_a P_a\longrightarrow\prod_n\varinjlim_a A_{a,n}=0
\]
therefore kills the nonzero class of the constant-one sequence. These are explicit comparison maps and inverse descriptions of the source quotient. The check proves the obstruction to an unrestricted product/limit exchange; it supplies no example satisfying all the covering data of FAC's remark.

Own check: the quotient presentation, transition maps and nonzero kernel element were checked. Status of the author's probable assertion remains unresolved in this audit; the exact needed comparison is recorded for later work.
""", confidence="high for the exchange-map calculation; FAC's probable assertion unresolved", event="Checked an explicit nonzero kernel for the colim(product)→product(colim) exchange map; recorded the missing comparison in FAC's probable remark without proving or refuting that covering assertion.")

note("The uniform neighborhood in the Hom-stalk comparison", 14, [(413,428)], ["hom","coherence"], r"""
For injectivity, take a finite local generator list mᵢ of F. A local morphism ψ with ψₓ=0 has ψ(mᵢ)ₓ=0 for every i. Each vanishes on a neighborhood, and intersecting these finitely many neighborhoods makes ψ zero on the generators, hence on F. For the inverse map, lift the finitely many values φ(mᵢ(x)) to local sections nᵢ of G. Choose finitely many relation generators rⱼ=(rⱼᵢ) for the mᵢ. Each Σᵢrⱼᵢnᵢ has zero germ at x, so all vanish on one common neighborhood. The rule Σaᵢmᵢ↦Σaᵢnᵢ is then independent of representatives, defines a local sheaf morphism and has stalk φ. Its class depends only on φ by the verified injectivity step.

Own check: the two finite intersections, the relation-quotient construction and both comparison composites were checked. The note expands the word “aussitôt” and the representative-independence step inside the supplied proof, rather than replacing that proof.
""", event="Checked the uniform-neighborhood step and the finite-relation inverse for the Hom-stalk comparison.")

note("Restricting an étalé sheaf to a subspace", 4, [(160,160)], ["sheaf"], r"""
For a subspace Y⊂X, restrict a chart π:V→U to V∩π⁻¹(Y)→U∩Y. The inverse is the original chart inverse restricted to U∩Y, so both maps are continuous for the subspace topologies. Addition, negation and any scalar action restrict to the corresponding fibre products over Y. This checks the asserted induced sheaf for an arbitrary subspace; closedness is used only in the later extension construction.

Own check: the restricted charts and structure maps were checked.
""", event="Checked the induced-sheaf assertion by explicitly restricting chart homeomorphisms and structure maps to the subspace.")

note("The quotient presheaf gives the same quotient sheaf", 7, [(224,224)], ["sheaf","module"], r"""
At x send the germ of a class [s] in Γ(U,F)/Γ(U,G) to s(x) mod Gₓ. Every quotient stalk element is reached by a chart section through a representative in Fₓ. A germ maps to zero exactly when s(x) lies in Gₓ; the subsheaf condition then makes s|W a G-section on a smaller neighborhood, so its quotient class vanishes there. This proves injectivity as well. On local quotient charts the comparison is the identity on represented quotient values, which proves continuity and continuity of the inverse. These explicit maps identify the two constructions stated in no. 7.

Own check: the germ quotient map, its kernel test, local inverse and topology compatibility were checked.
""", event="Checked the associated quotient-presheaf/quotient-sheaf isomorphism on germs and local charts.")

note("Compatible maps of section systems induce sheaf morphisms", 8, [(253,253)], ["sheaf","module"], r"""
The induced stalk map sends [U,s] to [U,φ_U(s)]. If two representatives agree after restriction, the compatibility equation χφ=φψ makes their images agree after the same restriction. Thus the map is well defined, linear over the stalk ring and independent of representatives. On the source chart associated with s, its image is the section associated with φ_U(s); the chart criterion OM13 therefore proves continuity. Its action on a section-system map is exactly the specified germ map.

Own check: the representative equivalence, scalar action and local-chart continuity were checked.
""", event="Checked passage from compatible presheaf maps to stalk maps and the resulting continuous sheaf morphism.")

note("The unit isomorphism for tensoring with the ring sheaf", 10, [(287,290)], ["tensor","module"], r"""
The map F⊗A→F sends f⊗a to fa. Its inverse sends f to f⊗1. Balancedness gives (fa)⊗1=f⊗a, and the other composite sends f to f·1=f. On representing sections these same formulas define continuous sheaf maps. This proves the unit isomorphism written without a separate proof.

Own check: balancing, the two inverse composites and the section formulas were checked.
""", event="Checked the tensor-unit maps f tensor a↦fa and f↦f tensor1 as inverse sheaf maps.")

note("Tensor distributes over the displayed finite sum", 10, [(287,290)], ["tensor","module"], r"""
Send f⊗(g₁,g₂) to (f⊗g₁,f⊗g₂). The inverse sends a pair of tensor sums to the sum of their images under 1⊗ι₁ and 1⊗ι₂. Bilinearity and the identities πᵢιⱼ=δᵢⱼ, Σιᵢπᵢ=1 prove that both composites are identities. The formulas on local sections pass to the associated sheaf charts and give the isomorphism in no. 10.

Own check: the balanced maps and inverse composites were checked.
""", event="Checked finite tensor distributivity using the explicit component map and the two tensor-inclusion maps.")

note("The tensor symmetry in the stated commutative setting", 10, [(292,294)], ["tensor","module"], r"""
Under FAC's commutativity convention at this formula, send f⊗g to g⊗f. The balancing equation is preserved because a acts on either factor with the same commutative scalar convention. Applying the same swap again gives f⊗g. Local section representatives show that the map and its inverse are sheaf morphisms.

Own check: balancing and the double-swap identity were checked in the precise coefficient setting stated by FAC.
""", event="Checked the tensor symmetry map, its balancing equation and its inverse under the stated commutative-ring convention.")

note("The tensor associativity isomorphism", 10, [(292,294)], ["tensor","module"], r"""
The displayed reassociation sends f⊗(g⊗k) to (f⊗g)⊗k. Its inverse removes the same parentheses. Each additive and balancing relation on one side maps to its corresponding relation on the other; checking pure tensors establishes both inverse composites, because they generate the tensor products. The section-level formulas commute with restrictions, yielding the stated sheaf isomorphism.

Own check: the relation checks and two reassociation composites were checked.
""", event="Checked tensor reassociation and its inverse on balanced local representatives.")

note("Left exactness of the sheaf Hom construction", 11, [(313,318)], ["hom","sheaf"], r"""
For 0→G→G′→G″ exact, postcomposition embeds local Hom(F,G) into local Hom(F,G′). A local map u:F→G′ whose composite with G′→G″ is zero takes every germ into the kernel, identified with G. It factors through G by the inverse kernel identification from no. 8. That inverse is a sheaf map on the image, so the factorization is continuous, linear and unique. These local factorizations commute with restriction and give kernel=image after taking germs.

Own check: injection, the kernel factorization and its uniqueness were checked.
""", event="Checked Hom left exactness by the unique factorization of a zero composite through the kernel subsheaf.")

note("Evaluation at one identifies Hom from the ring sheaf", 11, [(318,318)], ["hom","module"], r"""
Evaluate a local A-linear map u:A→G on the unit section: u↦u(1). The inverse sends a section g to a↦ag. Linearity gives u(a)=a·u(1); evaluation of a↦ag returns g. Both constructions commute with restriction, so they induce inverse maps of the associated Hom sheaf and G.

Own check: the two formulas and both composites were checked.
""", event="Checked evaluation-at-one and multiplication-by-a-section as inverse maps for Hom(A,G)=G.")

note("Hom into a finite direct sum", 11, [(320,326)], ["hom","module"], r"""
Send u:F→G₁⊕G₂ to (π₁u,π₂u). The inverse sends (u₁,u₂) to ι₁u₁+ι₂u₂. The projection/inclusion identities give both inverse composites. All maps are defined on local homomorphisms and commute with restriction, so the same equations hold in the Hom sheaves.

Own check: the four component maps and inverse identities were checked.
""", event="Checked the Hom-to-finite-sum isomorphism via projections and the sum of inclusions.")

note("Hom from a finite direct sum", 11, [(320,326)], ["hom","module"], r"""
Send u:F₁⊕F₂→G to (uι₁,uι₂). The inverse sends (u₁,u₂) to the map (f₁,f₂)↦u₁(f₁)+u₂(f₂). Additivity and the two coordinate inclusions give both inverse composites. These formulas commute with restrictions and therefore induce the displayed Hom-sheaf isomorphism.

Own check: restriction to the summands and reassembly by addition were checked.
""", event="Checked the Hom-from-finite-sum isomorphism by restriction to summands and additive reassembly.")

note("Global scalar sections act on cohomology", 23, [(675,675)], ["module","cech"], r"""
A global scalar a∈Γ(X,A) acts on a cochain component by (af)_s=a|Uₛ·f_s. Restriction of a agrees on every smaller intersection, so d(af)=a·df and refinement also commutes with the action. The module laws hold componentwise; boundaries and cocycles are stable. Passing to cohomology and the filtered limit therefore gives the stated Γ(X,A)-module structure, with unit acting identically.

Own check: compatibility with differential, refinements and the module equations was checked.
""", event="Checked the global-scalar action on cochain components and its descent through differential, refinements and the limit.")

note("Positive cohomology can depend on the covering", 20, [(575,575)], ["cech","acyclic"], r"""
Take the constant integer sheaf on the circle. The one-member cover {X} has alternating cochains zero in every positive degree, so its H¹ is zero. Cover the circle instead by two connected open arcs whose intersection has two connected components. The alternating complex in degrees zero and one is Z²→Z², (a,b)↦(b−a,b−a), with no degree-two terms. Hence H¹=Z²/diagonal(Z). The map [(u,v)]↦u−v identifies it with Z; the inverse sends k to [(k,0)]. The alternating/full comparison OM35 transports these computations to FAC's full cochain complex.

Own check: the two cover complexes, the differential and the explicit quotient isomorphism were checked, giving the witness behind the parenthetical assertion.
""", event="Checked a circle-cover example with H1=0 for the one-set cover and H1=Z for two arcs, via an explicit quotient map.")

note("The annihilator sheaf as a kernel", 15, [(464,466)], ["coherence","hom"], r"""
The local sheaf map A→Hom_A(F,F) sends a to the endomorphism m↦am. The Hom-stalk comparison in no. 14 identifies its stalk kernel with the ideal of a annihilating every element of Fₓ. The endomorphism sheaf is coherent by no. 14, Proposition 6, and A is coherent by the standing assumption in no. 15; the kernel theorem then gives coherence of the annihilator. The coefficient-to-endomorphism map is the explicit map needed to apply those results.

Own check: the scalar map, its exact stalk kernel and the named kernel-theorem application were checked. The already supplied coherence propositions are used with their stated hypotheses.
""", event="Checked the scalar-to-endomorphism map and its stalk kernel giving the coherent annihilator sheaf.")

note("The transporter equals the annihilator of the quotient", 15, [(468,468)], ["coherence","module"], r"""
For the coherent inclusion F⊂G, multiplication by a takes Gₓ into Fₓ exactly when the induced multiplication map on Gₓ/Fₓ is zero. Both ideals therefore consist of the same a, and the identity coefficient map gives inverse inclusions between the transporter and Ann(G/F). The quotient is coherent by the kernel/cokernel result, and OM71 applies to its annihilator. These maps justify the one-line generalization in FAC.

Own check: the quotient multiplication map and the identity comparison of the two ideals were checked.
""", event="Checked the transporter/quotient-annihilator identification through the induced multiplication map on G/F.")

note("The relation sheaf of a coherent module is coherent", 15, [(460,462)], ["coherence","module"], r"""
For the finite family sᵢ in the statement, its relation sheaf is the kernel of Aᵖ→F, (aᵢ)↦Σaᵢsᵢ. It is finite type by the defining coherence condition on F and is a subsheaf of Aᵖ. The stated coherent-ring hypothesis makes Aᵖ coherent. The inclusion and the identity comparison of relation kernels from OM20 then give coherence of this relation sheaf, precisely the application compressed into the corollary.

Own check: the coefficient map, its kernel inclusion and the finite-type-submodule argument were checked.
""", event="Checked the coherent relation-sheaf corollary via the explicit coefficient kernel inside A^p.")

note("Alternating cochains form a subgroup", 18, [(504,510)], ["cech","module"], r"""
For two alternating cochains f and g, their sum is zero on repeated-index tuples, and (f+g)_{σs}=εσf_s+εσg_s=εσ(f+g)_s. Negation obeys the same equations and the zero cochain obeys both defining conditions. Thus the componentwise addition and negation of the product cochain group restrict to the stated subset, with inclusion the identity on all components. This checks the subgroup assertion following the definition.

Own check: closure under addition, negation and zero was checked on each component.
""", event="Checked the alternating-cochain subgroup assertion componentwise under addition, negation and zero.")


# Exact candidate associations correct mechanically located span boundaries.
# A range supplied in note() remains useful for adjacent unflagged assertions;
# the candidate spans are separately recorded rather than silently rewritten.
CANDIDATE_MAP = {
 1:[7],2:[9],3:[12],4:[19],5:[21],6:[23],7:[24],8:[25,27],9:[32],
 10:[33],11:[34,35],12:[36],13:[37],14:[40],15:[43],16:[45,46],
 17:[47],18:[48],19:[49],20:[50],21:[54],22:[56,57],23:[64],24:[65],
 25:[66],26:[70],27:[72],28:[75],29:[76,77,78],30:[],31:[31],
 32:[84],33:[85,86],34:[88],35:[89,90],36:[91,92,93],37:[94,95],
 38:[96,97],39:[98],40:[99],41:[100],42:[101],43:[103,104],
 44:[106],45:[107],46:[109],47:[110,111,112],48:[118],49:[123],
 50:[124,125],51:[126],52:[127],53:[129],54:[132,133],55:[134,137],56:[138],57:[60,61]
}

SPECIFIC = {
1:r"non.?separ|non.?sépar|germ",2:r"stalk|germe|homéomorphisme|étalé",3:r"presheaf|préfaisceau|sheafification",
4:r"sections?|germ",5:r"germs?\s+of\s+functions|germes?\s+de\s+fonctions",6:r"recollement|gluing|cocycle",
7:r"recollement|gluing|transition",8:r"extension\s+by\s+zero|prolongement|sous.espace\s+fermé",
9:r"integer|entier|abelian|abélien",10:r"subsheaf|sous.faisceau",11:r"quotient\s+sheaf|faisceau\s+quotient|local\s+lift",
12:r"exponential|exponentielle|circle|cercle",13:r"étalé|continuity|continuité|local\s+sections",
14:r"direct\s+sum|somme\s+directe|fibre\s+product",15:r"tensor|tensoriel|filtered|filtrant",
16:r"right\s+exact|exact.{0,8}droite|tensor",17:r"Hom|stalk|germe",18:r"Hom|precomposition|postcomposition",
19:r"finite\s+presentation|présentation\s+finie|relation",20:r"relations?|subsheaf|sous.faisceau",
21:r"generators?|générateurs?|extension",22:r"kernels?|cokernel|noyau|conoyau|intersection",
23:r"unit\s+section|section\s+unité|coherent\s+ring",24:r"Oka|holomorphic|holomorphe",
25:r"local\s+ring|anneau.{0,5}loca|cohérent",26:r"finite\s+free|libre|submodule|sous.module",
27:r"change\s+of\s+rings|changement\s+d.anneaux|quotient",28:r"extension\s+by\s+zero|prolongement|finite\s+type",
29:r"extension\s+by\s+zero|prolongement|cohérence",30:r"constant\s+sheaf|faisceau\s+constant",
31:r"ring\s+sheaf|faisceau.{0,5}anneaux|scalar|scalaire",32:r"simplicial|transpose|transpos",
33:r"coboundary|boundary|cobord|bord",34:r"alternating|alterné|cochain",35:r"projector|projecteur|cone|cône|homotop",
36:r"prism|prisme|refinement|raffinement",37:r"cofinal|cofinale|refinement|raffinement",
38:r"additive|additif|direct\s+sum|somme\s+directe",39:r"cochain|cochaîne|liftable|relèv",
40:r"connecting\s+homomorphism|homomorphisme\s+de\s+connexion|cobord",41:r"refinement|raffinement|liftable|relèv",
42:r"filtered|filtrant|colimit|limite\s+inductive",43:r"degree.zero|degré\s+zéro|lifting|relèvement",
44:r"paracompact|cochain|cochaîne|lifting|relèvement",45:r"paracompact|shrinking|rétrécissement|locally\s+finite",
46:r"algebraic\s+variet|variété.{0,3}algébrique|exact\s+sequence",47:r"closed\s+subspace|sous.espace\s+fermé|extension\s+by\s+zero",
48:r"double\s+complex|complexe\s+double|first.quadrant",49:r"anticommut|double\s+complex|complexe\s+double",
50:r"products?|produits?|row\s+cohomology",51:r"augmentation|double\s+complex|complexe\s+double",
52:r"acyclic|acyclique|double\s+complex",53:r"contracting|contraction|acyclic|acyclique",
54:r"mixed\s+cochain|homotopy|homotopie|prism",55:r"acyclic\s+cover|recouvrement.{0,12}acyclique|cofinal",
56:r"colimit|filtered|products?|produits?|limite\s+inductive",57:r"finite\s+presentation|présentation\s+finie|Hom",
58:r"subspace|sous.espace|restriction|étalé",59:r"quotient|presheaf|préfaisceau",60:r"presheaf|préfaisceau|morphism|morphisme",
61:r"tensor\s+unit|unité\s+tensorielle|tensor",62:r"distributiv|tensor|direct\s+sum",63:r"symmetr|symétri|tensor",
64:r"associativ|tensor",65:r"left\s+exact|exact.{0,8}gauche|Hom",66:r"evaluation|évaluation|Hom",
67:r"Hom|direct\s+sum|somme\s+directe",68:r"Hom|direct\s+sum|somme\s+directe",
69:r"scalar|scalaire|cohomology|cohomologie",70:r"circle|cercle|covering|recouvrement",
71:r"annihilator|annulateur",72:r"transporter|transporteur|annihilator|annulateur",73:r"relations?|coherent|cohérent",
74:r"alternating|alterné|cochain|cochaîne"
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    raw = (ROOT / SOURCE).read_bytes()
    expected = "c98dabf53ba458e4c0bb425cd1ac24c6f4be2e59fd47c94a1b2a2c2c1f1a60d1"
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("French source differs from the frozen final snapshot; recheck source locators")
    lines = raw.decode("utf-8").splitlines(keepends=True)
    current_page = None
    line_pages = {}
    for line_number, line in enumerate(lines, 1):
        marker = re.search(r"^%{5,}.*printed p\. (\d+)", line)
        if marker:
            current_page = int(marker[1])
        line_pages[line_number] = current_page
    inventory = json.loads((ROOT / "run_20261128/mechanical/omitted_proofs_current_03/inventory.json").read_text())
    candidates = {int(item["candidate_id"].rsplit("-",1)[1]):item for item in inventory["candidates"]}
    spec = importlib.util.spec_from_file_location("fac_context_notes_i", ROOT / "scripts/run_20261128/notes_support/context_search.py")
    context = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(context)
    corpus, data, data_line = context.records()
    searches = {}
    for group, patterns in SEARCH.items():
        for index, pattern in enumerate(patterns, 1):
            key = f"I-{group}-{index}"
            regex = re.compile(pattern, re.IGNORECASE)
            matches = []
            for record in corpus:
                found = list(regex.finditer(record["text"]))
                if found:
                    matches.append(dict(record, matched_strings=[m[0] for m in found]))
            searches[key] = dict(query_id=key, regex=pattern, flags="IGNORECASE; shared corpus records", hits=matches)
    if set(SPECIFIC)!=set(range(1,len(NOTES)+1)):
        raise ValueError("every note needs its own specific object/word query")
    for number,pattern in SPECIFIC.items():
        key=f"I-item-{number:02d}"
        regex=re.compile(pattern,re.IGNORECASE)
        matches=[]
        for record in corpus:
            found=list(regex.finditer(record["text"]))
            if found:
                matches.append(dict(record,matched_strings=[m[0] for m in found]))
        searches[key]=dict(query_id=key,regex=pattern,flags="IGNORECASE; shared corpus records",hits=matches)
    utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines_out = ["# Chapter I — omitted and abbreviated proof steps", "",
                 f"Prepared: {utc}. Author: {WHO}.", "",
                 "Scope: FAC nos. 1–29, printed pages 199–222, read from the final corrected French source after the principal reviewer's page and PDF work. These are proof-note proposals; scan authority remains with the principal reviewer. No source or main ledger is altered.", "",
                 f"Source: `{SOURCE}`, SHA-256 `{expected}`. The notes below retain exact source-span hashes and individual programme searches. The broad lexical source is `run_20261128/mechanical/omitted_proofs_current_03/inventory.json`; it preserves the same candidate IDs and exact paragraph bytes as snapshot02 and recognizes the split-macro ChapterII heading. Every Chapter I candidate is accounted for in `CHAPTER_I_CANDIDATE_SCREENING.tsv`.", "",
                 "The context searches cover only the two supplied programme files, using the shared visible-text and DATA-scalar corpus. Each hit is a historical programme lead. The source README says that no notes directory was supplied and no FAC-derived Stacks folder was supplied; unavailable note bodies are not claimed to have been searched. Search metadata and all hit locators are retained in `CHAPTER_I_CONTEXT_SEARCH.json`.", "",
                 "An item marked targeted proof check supplies the concrete calculation below. Named dependencies that are carried as background receive that separate status. In particular, Oka coherence and paracompact shrinking are not credited as independent re-proofs; the probable assertion at the end of no. 29 stays unresolved.", "",
                 f"Number of items: **{len(NOTES)}**. Proposed events are in `CHAPTER_I_CHECK_EVENTS_PROPOSED.tsv`.", ""]
    events, inclusion = [], {}
    intro_end=len(lines_out)
    rendered_blocks=[]
    for number, item in enumerate(NOTES, 1):
        block_start=len(lines_out)
        selected = [candidates[n] for n in CANDIDATE_MAP.get(number, [])]
        item["candidate_ids"] = [entry["candidate_id"] for entry in selected]
        # Use the explicitly associated exact paragraphs as the primary source
        # loci; retain authored wider ranges as supplementary context only.
        spans = [(entry["source_first_line"],entry["source_last_line"]) for entry in selected]
        if number in {2,8,19,20,23,28,29,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57}:
            spans.extend(item["source_spans"])
        spans = sorted(set(spans))
        if not spans:
            spans = item["source_spans"]
        item["exact_loci"] = []
        for first,last in spans:
            excerpt = "".join(lines[first-1:last])
            item["exact_loci"].append(dict(first_line=first,last_line=last,
                 pages=sorted({line_pages[n] for n in range(first,last+1) if line_pages[n] is not None}),
                 sha256=hashlib.sha256(excerpt.encode("utf-8")).hexdigest(), exact_tex=excerpt))
        pages = sorted({p for locus in item["exact_loci"] for p in locus["pages"]})
        for entry in selected:
            inclusion.setdefault(entry["candidate_id"], []).append(item["id"])
        query_ids = [f"I-item-{number:02d}"]+[f"I-{group}-{index}" for group in item["search_groups"] for index in range(1,len(SEARCH[group])+1)]
        item["query_ids"] = query_ids
        lines_out.extend([f"## {item['id']} — {item['title']}", "",
             f"**FAC locator:** printed page(s) {', '.join(map(str,pages))}; no. {item['section']}. " +
             "; ".join(f"`{SOURCE}` lines {loc['first_line']}–{loc['last_line']} (SHA-256 `{loc['sha256']}`)" for loc in item["exact_loci"]) + ".", "",
             "**Inventory IDs:** " + (", ".join(item["candidate_ids"]) or "added from adjacent source reading") + ".", "",
             item["body"], "", f"**Check status:** {item['event_type']}. **Confidence:** {item['confidence']}.", "",
             "**Per-item programme search:**"])
        for key in query_ids:
            search=searches[key]
            lines_out.extend(["", f"- `{key}`: `{search['regex']}` — {len(search['hits'])} matching corpus records."])
            for hit in search["hits"][:3]:
                locator = f"`{hit['file']}` line {hit['line']}" + (f", `{hit['locator']}`" if hit["locator"] else "")
                excerpt=hit["text"][:220].replace("\n"," ")
                lines_out.append(f"  - {locator}: {excerpt}")
        lines_out.extend(["", "**Relation to the supplied materials:** these searches locate the named objects or record their absence in the supplied programme. This note adds the concrete FAC proof calculation or proof requirement stated above. No matched catalogue title or run summary is used as a proof of the FAC assertion; every full hit and exact locator is in the search record.", ""])
        events.append(dict(statement_id=item["id"],date=utc,who=WHO,type=item["event_type"],outcome=item["event"]+f" See run_20261128/notes_support/OMITTED_CHAPTER_I.md, {item['id']}"))
        rendered_blocks.append((item["section"],min(loc["first_line"] for loc in item["exact_loci"]),lines_out[block_start:]))
    lines_out=lines_out[:intro_end]+[line for _,_,block in sorted(rendered_blocks,key=lambda value:(value[0],value[1])) for line in block]
    chain_path=OUT/"CHAPTER_I_CHAIN_CHECKS.json"
    if chain_path.exists():
        chain=json.loads(chain_path.read_text())
        if chain["failures"]:
            raise ValueError("chain calculation has failures")
        for suffix in ("33","35","36","54"):
            events.append(dict(statement_id="FAC-NOTE-I-OM"+suffix,date=chain["utc"],who=WHO,
                  type="computation or formal certificate",outcome="Exact finite integer-chain support check; full tuple/degree scope and counts in run_20261128/notes_support/CHAPTER_I_CHAIN_CHECKS.json. Total7092 identity checks, zero failures; general proof is separately written in the note."))
    events.append(dict(statement_id="FAC-NOTE-I-OM45-SHRINKING",date=utc,who=WHO,type="carried as background without fault found",outcome="Used the paracompact same-index shrinking assertion in FACno25p218line817; its required closure inclusions are stated in OM45, with no independent proof credit for the general shrinking theorem."))
    # Exclusions retain their exact source hashes; no candidate bytes are lost.
    exclusions = {
        6:"Definition of a sheaf; its axioms are stated rather than abbreviated proof claims.",
        8:"Definition of a section and its operations; the local chart consequences are covered by OM02.",
        10:"The word verifying belongs to the assumed transition identity in the setup.",
        11:"Definition of the topology; its omitted verification is covered by OM03.",
        13:"Proposition statement whose following proof is supplied in the source.",
        14:"Intermediate proof hypothesis, with the next displayed calculation supplied.",
        15:"The kernel argument is written out in this paragraph.",
        16:"Proposition statement with its subsequent supplied proof.",
        17:"Footnote defining injective, surjective and bijective maps.",
        18:"The gluing proof is written out in this paragraph.",
        20:"Consequence of the preceding explicit canonical-system comparison; covered by OM04.",
        22:"Announcement of the gluing proposition, whose abbreviated parts are OM06–OM07.",
        26:"Announcement of the following extension construction, covered by OM08.",
        28:"Terminology and notation for extension by zero.",
        29:"Introduction of analogous algebraic definitions; the operative constructions are OM09 and OM31.",
        30:"Continuation of the preceding definition discussion.",
        38:"The kernel/image argument is written out with local sections.",
        39:"Definitions of kernel, image, cokernel and exactness, followed by the named Proposition7 application.",
        41:"Definition of the tensor-product fibres and a bibliographic locator.",
        42:"The tensor sheaf uniqueness argument is written out.",
        44:"The coefficient-module deduction is stated with its required ring choice.",
        51:"This branch of the coherent-extension proof is written out.",
        52:"This branch introduces generators and the displayed relation calculation that follows.",
        53:"The relation-image calculation completing that branch is written out.",
        55:"The remaining relation-generator argument is written out.",
        58:"Announcement of the next tensor/Hom results.",
        59:"Introduction to the Hom-stalk proof that follows.",
        60:"The Hom-stalk injectivity argument and start of surjectivity are supplied.",
        61:"The local formula completing the Hom-stalk surjectivity argument is supplied.",
        62:"Setup of the finite-presentation proof of Hom coherence.",
        63:"The kernel calculation proving Hom coherence is supplied.",
        67:"Introduction to the following propositions.",
        68:"Finite-presentation characterization with the proof in the next paragraph.",
        69:"The two directions of that characterization are explicitly reduced to named propositions.",
        71:"Theorem statement; the explicit coefficient comparison is covered in OM27.",
        73:"Definitions and cross-reference for closed extension; omitted proof steps are OM28–OM29.",
        74:"Proposition10 statement; its abbreviated proof is OM28.",
        79:"Definition of the ordered simplex chain groups.",
        80:"Notation for the vertex set of a simplex.",
        81:"Introduction to the support condition in a definition.",
        82:"The defining support condition on a simplicial operation.",
        83:"Continuation of the cochain degree setup.",
        87:"The H0-to-global-sections gluing proof is supplied explicitly.",
        102:"Announcement of the subsequent lifting lemma and its proof.",
        105:"Definition of paracompactness and statement of the later proposition.",
        108:"The nonempty-intersection lift verification is written out; its neighborhood step is OM45.",
        113:"Definition of a double complex with a bibliographic locator.",
        114:"Bigrading setup in that definition.",
        115:"The total square-zero identity follows by the three displayed defining relations; the cover-specific signs are OM49.",
        116:"Definition of the two edge complexes; their operative subcomplex check is OM48.",
        117:"Bibliographic attribution of the proof that is reproduced immediately afterward.",
        119:"The finite diagonal filtration proof is written out.",
        120:"Definitions of the induced covers.",
        121:"Definition of double-cover cochains as a product.",
        122:"Reindexing of the defining product, with component maps stated.",
        128:"Announcement of the following lemma.",
        130:"The lemma application is supplied explicitly; its maps are covered in OM52–OM54.",
        131:"Setup of the mixed cochain comparison whose calculation is OM54.",
        135:"Theorem statement; its limiting inverse is OM55.",
        136:"Vanishing hypothesis of the theorem, rather than an asserted omitted proof.",
        139:"Bibliographic analogy with Leray; external comparison is assigned to the principal reviewer."
    }
    screening=[]
    for entry in inventory["candidates"]:
        section=entry["section_locator"]["section"]
        if section is None or not 1<=section<=29:
            continue
        number=int(entry["candidate_id"].rsplit("-",1)[1])
        linked=inclusion.get(entry["candidate_id"],[])
        reason="Concrete omitted/abbreviated step covered by the listed item(s)." if linked else exclusions.get(number)
        if reason is None:
            raise ValueError(f"candidate lacks an explicit semantic screening account: {number}")
        screening.append(dict(candidate_id=entry["candidate_id"],printed_pages=";".join(map(str,entry["printed_pages"])),section=section,
             first_line=entry["source_first_line"],last_line=entry["source_last_line"],sha256=entry["paragraph_sha256"],
             status="covered by proof note" if linked else "excluded as separate omitted-proof item",note_ids=";".join(linked),reason=reason))
    if (ROOT/SOURCE).read_bytes()!=raw:
        raise ValueError("French source changed during notes capture")
    with (OUT/"CHAPTER_I_CHECK_EVENTS_PROPOSED.tsv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=["statement_id","date","who","type","outcome"],delimiter="\t",lineterminator="\n")
        writer.writeheader();writer.writerows(events)
    with (OUT/"CHAPTER_I_CANDIDATE_SCREENING.tsv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(screening[0]),delimiter="\t",lineterminator="\n")
        writer.writeheader();writer.writerows(screening)
    section_rows=[]
    for number in range(1,30):
        rows=[r for r in screening if r["section"]==number]
        linked=[n["id"] for n in NOTES if n["section"]==number]
        section_rows.append(dict(section=number,candidate_paragraphs=len(rows),covered_candidate_paragraphs=sum(bool(r["note_ids"]) for r in rows),excluded_candidate_paragraphs=sum(not r["note_ids"] for r in rows),note_count=len(linked),note_ids=";".join(linked),scope="Full numbered-section source consulted, including zero-hit blocks; definitions and supplied arguments receive no separate omitted-proof item."))
    with (OUT/"CHAPTER_I_SECTION_COVERAGE.tsv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(section_rows[0]),delimiter="\t",lineterminator="\n")
        writer.writeheader();writer.writerows(section_rows)
    (OUT/"CHAPTER_I_CONTEXT_SEARCH.json").write_text(json.dumps(dict(utc=utc,scope="Per-note searches of shared supplied-programme corpus",queries=searches,note_queries={n["id"]:n["query_ids"] for n in NOTES}),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (OUT/"CHAPTER_I_NOTE_LOCATORS.json").write_text(json.dumps(dict(utc=utc,source=SOURCE,source_sha256=expected,notes=NOTES),ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (OUT/"OMITTED_CHAPTER_I.md").write_text("\n".join(lines_out)+"\n",encoding="utf-8")
    print(json.dumps(dict(utc=utc,notes=len(NOTES),candidate_paragraphs=len(screening),covered=sum(bool(x["note_ids"]) for x in screening),excluded=sum(not x["note_ids"] for x in screening),source_sha256=expected)))


if __name__=="__main__":
    main()

