"""Assemble attributed, reader-reviewable proposals from frozen ledger evidence.

No scan, source, ledger, top report or editorial verdict is changed.
"""
import argparse
import collections
import csv
import hashlib
import importlib.util
import json
import re
from datetime import datetime, timezone
from pathlib import Path

B = "b_same_content_explicit_map"
A = "a_actual_mathematical_change"
C = "c_uncertain"

FAMILIES = {
"layout": (B, "Relocation or display typography preserves the represented mathematical data.", r"Pair the kth formula/object/map occurrence in the old presentation with the kth occurrence in the new presentation, retaining its label and arguments. On each displayed group, module or set E use id_E(e)=e; for every displayed arrow f:E→F, id_F∘f=f=f∘id_E. Thus the two presentations have the same ordered diagram and the same equations. The item records its exact token changes; delimiter, alignment, size and prose-placement commands only are covered by this witness."),
"footnote_place": (B, "The author's same numbered note is moved into an actual footnote.", r"Represent the author note by (n,N), where n is its displayed number and N is its exact text/formula sequence. The map (n,N) in body placement ↦ (n,N) in footnote placement and its reverse retain n and every token of N. Each mathematical object or arrow mentioned in N is carried by its identity map. This asserts identity of the numbered note, not equality of page coordinates."),
"editorial_remove": (B, "An editorial explanation is removed while the recorded author formula is retained.", r"Write the local annotated presentation as (D,N), where D is the author passage and N is the exact editorial text in this row. The projection p_N:(D,N)↦D and insertion i_N:D↦(D,N) are inverse on the fixed-N presentation: p_N i_N=id_D and i_N p_N(D,N)=(D,N). On every author object/map in D they act identically. The row's evidence explicitly locates the removed text outside the author text. The truth or historical accuracy of N is not inferred from this presentation map; the retained event history may supersede it."),
"comment": (B, "The change is confined to a nonprinting source comment or retained running-head record.", r"Let P discard TeX comment text and separately tagged running-head furniture while retaining the author body. The recorded edit has P(old body)=P(new body); the comparison on the resulting body is the identity token-by-token, and on each mathematical object E it is id_E. The original and replacement comments remain in the exact row and event history, so this body projection does not discard their documentary differences."),
"punctuation": (B, "Sentence punctuation or connective placement leaves the displayed relation unchanged.", r"Remove only the explicitly changed sentence separator identified in the item; the retained mathematical expression and its arguments are identical. For an equation a=b the comparison is (a,b)↦(a,b) on the diagonal relation; for an arrow f it is f↦f. A comma or semicolon at the formula boundary changes its attachment to the prose, not this relation. Internal tuple/index punctuation requires the separate localized witness and is not covered by this family."),
"grammar": (B, "A prose agreement or accent repair retains the same subject and mathematical predicate.", r"The evidence identifies the unchanged mathematical subject u and predicate P(u). The comparison sends u↦u and the assertion P(u)↦P(u); a tuple (f_i) is sent componentwise to the same (f_i), and its relation-sheaf membership is unchanged. The changed grammatical ending, accent, or continuation conjunction is outside the formula. Exact words and the recorded subject are retained per item."),
"multiplication": (B, "Juxtaposition, centered dot and low dot encode the same recorded multiplication/action.", r"Use the action μ:R×M→M, μ(a,m)=am, already used by the displayed FAC formula. The three written presentations a m, a·m and a.m evaluate to μ(a,m). The comparison fixes the ordered pair (a,m) and its value. For an ideal/submodule product IM, both presentations comprise the same finite sums Σ a_i m_i with a_i∈I and m_i∈M; the map Σ a_i m_i↦Σ a_i m_i and its reverse respect every relation. For each indexed product term in the exact row, the same indices and factors are retained."),
"sum_index": (B, "The same indexed family is written with explicit, repeated or implicit bounds.", r"Let I be the index set of the already named FAC family in this item. The two sum/product presentations both use (v_i)_{i∈I}; the comparison is i↦i on I and v_i↦v_i on each component. In the common finite case, the bounds i=1,…,n and the typeset lower i=1 / upper i=n both give I={1,…,n}; adding the repeated bound letter does not add a summand. The induced map of direct sums/products is (v_i)_i↦(v_i)_i, with itself as inverse. An omitted bound is treated this way only for the exact fixed family recorded in the item; no new index range is assumed."),
"direct_limit": (B, "The same direct-system quotient is presented by a different limit symbol or name.", r"For the fixed diagram (M_i,u_{ji}), both presentations use classes [i,m] with [i,m]=[j,n] when their images agree at a common later stage. The comparison [i,m]↦[i,m] is well-defined by the identical transition maps, has itself as inverse, and commutes with each structure map m↦[i,m]. For cochain/cohomology systems these structure maps are the recorded restrictions or degree transitions. The spelling lim/varinjlim and the historical direct/inductive wording do not change this map."),
"assignment_arrow": (B, "The same element assignment is printed with the author's ordinary arrow.", r"The exact row supplies an argument a and the same value f(a) on both sides of the glyph edit. The comparison between the represented functions is f↦f, and for each argument a the equation id(f(a))=f(id(a)) holds. This applies to the recorded assignment in the item; it does not identify all uses of morphism arrows with element-assignment syntax."),
"labelled_arrow": (B, "The label and endpoints of a homomorphism are retained while its arrow is shortened.", r"The old xrightarrow{f} and new overset{f}{to} carry the same label f:A→B. The comparison is the square with vertical maps id_A and id_B; it commutes since id_B f=f id_A. For a sequence or diagram use this square for every unchanged labelled arrow, giving the componentwise identity diagram map and its inverse."),
"set_difference": (B, "The two set-difference symbols use the same membership predicate.", r"For the exact sets U,V in the row, both U\V and U−V denote {x∈U:x∉V} in the recorded FAC set expression. The map x↦x is defined on precisely that predicate, and is its own inverse. Images, restrictions and zero loci in that ambient set therefore receive the same point map. This witness is for set difference at these locators, not for subtraction in a group."),
"fraction": (B, "Stacked and slash fractions denote the same recorded localization or quotient class.", r"For a localization term a/s, the comparison sends the old representative class [(a,s)] to the identical class [(a,s)] in the new notation. A relation t(sa'−s'a)=0 is unchanged, so the map is well-defined and invertible. Module fractions use t(s m'−s' m)=0 in the same way. For M/N, send the old coset m+N to the same coset m+N. Products and sums use their fixed operations: (a/s)(m/t)=am/(st), and m/s+n/t=(tm+sn)/(st). The exact denominator span follows the recorded FAC formula; ambiguous regrouping is assigned a separate item for root review."),
"prose_formula": (B, "A formula or qualifier is moved between prose and display with the same predicates and maps.", r"Represent the local statement by its ordered list of equations/maps and its displayed parameter conditions. The comparison fixes each parameter, each ordered pair in a relation, and each value of every map. Thus 'f from A into B' and f:A→B both supply the same triple (A,B,f); 'u is zero' and u=0 supply (u,0); and the written qualifier Q on a formula P retains the same pair (Q,P). The item gives the exact localized interpretation; no omitted hypothesis is supplied by this family."),
"functor": (B, "An object assignment is restated as a functor of the same argument.", r"For M↦A(M) versus 'A(M) as a functor of M', the comparison is id_{A(M)} at each M; on a module map u it sends each local tensor a⊗m to a⊗u(m), exactly as before. For the dual M↦M*, use id_{M*}, and on u:M→N the same map u*:N*→M*, φ↦φ∘u. For the named Hom/Ext functors the same previously defined induced morphisms are retained; the formula-to-prose edit does not define a new action on arrows. The applicable functor is identified in the exact row."),
"implicit_family": (B, "An explicitly displayed index or family label is suppressed after that family is fixed.", r"The row's evidence fixes the family and its ambient space. Send the old component indexed by i to the component with that same i in the unindexed presentation, and assemble componentwise. For a cover, (i,x)↦(i,x) preserves every open set and restriction. For a union/intersection, the identity on x preserves respectively ∃i(x∈U_i) and ∀i(x∈U_i). For a product/direct sum, the map (m_i)↦(m_i) preserves all projections/inclusions. This is the explicit map for the already fixed family, not an assertion about an unspecified index set."),
"sup_family": (B, "The supremum operator is relocated over the same indexed numerical family.", r"The family map is i↦i and n_i↦n_i (or x↦x and dim(M_x)↦dim(M_x)). Thus its set of upper bounds {b:∀i,n_i≤b} is identical in the two presentations, and the least upper bound is carried to itself. Moving the index from Sup to the following family expression keeps that family and this upper-bound predicate."),
"cover_rename": (B, "A covering letter is repaired while its indexed open sets and charts are identical.", r"The comparison sends the named family (V_i)_{i∈I} to itself, with id_I on indices and id_{V_i} on each open set. On the disjoint union of charts it is (i,x)↦(i,x); every inclusion and chart map commutes with it. The wrong letter B and restored letter V therefore label the same recorded covering data. The literal letter change remains flagged for root review."),
"kernel_rename": (B, "The kernel ideal receives its corrected letter; its elements and inclusion are fixed.", r"Both recorded names refer to ker(ε_x:O_x→O_{x,V}). Send a germ f in this kernel to that identical germ f. The map preserves addition and multiplication by O_x, has itself as inverse, and commutes with the inclusion into O_x and with ε_x. This witness identifies the two names for this kernel only; it makes no unsupported identification with a homogeneous polynomial ideal elsewhere."),
"stalk_notation": (B, "The same specified stalk or restriction map receives its recorded notation.", r"At the fixed point x, the restriction map is ε_x:[f]_x↦[f|_Y]_x. Its abbreviated and indexed names act identically on every germ, and the identity on each kernel germ commutes with the inclusions. For O_{x,X}, the punctuation notation is identified by id:[f]_x↦[f]_x in the same local ring and its displayed inclusion into K(X). The recorded history, including the withdrawn epsilon-subscript removal, remains explicit; this semantic comparison does not confirm a superseded scan reading."),
"singleton": (B, "The point abbreviation U=x denotes the explicitly defined singleton localization.", r"Use the displayed convention M_x=M_{\{x\}}. The map x↦{x} identifies the point label with its singleton, and the module comparison is [m/s]↦[m/s] with the same denominators s(x)≠0; this has itself as inverse. No equality of a point and a singleton as arbitrary sets is asserted."),
"bigrading": (B, "The redundant bound is removed inside the same ambient bigrading.", r"The ambient K is ⊕_{p,q≥0}K^{p,q}. Both forms of K_h select exactly the pairs (p,q) with q≥h from that ambient set. The map Σ x_{p,q}↦Σ x_{p,q}, with id on every summand K^{p,q}, has itself as inverse and commutes with every summand inclusion. This is the explicit justification for the recorded withdrawal of C0011; earlier contrary explanations are retained in history."),
"hypothesis_r": (A, "The top-degree statement is restricted to r≥1.", r"The old scope includes r=0 and the new scope is the inclusion {r∈Z:r≥1}↪{r∈Z:r≥0}. The recorded r=0,k=1,n=0 computation has C^0=S_1=K t_0 and no incoming differential, hence H^0_1(S)=K t_0, while the stated positive-beta quotient/basis gives zero. For the limit/projective-space occurrences, c t_0^{k+n}↦c identifies the degree-zero limit with K at every n; at n=0 the printed binomial value is zero. These explicit maps prove a substantive scope change, independently of the already recorded scan verdict."),
"hypothesis_p": (A, "The bijectivity assertion is restricted to positive-dimensional V.", r"The new scope p≥1 is included in the old scope p≥0. In the recorded test V={[1:0]}⊂P^1, S(V)=K[t_0] and degree n=−1 has S(V)_{−1}=0 while Γ(V,O_V(−1))≅K. The map α_{−1}:0→K sends 0 to0 and omits1. Thus this added range restriction changes the assertion's domain; it is not a presentation identity."),
"dual_base": (A, "S-linear Hom is replaced by graded K-linear Hom.", r"Restriction of scalars embeds Hom_S(M,K) into Hom_K(M,K), and its image consists of functionals annihilating S_+M. For M=S, the coefficient functional δ_{t_0} has δ(t_0·1)=1 but t_0δ(1)=0, so it lies in the K-linear space outside that image. Restriction to M_{−n} and extension by zero on all other degrees are inverse maps between degree-n graded K-linear Hom and Hom_K(M_{−n},K). This exhibits the genuine object change and the corrected graded dual construction."),
"cochain_member": (A, "The membership subject changes from one coordinate to the whole cochain.", r"For C=⊕_J M_{n+k(q+1)}, evaluation π_J:C→M_{n+k(q+1)} and insertion ι_J into the Jth slot satisfy π_Jι_J=id and Σ_Jι_Jπ_J=id_C. At r=1,q=0,k=1,n=0,M=S, C=S_1⊕S_1, π_0(a,b)=a and ι_0(a)=(a,0); ι_0π_0(t_0,t_1)=(t_0,0). The coordinate and cochain therefore occupy the different specified domains linked by these explicit maps. The scalar action is componentwise P(m_J)_J=(Pm_J)_J and belongs to C_k^q(M(n+p))."),
"containment": (A, "The containment direction in irredundancy is reversed.", r"Put B_α=∩_{β≠α}M^β. Removing M^α changes ∩_βM^β into B_α; they agree exactly when B_α⊂M^α. The canonical map M/B_α→M/M^α, [m]↦[m], is defined precisely for that containment. Thus irredundancy uses B_α⊄M^α, the new wording. In the recorded example M=K[t_0,t_1,t_2]/(t_0t_1), the extra component (t_0,t_1) contains the intersection of (t_0) and(t_1) and is redundant, while the old direction admits it."),
"base_prime": (A, "The displayed base changes from X′ to X in the diplomatic restoration.", r"The corrected object is on X′ and is obtained by the germ restriction [f]_x↦[f|_{X′}]_x. This gives the map from ambient germs on X to functions/germs on X′ and identifies its image on X′. The row removes the printed base prime in the diplomatic layer; it is a real base-index change in that written formula, while the corrected layer retains X′. The map and the layer-specific history prevent conflating a diplomatic restoration with a withdrawal of the mathematical correction."),
"reference_prime": (A, "The named condition and hyperlink target change between A and A′.", r"The exact target identifier changes from the condition-A anchor to condition-A-prime (or the historical reverse). The reference map sends the local citation occurrence to its new named target. The recorded final decision restores A′; the earlier removal is withdrawn. This proposal identifies the actual reference target change and does not assert that the two conditions are mathematically unrelated."),
"rho_selector": (A, "The explicit lower target index of the restriction symbol is removed diplomatically.", r"The defined map is ρ_s^{s′}:Γ(U_{s′},F)→Γ(U_s,F), v↦v|_{U_s}, with U_s⊂U_{s′}. The old written symbol records both selectors and the new diplomatic symbol omits s. Its intended restriction remains supplied by this map, while the corrected layer retains the lower index. This is an index-specific presentation change requiring a layer-aware top-list decision, not a claim that the intended restrictions have different values."),
"label_restore": (A, "The condition label (b′) is restored to its displayed condition.", r"The displayed limit formula is unchanged. The added citation target (b′) now points to that exact condition; the map is the identity on the formula and the explicit assignment (b′)↦that formula on the reference index. This is a reference/label addition, not a new hypothesis or a changed limit group."),
"open_closure": (A, "Membership in the closure is replaced by membership in the open set itself.", r"The comparison is the canonical inclusion j:W_j→overline(W_j), j(x)=x. Its inverse is defined on the image W_j only. In the concrete paracompact space R with W_j=(0,1), the point 0 lies in overline(W_j) and does not lie in W_j, so the two membership predicates differ. The new condition quantifies the open-set membership actually recorded by root; the former closure repair is withdrawn in the retained history."),
"integer_font": (B, "The integer index set changes its printed font, with the same graded pieces.", r"The map Z_old→Z_new is n↦n, with itself as inverse, preserving 0,1,addition and order. For the displayed grading, send the component M(n)_p=M_{n+p} to itself for each p. The resulting direct-sum map is componentwise identity. Moving a sum bound to its side leaves this map unchanged."),
"indexed_dots": (B, "The same explicit finite tuple or sequence is written with centered dots.", r"The exact row gives the first/last indices and retained members. Pair the i-th slot of the old tuple with the i-th slot of the new tuple; (x_0,…,x_n)↦(x_0,…,x_n) and its inverse fix every projection. For a displayed list of identities or arrows, pair each indexed identity/map with itself. For an ideal (t_0^k,…,t_r^k), the generating surjection A^{r+1}→I, (a_i)↦Σa_i t_i^k, is identical, so the quotient map is m+IM↦m+IM. This is an explicit indexed-family witness for these rows, not a general equivalence of arbitrary ellipses."),
"reference_expand": (B, "A reference to the already stated exact sequence is expanded into that sequence.", r"The named sequence (iii) has the displayed chain …→E^q(P)→E^q(N)→E^q(M)→^{d^q}E^{q+1}(P)→…. Send its reference presentation to this exact ordered diagram. At every node use id_{E^j(T)}, and retain d^q and the other arrows; every square commutes by id∘f=f∘id. Conversely the displayed diagram is referred back to its same (iii) anchor. The expansion changes explicitness, with no new term or map."),
"chi_name": (B, "The already defined integer receives its omitted name χ(V,F).", r"The integer is the displayed alternating sum χ(V,F)=Σ_q(−1)^q dim_K H^q(V,F). The unnamed-integer presentation and named presentation compare by n↦n in Z, evaluated at exactly this sum. Each cohomology space and coefficient (−1)^q is retained. Adding the name does not introduce another numerical invariant."),
"bibliography_layout": (B, "Bibliographic numbering and target are retained while the entry is set in hanging small type.", r"Pair the citation number, author names, title, volume/year and page fields with the identical fields in the new entry. This is the identity of the bibliographic target tuple, with itself as inverse. The outer font size, indentation and hanging-layout parameters have no role in this tuple. A separately recorded hyphen/comma repair changes punctuation within the same explicitly named target and is retained as such."),
"order_glyph": (B, "The same numerical order predicate receives the printed double-bar glyph.", r"For the exact integer parameters n,p, both recorded n≥p glyph presentations identify the same subset {(n,p)∈Z²:n−p∈N_0}. The map (n,p)↦(n,p) is its own inverse. Thus the indexed sum selects the same M_n components and is compared by the componentwise identity."),
"coordinate_family": (B, "The tuple is presented by its indexed coordinate expressions.", r"Put a_i=Σ_{j=1}^s g_k^j f_j^i for i∈I={1,…,r}. The old expression is (a_i)_{i∈I}; the new component formula supplies the same function i↦a_i on the fixed I. The comparison R^r→Map(I,R) sends (a_1,…,a_r) to (i↦a_i), and its inverse sends F to (F(1),…,F(r)). Their composites are identity on every coordinate. A single evaluation π_i is not used as an inverse: the full indexed family, as recorded for the relation generator, is required. The changed display therefore retains that generator under the explicit assembly map."),
"set_parentheses": (B, "The set expression has the same membership predicate with either relevant grouping.", r"For the sets U,V in the exact row, x∈V−(U∩V) means x∈V and not(x∈U and x∈V), equivalently x∈V and x∉U. Also x∈(V−U)∩V means x∈V, x∉U and x∈V, the same predicate. Thus both relevant groupings equal V−U, and the map x↦x is its own inverse. This proves the specific parenthesis deletion, rather than assuming a general precedence rule."),
"diagonal_parentheses": (B, "The diagonal-intersection expression retains its specified ambient product.", r"The recorded diagonal is Δ={(x,x):x∈X}⊂X×X. The local set is D={(x,x):x∈U∩V}=Δ∩(U×V). The map δ:U∩V→D, x↦(x,x), and π_1:D→U∩V, (x,x)↦x, are inverse; π_2 agrees on D. The unparenthesized FAC expression denotes this same D in its recorded ambient product. The comparison of the two expressions is id_D. This gives the complete typed interpretation; no equivalence with an arbitrary alternative parsing of the tokens is asserted."),
"product_map_parentheses": (B, "The same product map is evaluated on the same diagonal subset.", r"The product map Φ_{ij}:X_i×X_j→A_i×A_j is Φ_{ij}(x,y)=(φ_i(x),φ_j(y)). On X_{ij}=Δ∩(X_i×X_j), its image is T_{ij}={(φ_i(x),φ_j(x)):x∈X_i∩X_j}. Both recorded expressions for T_{ij} evaluate this same restriction Φ_{ij}|_{X_{ij}}. The comparison fixes every source pair and every image pair; the product projections recover φ_i and φ_j. This is the concrete map behind the printed grouping convention."),
"slash_parentheses": (B, "The complete recorded denominator is retained in the FAC slash notation.", r"For row2253 the recorded denominator is D=∏_{i=0}^r t_i^{γ_i}, and the numerator is N=(t_0⋯t_r)^{k−1}; send [(N,D)] to the identical localization class. Its exponent vector is (k−1−γ_i)_i. For row2261 the map sends m/P′ to φ(m)/(PP′); the comparison again fixes the pair (φ(m),PP′). This is forced by representative invariance: with R=Q[t,t^{-1}], φ=id and P=1, the representatives 1/1=t/t must both map to1. The competing left-associated value (φ(m)/P)P′ gives1 andt² respectively and fails this calculation. Likewise at r=1,k=2,γ_0=γ_1=1, the full-denominator monomial is1 whereas the competing product parse gives t_1². Thus the b proposal uses the recorded denominator span and localization map explicitly; it does not declare the competing parses equivalent."),
"dimension_parentheses": (B, "The same quotient module remains the argument of the FAC dimension function.", r"The quotient Q=R/(f), R/(f,g), or M/fM is fixed by the exact item. Its comparison is id_Q:[m]↦[m], well-defined because the same submodule is divided out. The quotient projection m↦[m] commutes with this identity. Applying the same FAC dimension function to this fixed Q gives the same integer; the same free resolution and its augmentation, or the same local-ring object, are retained. The formulas are read as dim(Q), as recorded by root, so the removed enclosing parentheses do not turn dim(R) into a quantity divided by an ideal."),
"tuple_parentheses": (B, "Parentheses make the same listed polynomial family explicit.", r"Let I={0,…,h} and let F:I→S be F(i)=P_i. The listed family P_0,…,P_h and tuple (P_0,…,P_h) are compared by F↦(F(0),…,F(h)), inverse (a_i)↦(i↦a_i). Each polynomial and index is fixed. The centered ellipsis supplies the same intermediate slots; no ideal operation or additional polynomial is introduced by these parentheses."),
"composition_parentheses": (B, "The same successive evaluation x→φ(x)→Q(φ(x)) is retained.", r"The composite Q∘φ has evaluation (Q∘φ)(x)=Q(φ(x)). The comparison fixes x, its image φ(x), and the final value Q(φ(x)); its inverse fixes them again. The nonvanishing predicate is therefore the same value ≠0. This exhibits the exact evaluation convention recorded by root for Q∘φ(x), rather than treating arbitrary function-valued and point-valued expressions as interchangeable."),
}

ASSIGN = {}
def put(family, numbers):
    for n in numbers:
        if n in ASSIGN and ASSIGN[n] != family:
            raise ValueError((n, ASSIGN[n], family))
        ASSIGN[n] = family

put("hypothesis_r", list(range(1445,1453))+[1461,1462,1561,1562])
put("hypothesis_p", [1775,1776])
put("dual_base", [1673,1675])
put("cochain_member", [3019,3020])
put("containment", [1811])
put("base_prime", [638,639])
put("reference_prime", [2568,2962])
put("rho_selector", [363])
put("label_restore", [611])
put("stalk_notation", [621,622,624,627,628,629,684,818])
put("singleton", [1221,1222])
put("bigrading", [1877,1878])
put("cover_rename", [2969,2970,2971])
put("kernel_rename", [1880,1881,1882,1883,1884,1885])
put("grammar", [30,44,254,1319,1320,1607,1682,2985,2987])
put("editorial_remove", [507,1120,1279,1491,1622,1623])
put("footnote_place", [9,11])
put("reference_expand", [1692])
put("chi_name", [1778])
put("layout", [847,848,1457,1460,1632,1633,1634,1635,1699,1783,1785,1786,1806,1911,1921,1927,2156,2194,2210,2211,2219,2230,2267,2276,2286,2320,2321,2322,2398,2399,2400,2564])
put("sup_family", [1087,1819,2027,2570])
put("implicit_family", [1934,2002,2012,2325,2326,2327,2408,2409,2410,2566,2571,2572])
put("sum_index", [1923,1929,2349,2350,2351,2371,2374,2375,2376,2377,2378,2379,2411,2450,2451])
put("direct_limit", [1916,2155,2182,2222,2226,2933])
put("functor", [2157,2163,2235,2240,2265,2703,2704,2715])
put("fraction", [623,2011,2013,2054,2153,2160,2162,2187,2191,2195,2198,2202,2204,2242,2250,2251,2252,2260])
put("prose_formula", [1021,1937,2041,2043,2044,2149,2167,2171,2185,2227,2231,2232,2234,2237,2241,2243,2244,2247,2249,2370,2403,2439,2453,2490,2491,2507,2508,2514,2542,2550,2551,2569,2603,2604,2608,2615,2636,2659,2660,2661,2683,2736,2745,2753,2757,2758,2764,2765,2973,2974,3022,3043])
put("comment", [379,506,640,685,1879,1886,1887,1888,1889,1890,1891,3036,3037])
put("prose_formula", [626,2009])
put("multiplication", [2245])
put("open_closure", [476,477,505])
put("integer_font", [1178,1183])
put("indexed_dots", [2065,2186,2536,2538,2554,2556,2642])
put("implicit_family", [2565])
put("bibliography_layout", list(range(1832,1842))+list(range(1847,1875))+[1876])
put("punctuation", [2485,2809])
put("order_glyph", [2147])
put("coordinate_family", [1924])
put("set_parentheses", [2005,2763])
put("diagonal_parentheses", [2014,2628,2629])
put("product_map_parentheses", [2015])
put("slash_parentheses", [2253,2261])
put("dimension_parentheses", [2278,2279,2280,2910])
put("tuple_parentheses", [2812])
put("composition_parentheses", [2968])

def tex_tokens(s):
    return re.findall(r"\\[A-Za-z@]+|\\[^\n]|[^\W\d_]+|\d+|[^\s]", s)

def layout_core(s):
    s = re.sub(r"(?<!\\)%[^\n]*", "", s)
    s = re.sub(r"\\(?:begin|end)\{(?:center|equation\*?|gathered|aligned|align\*?|multline\*?|array)\}(?:\{[lcr]+\})?", "", s)
    s = re.sub(r"\\label\{[^}]*\}|\\phantomsection", "", s)
    removed = set(r"\[ \] \( \) $ \quad \qquad \, \; \: \! \displaystyle \textstyle \nolimits \limits \left \right \bigl \bigr \Bigl \Bigr \hfill \break \textbf \textit \textsc \emph \boldmath \text \par \footnotesize \noindent \\".split()) | {"{", "}", "&"}
    return [t for t in tex_tokens(s) if t not in removed]

def decide(g):
    records = g["records"]
    if "candidate_translation_wording" in g["categories"]:
        return None
    families = {ASSIGN[n] for n in g["rows"] if n in ASSIGN}
    if len(families) > 1:
        raise ValueError((g["id"], families))
    family = next(iter(families)) if families else None
    old,new = g["old"],g["new"]
    evidence = "\n".join(x["evidence"] for x in records)
    atoms = records[0]["token_edits"]
    changes = [t for a in atoms for t in a["old_tokens"]+a["new_tokens"]]
    if family is None and old.lstrip().startswith(r"\footnote{") and not new:
        family = "editorial_remove"
    if family is None and r"\textsuperscript" in old and r"\footnotetext" in new:
        family = "footnote_place"
    if family is None and re.search(r"running.head|source.only comment|source comment|nonprinting", evidence, re.I):
        family = "comment"
    if family is None and layout_core(old) == layout_core(new):
        family = "layout"
    if family is None and r"\xrightarrow" in changes and r"\overset" in changes:
        family = "labelled_arrow"
    if family is None and r"\setminus" in changes and "-" in changes:
        family = "set_difference"
    if family is None and any(t in {r"\mapsto",r"\longmapsto"} for t in changes) and r"\to" in changes:
        family = "assignment_arrow"
    if family is None and re.search(r"multiplication dot|product dots?|low dot|product dot", evidence, re.I) and not any(t in changes for t in ["_","^",r"\frac",r"\langle",r"\overline"]):
        family = "multiplication"
    if family is None and re.search(r"comma|semicolon|punctuation|full stop|ends with|ends without", evidence, re.I) and all(t in {",",";",".",r"\[",r"\]","$",r"\longrightarrow",r"\to"} for t in changes):
        family = "punctuation"
    if family is None:
        return {**g,"classification":C,"summary":"Localized mathematical identification still requires reader review.","explicit_map_or_changed_relation":"No complete map has been assigned automatically. The exact old/new strings and all recorded decisions are retained below; root should choose a or supply an explicit b-witness.","reason":"The current item is outside the verified presentation families and the individually authored assignments.","family":"unresolved","history_caveat":"The proposal does not change the recorded row verdict."}
    kind,title,proof=FAMILIES[family]
    return {**g,"classification":kind,"summary":title,"explicit_map_or_changed_relation":proof,"reason":"Applied to the exact local strings and recorded evidence in this item; all underlying row decisions remain attributed to root.","family":family,"history_caveat":"All events, including superseded and withdrawn readings, are retained. A presentation identity does not confirm an earlier scan reading or justify its restoration."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("FAC_CHECK"))
    p.add_argument("--draft",type=Path,default=Path("work/mechanical/math_semantic_proposal_01"))
    args=p.parse_args()
    groups=json.loads((args.draft/"priority_groups.json").read_text())
    proposed=[x for g in groups if (x:=decide(g)) is not None]
    (args.draft/"nontranslation_draft.json").write_text(json.dumps(proposed,ensure_ascii=False,indent=2)+"\n")
    unresolved=[x for x in proposed if x["classification"]==C]
    print("PROPOSALS",len(proposed),"CLASS",dict(collections.Counter(x["classification"] for x in proposed)),"UNRESOLVED",len(unresolved))
    for g in unresolved:
        print(g["id"],g["rows"],g["page"],repr(g["old"][:200]),"=>",repr(g["new"][:200]))

if __name__=="__main__":
    main()
