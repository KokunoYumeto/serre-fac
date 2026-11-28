# FAC second-pass check

## Notation table

The entries below identify the source encodings to be compared with the print. Visual readings and any changes are entered during the sequential page check.

| Printed sign or alphabet | French encodings supplied | English encoding supplied | Check rule |
|---|---|---|---|
| Membership | `\in`; distinguish the Greek epsilon | `\in` | Check the shape at each occurrence. |
| Sheaf letters | `\mathfrak`, `\mathcal` | `\mathcal`, `\mathfrak` | Retain the printed alphabet; record each alphabet repair. |
| Structure sheaf | `\mathcal{O}` | `\mathcal{O}` | Check stalk and variety subscripts. |
| Sections | `\Gamma(U, F)` | `\Gamma(U, F)` | Check uppercase Gamma and argument order. |
| Cohomology | `H^q(X,F)` | `H^q(X,F)` | Check superscript, prime, and coefficient sheaf. |
| Hom and Ext | `\operatorname`, `\mathrm`, preamble operators | Preamble operators | Check roman operator and every index. |
| Paragraph references | `n\textsuperscript{o}`, `n\textsuperscript{os}` | `no.`, `nos.` | Retain the referenced numbers. |
| Inclusion and equality | `\subset`, `\subseteq`, `=` | Corresponding TeX relations | Check the printed sign. |
| Emphasis and statement labels | `\textit`, `\textbf`, `\textsc` | Corresponding environments | Compare the exact printed emphasis. |

<!-- FAC-CONTINUATION-SUMMARY BEGIN -->
## Current continuation totals

Captured: 2026-11-28 06:42:39 UTC.

The retained first-pass account contains 82 page sections. The continuation reader has supplied 82 page-account entries covering 82 distinct printed pages: 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278.

### Correction rows by layer and kind

| Layer | Kind | Ledger rows |
|---|---|---:|
| English | reading | 1394 |
| English | structure | 336 |
| English | terminology | 49 |
| English | translation | 154 |
| English | typesetting | 1 |
| as-printed | reading | 356 |
| as-printed | structure | 135 |
| as-printed | typesetting | 56 |
| build | typesetting | 2 |
| corrected | misprint of the original | 19 |
| corrected | reading | 353 |
| corrected | structure | 135 |
| corrected | typesetting | 57 |

Total sequential correction rows: **3047**. Historical and withdrawn operations remain in the ledger.

### Latest recorded verdicts

| Verdict | Rows |
|---|---:|
| confirmed | 2985 |
| amended | 58 |
| withdrawn | 4 |
| pending | 0 |
| unrecorded | 0 |

The last SECOND_READING event for each row takes precedence. Rows without a continuation event use the last explicit status in the confidence field. No status is assigned from a source difference or from this report generator.

### Pages with zero recorded changes

| Layer | No ledger row | No non-withdrawn ledger row |
|---|---:|---:|
| as-printed | 7 | 7 |
| corrected | 7 | 7 |
| English | 0 | 0 |

These counts use printed-page scopes in the ledger. They describe recorded changes; the dated reader accounts retain the visual comparison findings.

### Corrections that change the mathematics

- FAC-NOTE-M003; printed page 202; no.4; rows none: The projected section belongs to Γ(U,F_i). In no.4, the compatible tuple is defined on U. Its ith entry lies in Γ(U∩U_i,F_i)=Γ(U,F_i), since U⊂U_i. Projection (s_k)↦s_i has inverse s↦(θ_ki(s|U∩U_k))_k; the cocycle identity proves both composites are identities. The printed Γ(U_i,F_i) would require an extension to all of U_i, which the tuple does not supply. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M003.
- FAC-NOTE-M004; printed page 202; no.5; rows none: The restriction arrow is F_V → F_U. For U⊂V, restriction sends a section on V to its values on U. In the closed-support construction the map is s↦s|U∩Y, followed by zero outside Y. This explicitly yields φ_U^V:F_V→F_U. Restriction in the printed reverse direction has no prescribed extension operation. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M004.
- FAC-NOTE-M005; printed page 204; no.8; rows none: Kernel and image are submodules of the stalks F_x and G_x. The map φ_x:F_x→G_x has kernel N_x and image I_x. Their inclusions are n↦n in F_x and φ_x(f)↦φ_x(f) in G_x; the first isomorphism is [f]↦φ_x(f), with inverse represented by any lift. The printed missing subscripts obscure these very domains. Both x subscripts are restored. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M005.
- FAC-NOTE-M009; printed page 210; no.15; rows none: Proposition 2 → Définition 2. No.12 Définition 2 contains clauses (a) finite type and (b) finite type of every relation sheaf. Proposition 2 instead states the local cokernel presentation and has no clause (b). The no.15 ring-coherence test uses the relation kernel ker(A^p→A), (a_i)↦Σa_i s_i, so the corrected reference points exactly to that definition. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M009.
- FAC-NOTE-M010; printed page 213; no.19; rows 363: The restriction symbol is ρ_s^{s′}. The preceding sum uses restriction from Γ(U_s′,F) to Γ(U_s,F). The containment |s′|⊂|s| gives U_s⊂U_s′; the restriction is f↦f|U_s. Restoring the lower index s identifies the codomain already fixed by the formula. The superscript-only printed symbol omits that required label. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M010.
- FAC-NOTE-M013; printed page 216; no.24; rows none: The chosen refinement map is τ, while the induced map is τ*. The choice is the index function τ with U_i⊂V_τ(i). Its cochain map sends f_J to restricted f_τ(I); two choices differ by the explicit homotopy of no.21. Passing to classes produces τ*. Thus independence is independence from τ, and the isolated printed star after the word application is removed. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M013.
- FAC-NOTE-M014; printed page 217; no.24; rows none: Cohomologue à 0. The print leaves a blank after à. The displayed premise z=df and restriction compatibility give τz=d(τf), with τf in the lifting subcomplex C₀. Hence [τz]=0. The unique object required at this point is the zero cohomology class, written 0. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M014.
- FAC-MATH-OPEN-MEMBERSHIP; printed page 218; no.25, Lemma 2(a); rows 476, 477, 505: Restore membership in W_j in all three layers. The inclusion W_j→closure(W_j), x↦x, only has its inverse on W_j. For W_j=(0,1) in the paracompact space R, 0 belongs to the closure and does not belong to W_j. The former added closure changes this printed condition; the retained page verdict restores the open-set condition.
- FAC-NOTE-M015; printed page 218; no.25; rows none: The cover is frak U; the equality is β(b)=f on U_x₀. Two slips share this paragraph. C₀^q takes a covering as its first argument, namely the family frak U={U_x}; the Gothic letter identifies that family. The subsequent b is a section over U_x₀, and the lifting statement compares the section β(b) with the restricted section f. Evaluation at a point x would be β_x(b(x)), a stalk element. The section map β on every open set, followed by restriction to the intersection, gives the required equality; delete the unsupported subscript x. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M015.
- FAC-NOTE-M018; printed page 220; no.27; rows none: The bidegree is H_I^{n−h,h}. The quotient K_h/K_(h+1) consists of row h. Its total-degree-n term is K^{n−h,h}, and d′ moves the first index. The projection onto that row and the inclusion of its components are inverse maps of complexes with their shifted total grading. Its nth cohomology is therefore H_I^{n−h,h}; the print interchanges the coordinates. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M018.
- FAC-NOTE-M019; printed page 220; no.28; rows none: The target intersection omits i_k. A Čech differential term restricts a section indexed by the p+1 entries with i_k removed to the full p+2-entry intersection. Thus the underlying inclusion is U_(i₀…i_(p+1))∩V_J→U_(i₀…hat i_k…i_(p+1))∩V_J. The hat is restored. Restriction along that inclusion is the map appearing in the differential. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M019.
- FAC-NOTE-M020; printed page 221; no.29; rows none: The comparison is (ι″)⁻¹∘ι′; coïncide has its diaeresis. The domains are A=Hⁿ(fr U,F), B=Hⁿ(fr V,F), T=Hⁿ(fr U,fr V;F), with ι′:A→T and ι″:B→T bijective. Therefore a↦(ι″)⁻¹(ι′(a)) is the specified A→B map. Composing it with ι″ gives ι′, and the refinement homotopy identifies it with σ(fr V,fr U). C0015 is this order correction; C0014 is the spelling correction in the same region. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M020.
- FAC-MATH-CONDITION-B-PRIME; printed page 222; no.29, condition (b′); rows 611: Restore the missing condition label (b′) to its displayed limit condition. The formula map is the identity; the reference assignment now sends the printed label to that exact formula. Included as a mathematical reference repair, with every limit group and map retained.
- FAC-NOTE-M021; printed page 222; no.29; rows none: The last refined index is τj_(n−p−1). The left side has p+1 i indices and n−p j indices. Its total number is n+1, as required to evaluate the n-cochain f. The printed extra j_(n−p) gives n+2 arguments. Removing that extra endpoint yields the stated bidegree (p,n−p−1) and the terms used by the homotopy computation. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M021.
- FAC-NOTE-M022; printed page 222; no.29; rows none: The domain of ι′ is Hⁿ(fr U,F). The first inclusion is defined from the fr U complex to the mixed complex. Interchanging the covers in the cited argument proves its bijectivity without redefining this map. Its representative sends a fr U cocycle to its restrictions on U_I∩V_J. The printed fr V in its domain duplicates the domain of ι″ and is corrected to fr U. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M022.
- FAC-MATH-CONDITION-A-PRIME; printed page 223; no.30, Proposition 1(a); rows 2568, 2962: The final English citation and hyperlink target are condition (A′). Row2568 removed the prime and was withdrawn; row2962 restores it. The assignment from this citation occurrence to the A′ anchor is explicit. FAC-N-II-30-A checks the equivalence of the descending-chain and minimal-member formulations by the same closed-set order; the reference restoration asserts no mathematical separation of those formulations. Both historical operations remain recorded.
- FAC-NOTE-M029; printed page 228; no.35; rows 638, 639: The induced sheaf and local ring are O_X′ and O_(x,X′). Restriction of function germs r_x:F(X)_x→F(X′)_x sends [f] to [f|X′]. Its image of O_(x,X) is O_(x,X′), with inverse from O_(x,X)/ker r_x given by a restricted representative. These germs form O_X′ on X′. The two printed missing primes name the ambient object instead of this image. The restriction morphism proves the corrected labels. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M029.
- FAC-MATH-RATIONAL-DENOMINATOR; printed page 232; no.40, Proposition 4 proof; rows 741: Render h as not identically zero. Multiplication z↦hz on K(V) has inverse z↦z/h for this nonzero rational function, and sends the relation equations for f_i=g_i/h to the equations for g_i. On A¹ at0, 1/t=1/t uses h=t, which vanishes at0; a regular denominator nonzero at0 would imply h=tg and hence h(0)=0. The former nowhere-zero wording excludes this actual common-denominator construction.
- FAC-NOTE-M037; printed page 236; no.44; rows none: The sign in the coboundary sum is (−1)^j. Write α_i=R_i Q_i^N, Σα_i=1, and k_J=Σα_i f_(iJ). The cocycle relation on (i,I) reads f_I+Σ_j(−1)^(j+1)f_(i,I\j)=0. Thus (dk)_I=Σ_i α_i Σ_j(−1)^j f_(i,I\j)=f_I. The fixed printed exponent q fails to supply this alternating differential; the variable j is required term by term. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M037.
- FAC-NOTE-M041; printed page 246; no.54; rows none: The function on U∩U_i is f_i. The tuple (f_i) has ith function on U∩U_i. Pull it back and set g_i=t_i^n f_i on π⁻¹(U)∩π⁻¹(U_i). On overlaps the transition relation gives t_i^n f_i=t_j^n f_j, so the g_i glue; the inverse is g↦(g/t_i^n)_i. The isolated printed f_j before the ith domain is corrected to f_i. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M041.
- FAC-NOTE-M042; printed page 249; no.57; rows none: U={x} in the definition of S(x). The definition is S(x)=S({x}). In P¹, take x=[1:0]; t₀ belongs to S({x}) but vanishes at [0:1] and hence does not belong to S(X). Thus printed U=X gives the wrong denominator set. The later abbreviation U=x remains as printed: x↦{x} explicitly transports that shorthand, so it needs no additional textual expansion. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M042.
- FAC-NOTE-M043; printed page 251; no.58; rows none: Où → ou in the alternative for the zero locus. The clause lists the two alternatives vide and réduite à {0}. The unaccented conjunction ou supplies that disjunction. The ideal-annihilator argument then has the stated set-theoretic alternatives, with the same zero locus and the same Nullstellensatz map. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M043.
- FAC-NOTE-M044; printed page 253; no.60; rows none: The top-row arguments are script L¹ and L⁰. Γ takes the previously defined sheaves script L¹ and script L⁰; β is evaluation from A(Γ(script Lʲ)) to script Lʲ. The naturality square commutes by evaluation of the same section, and the induced quotient map identifies the cokernels. The two plain top-row letters are restored to these sheaf symbols; no arrow is added to the printed diagram. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M044.
- FAC-NOTE-M045; printed page 253; no.61; rows none: The terminal exterior index is i_q. The coefficient m_(i₀…i_q) multiplies dx_i₀∧…∧dx_i_q. Projection to this wedge-basis coefficient and reconstruction by summing the coefficients are inverse maps. The printed terminal i_i has an unbound index; i_q is forced by the ordered tuple and the degree q+1. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M045.
- FAC-NOTE-M046; printed page 255; no.62; rows 1445, 1449: No.62 Proposition 2(c): retain the explicit restriction r≥1. For r=0, the unaugmented complex C_k(S(n)) has only term S_(k+n), so H_k⁰=S_(k+n). The printed top-cohomology quotient instead removes t₀^k S_n; for n=0 this quotient is zero while H_k⁰ has basis t₀^k. For r≥1 the incoming differential has image Σ_i t_i^k S_(kr+n), and the surviving monomials have all exponents <k. The stated basis formula is corrected to its verified r≥1 range. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M046.
- FAC-NOTE-M047; printed page 255; no.62; rows 1446, 1450: The top quotient formula also requires r≥1. The incoming map C_k^(r−1)→C_k^r sends the tuple of components to Σ_i(−1)^i t_i^k m_(I\i), hence its image is Σ_i t_i^k M_kr for r≥1. At r=0 there is no C_k^(−1) in the unaugmented complex. Its H⁰ is M_k, not that quotient: M=S, n=0 gives the explicit one-dimensional-versus-zero calculation. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M047.
- FAC-NOTE-M048; printed page 255; no.62; rows 1447, 1451: No.62 Corollary 1: restrict the monomial basis to r≥1. The change of exponents is β_i=k−α_i. Its inverse is α_i=k−β_i; Σα_i=k(r+1)+n is equivalent to Σβ_i=−n. For r≥1 this exactly carries the quotient basis to the printed reciprocal-monomial basis. At r=0,n=0 the required positive β₀ cannot have sum 0, while H_k⁰(S) contains t₀^k. The restriction prevents that concrete failure. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M048.
- FAC-NOTE-M049; printed page 255; no.62; rows 1448, 1452: The Corollary 2 proof uses its predecessor only for q=r≥1. The cited basis argument has the range in the preceding note. For r=0, the direct system is S_(k+n), with map ct₀^(k+n)↦ct₀^(h+n); its direct limit is K via the coefficient c once k+n≥0. This proves stabilization in the omitted zero-dimensional case without using the positive-β basis. The corrected proof clause says q=r≥1. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M049.
- FAC-NOTE-M050; printed page 256; no.62; rows 1461, 1462: The top-cohomology dimension formula requires r≥1. For r≥1 the positive tuples (β₀,…,β_r) with sum −n are in bijection with r-element subsets of {1,…,−n−1} by partial sums. This proves the binomial dimension with the printed convention. For r=0,n=0, the direct-limit coefficient map gives dimension 1, while the printed zero convention for binom(−1,0) gives 0. Restore r≥1 to that clause; H⁰ for P⁰ is handled by its Laurent-coefficient map. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M050.
- FAC-NOTE-M051; printed page 256; no.63; rows none: The presentation term is L_n^0. The exact sequence is 0→N→L⁰→M→0, and the bottom row uses H⁰(L⁰(n)). Taking degree n of the top row therefore yields L_n⁰. The map α sends m to the tuple (t_i^k m)_i at stage k, so the vertical square uses that same degree-n component. Restore the omitted superscript 0. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M051.
- FAC-NOTE-M052; printed page 258; no.65; rows 1561, 1562: No.65 Proposition 8: specify r≥1 for H^r and its displayed basis. For P⁰, O(n) has the one-dimensional section space Kt₀^n for every integer n, mapped isomorphically to K by its coefficient. The negative-exponent top-class formula in the print does not describe n≥0 in this case. For r≥1 the Čech quotient identifies the printed reciprocal monomials with the basis in no.62 through P_J↦P_J/(∏t_j)^k. The correction records that exact range. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M052.
- FAC-NOTE-M053; printed page 262; no.69; rows 3019, 3020: The cochain m belongs to C_k^q(M(n)). Evaluation ev_J:C_k^q(M(n))→M_(n+k(q+1)) sends m to its J-coordinate. Insertion ι_J in that coordinate obeys ev_Jι_J=id and Σ_J ι_J ev_J=id, with J ranging over increasing tuples. Thus multiplication by P is defined on the entire tuple, and its J-coordinate is P ev_J(m). The printed coordinate m⟨J⟩ in the membership clause belongs to a coefficient module. For S=K[t₀,t₁], q=0,k=1,n=0, m=(t₀,t₁) and ι₀ev₀(m)=(t₀,0), explicitly exhibiting the map and the lost coordinate. Correct the membership clause to m∈C_k^q(M(n)). Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M053.
- FAC-NOTE-M054; printed page 263; no.70; rows 1673, 1675: The graded dual uses Hom_K. Degree n of the graded K-linear Hom restricts isomorphically to Hom_K(M_−n,K); its inverse extends by zero on every other graded summand. The action is (Pℓ)(m)=ℓ(Pm). Pullback from M/S_+M identifies Hom_S(M,K) with the annihilator of S_+M inside this K-dual. For M=S, the functional extracting the t₀ coefficient has degree −1 and is K-linear, while ℓ(t₀)=1 and t₀ℓ(1)=0 violate S-linearity. These explicit maps justify replacing the subscript S by K; the Hom remains the graded direct sum convention. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M054.
- FAC-NOTE-M056; printed page 265; no.72; rows none: No.72 Theorem 1 excludes both q=r and q=r+1 from the isolated isomorphism. For M=K=S/(t₀,…,t_r), all localizations on the punctured cone are zero, hence every B^j(K) and its dual T^j(K) vanish. Applying graded Hom(−,Ω) to the Koszul resolution gives Ext_S^(r+1)(K,Ω)=K in degree 0. The claimed isolated isomorphism at q=r+1 would identify zero with this K; the exceptional exact sequence already contains the necessary term. Add r+1 to the exception list. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M056.
- FAC-NOTE-M057; printed page 268; no.74; rows none: Every L_i in the resolution is free. The resolution length condition concerns all its terms L₀,…,L_p. The printed every L_p constrains only the last label. For R=K[u,v]_(u,v) and P=K, the sequence 0→0→P→P→0 with identity P→P would then have length 1 and a free last term 0, although the Koszul computation gives Ext_R²(K,R)=K. Requiring each L_i to be free restores the intended definition and excludes this concrete spurious resolution. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M057.
- FAC-MATH-ASSOCIATED-1747; printed page 271; no.76, principal-ideal argument; rows 1747: Specify associated primes of A/(f). For each nonzero z in the module, ψ_z:A→N sends a↦az; its prime kernels form the collection used in the argument. The old historical wording primes of identifies the same kernels by the identity map. The broader collection of containing primes already differs in A=K[u,v]_(u,v): Ass(A/(u))={(u)}, while (u,v) also contains (u). This English qualification is included as a substantive scope clarification; the recorded translation verdict remains confirmed. It assigns no single forced denotation to the old ambiguous English phrase.
- FAC-NOTE-M058; printed page 273; no.78; rows none: The degree of e⟨i₁…i_q⟩ is Σ_j m_(i_j). Multiplication by P_(i_j), of degree m_(i_j), maps the omitted-index basis vector to total degree Σ_l m_(i_l). This makes every Koszul differential homogeneous of degree zero. With two forms of degrees 1 and 2, the vector e⟨2⟩ must have degree 2; the printed Σ_j m_j gives 1 in that slot. Restore the selected indices i_j. Evaluation on the basis then identifies Hom(L^q,Ω)_n with the corresponding shifted polynomial components. Retained correction of the printed mathematical statement already present in the supplied corrected edition. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M058.
- FAC-NOTE-M059; printed page 274; no.78; rows 1775, 1776: No.78 Corollary (a): specify p≥1. For the point V⊂P¹ defined by t₁=0, S(V)=K[t₀] has degree −1 part zero, while H⁰(V,O_V(−1))=Kt₀^(−1) is one-dimensional via c t₀^(−1)↦c. Thus α is 0→K in that degree. For p≥1, the complete-intersection resolution length r−p is at most r−1; no.77 Proposition 2(b) supplies exactly the asserted bijectivity. The correction concerns (a); the separate zero-dimensional assertions remain as printed. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M059.
- FAC-NOTE-M061; printed page 276; no.81; rows 1811, 1815: Irredundancy: no component contains the intersection of the others. Put B_α=∩_(β≠α)M^β. Deleting M^α preserves the intersection precisely when B_α⊂M^α. Equivalently, the diagonal map M→⊕_β M/M^β is injective, and its projection omitting α has kernel B_α. This proves the corrected containment direction. As a check, in K[t₀,t₁,t₂]/(t₀t₁), the components (t₀),(t₁),(t₀,t₁) have zero total intersection; the third is redundant, while the printed reversed condition fails to detect it. Replace n’est contenu dans by ne contient. Retained correction of the printed mathematical statement; related audit operations are listed by row. Exact printed/corrected strings and the scan verdict are in NOTES.md, FAC-NOTE-M061.
- FAC-MATH-ASSOCIATED-1842; printed page 277; no.81, hyperplane multiplication; rows 1842: Specify associated primes of M_x. For each nonzero z in the module, ψ_z:A→N sends a↦az; its prime kernels form the collection used in the argument. The old historical wording primes of identifies the same kernels by the identity map. The broader collection of containing primes already differs in A=K[u,v]_(u,v): Ass(A/(u))={(u)}, while (u,v) also contains (u). This English qualification is included as a substantive scope clarification; the recorded translation verdict remains confirmed. It assigns no single forced denotation to the old ambiguous English phrase.

### Source locators and French-layer differences

The captured current French bodies have 61 exact difference regions. Page blocks below give the current French line ranges and mechanical C-ID associations. FR-DIFF ordinals identify this capture's regions. Original historical source locators remain in their original accounts.

English whole-component context is labelled explicitly. Reader-supplied page extents and unique exact current replacement-fragment matches are separately identified in CURRENT_LOCATORS.tsv in the report proposal.

### Dated history

The original account below is retained verbatim outside the marked continuation blocks. Its dates and earlier status statements belong to the earlier run.

<!-- FAC-CONTINUATION-SUMMARY END -->

## Audit status

Page review is in progress, in printed order; the completed-page sections and progress.log give the current extent. Final totals and source line ranges will be generated from the recorded changes. A textual comparison alone is not entered as a proof check.

## Page records

### Printed page 197

- Scan: PDF page 2, scan idx 1; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2-31; `sources/french-corrected/fac_body.tex`, lines 2-31.
- English comparison: sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex, lines 5-32, through the beginning of the affine-variety sentence.
- Visual reading: Compared the imprint, title, author and received date, introductory paragraphs, quotation punctuation, section references 1-4 and numbers 24, 25, 47, Gothic F, H superscript q, and the two O subscripts V. Enlarged the lower text including all mathematical signs and the Čech accent. Both French layers match this page; English preserves the statements and their scope. The page seam after ‘faisceau algébrique’ agrees with the print.
- Existing corrected-French entries: None on this page.
- New changes: as-printed 0; corrected 0; English 0.
- Completed: 2026-11-18 12:33:28 UTC.

<!-- FAC-CONTINUATION-PAGE-197 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2-31: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2-31: current printed-page marker block.
- `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex`, lines 1-116: whole-component context; header locates printed pages 197-200.

Reader page accounts (wording retained):

- 2026-11-28 04:02:38 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 1.

All three 400-dpi bands inspected; the one pending row is amended under the supplied direct-limit rule. Introduction formulas, Gothic F, H exponent q, both O_V subscripts and references 24/25/47 agree with the retained source readings.

Explicitly listed reviewed rows: 1892, 2939.

Latest row-verdict counts: amended 1; confirmed 1.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1892: **amended**. 2026-11-28 04:02:38 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan reads passage à la limite. Revision b prescribes direct limit for this construction; the earlier glossary choice is superseded by the appended terminology row. Identity [U,c] to [U,c] preserves the defining refinement relation.

Exact event references: FAC-20261128-R1892 at SECOND_READING.jsonl line 1.

Image locators supplied by the reader: `work/images_20261128/p197_band1.png`; `work/images_20261128/p197_band2.png`; `work/images_20261128/p197_band3.png`.

- Rows 2939: **confirmed**. 2026-11-28 04:02:38 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Re-read the passage à la limite clause in band 2 and English replacement; direct limit follows the supplied revision-b English rule with no change to the construction.

Exact event references: FAC-20261128-R2939 at SECOND_READING.jsonl line 2.

Image locators supplied by the reader: `work/images_20261128/p197_band1.png`; `work/images_20261128/p197_band2.png`; `work/images_20261128/p197_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-197 END -->

### Printed page 198

- Scan: PDF page 3, scan idx 2; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 32-64; `sources/french-corrected/fac_body.tex`, lines 32-64.
- English comparison: sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex, lines 32-63, affine conclusion, Chapter III summary, future-work paragraph and Chapters I-II contents.
- Visual reading: Full page and three overlapping enlarged bands read. Checked H^q/H^0, stalk x, membership, bold P with subscript r, polynomial indices 0 and r, Ext superscript q/subscript S, signed infinities, all numbered references, and every contents page number. The French layers agree. The English module term in the contents now follows the supplied glossary; its identity interpretation is recorded with the change.
- Existing corrected-French entries: None on this page.
- New changes: {'English/translation': 1}
- Completed: 2026-11-18 12:34:40 UTC.

<!-- FAC-CONTINUATION-PAGE-198 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 32-64: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 32-64: current printed-page marker block.
- `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex`, lines 1-116: whole-component context; header locates printed pages 197-200.

Reader page accounts (wording retained):

- 2026-11-28 04:03:02 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 2.

Inspected all three bands and both recorded changes; checked the centered dots, H exponents, Ext indices, bold P_r, signed infinities and contents entries.

Explicitly listed reviewed rows: 1, 2306.

Latest row-verdict counts: confirmed 2.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1, 2306: **confirmed**. 2026-11-28 04:03:02 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Band 1 shows the centered ellipsis in K[t_0, ..., t_r]; band 3 prints modules de type fini in the contents. The adopted module of finite type wording agrees with the supplied glossary and preserves the same finite generating surjection.

Exact event references: FAC-20261128-R1 at SECOND_READING.jsonl line 3; FAC-20261128-R2306 at SECOND_READING.jsonl line 4.

Image locators supplied by the reader: `work/images_20261128/p198_band1.png`; `work/images_20261128/p198_band2.png`; `work/images_20261128/p198_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-198 END -->

### Printed page 199

- Scan: PDF page 4, scan idx 3; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 65-110; `sources/french-corrected/fac_body.tex`, lines 65-110.
- English comparison: sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex, lines 63-114, through the first clause of the final paragraph.
- Visual reading: Full page and all three overlapping bands read. Checked the remaining contents entries and page numbers, the numbered definition and italic axioms, all Gothic F and stalk x signs, projection pi, both arrow assignments in axiom II, product and plus signs, the inclusion U subset V, and rho with upper V/lower U. French and English preserve the definitions, quantifiers, domains, and codomains. No new difference found.
- Existing corrected-French entries: None on this page.
- New changes: as-printed 0; corrected 0; English 0.
- Completed: 2026-11-18 12:35:36 UTC.

<!-- FAC-CONTINUATION-PAGE-199 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 65-110: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 65-110: current printed-page marker block.
- `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex`, lines 1-116: whole-component context; header locates printed pages 197-200.

Reader page accounts (wording retained):

- 2026-11-28 04:03:15 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 3.

Read all three bands, including contents and sections 1-2; confirmed the three arrow readings and checked membership, plus, projection and rho indices.

Explicitly listed reviewed rows: 2307, 2308, 2309.

Latest row-verdict counts: confirmed 3.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 2307, 2308, 2309: **confirmed**. 2026-11-28 04:03:15 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Band 2 shows plain right arrows in the stalk assignment, negation, and addition formulas, with no vertical bar at their tails. Their operands and group operations are unchanged.

Exact event references: FAC-20261128-R2307 at SECOND_READING.jsonl line 5; FAC-20261128-R2308 at SECOND_READING.jsonl line 6; FAC-20261128-R2309 at SECOND_READING.jsonl line 7.

Image locators supplied by the reader: `work/images_20261128/p199_band1.png`; `work/images_20261128/p199_band2.png`; `work/images_20261128/p199_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-199 END -->

### Printed page 200

- Scan: PDF page 5, scan idx 4; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 111-145; `sources/french-corrected/fac_body.tex`, lines 111-145.
- English comparison: sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex, lines 114-116; sources/english/components/002_I_1_3_construction_of_sheaves.tex, lines 7-38 and the full footnote at line 23.
- Visual reading: Full page and three enlarged bands read. Compared the local-section statement; every phi upper/lower index in transitivity, stalk formation, the displayed composite and Proposition 1; both iota symbols; all membership and inclusion signs; and the primes and numerical subscripts in footnote 1. Recorded the previously uncorrected missing diaeresis in coincident. Restored the visibly separated footnote structure in both French layers. Three English terminology occurrences now use inductive limit in accordance with the exact glossary entry. The remaining English content agrees with the corrected French.
- Existing corrected-French entries: None on this page.
- New changes: {'corrected/misprint of the original': 1, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/translation': 3}
- Completed: 2026-11-18 12:38:16 UTC.

<!-- FAC-CONTINUATION-PAGE-200 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 111-143: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 111-143: current printed-page marker block.
- `sources/english/components/001_opening_introduction_contents_and_I_1_1_2.tex`, lines 1-116: whole-component context; header locates printed pages 197-200.
- `sources/english/components/002_I_1_3_construction_of_sheaves.tex`, lines 1-54: whole-component context; header locates printed pages 200-201.

Reader page accounts (wording retained):

- 2026-11-28 04:04:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 4.

Read full page in three bands; rechecked all inherited correction entries, amended the three old limit-term decisions, and recorded four exact terminology deltas.

Explicitly listed reviewed rows: 2, 3, 4, 5, 6, 7, 2310, 2933, 2940, 2941, 2942, 2943.

Latest row-verdict counts: amended 3; confirmed 11.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 2, 3, 4, 2310, 2933: **confirmed**. 2026-11-28 04:04:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three bands: coincident lacks the diaeresis; the numbered explanatory definitions sit below the footnote rule; x to phi_x^U(t) has a plain arrow; F_x = lim F_U has unadorned lim. The corrected verb is coïncident, keeping the same subject and statement.

Exact event references: FAC-20261128-R2 at SECOND_READING.jsonl line 8; FAC-20261128-R3 at SECOND_READING.jsonl line 9; FAC-20261128-R4 at SECOND_READING.jsonl line 10; FAC-20261128-R2310 at SECOND_READING.jsonl line 11; FAC-20261128-R2933 at SECOND_READING.jsonl line 12.

Image locators supplied by the reader: `work/images_20261128/p200_band1.png`; `work/images_20261128/p200_band2.png`; `work/images_20261128/p200_band3.png`.

- Rows 5, 6, 7: **amended**. 2026-11-28 04:04:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The visible limite inductive occurrences are retained in French; revision b supplies direct limit in English and filtering for filtrant. Appended terminology deltas supersede the earlier glossary wording; the defining neighborhoods, restrictions and equivalence classes are unchanged.

Exact event references: FAC-20261128-R5 at SECOND_READING.jsonl line 13; FAC-20261128-R6 at SECOND_READING.jsonl line 14; FAC-20261128-R7 at SECOND_READING.jsonl line 15.

Image locators supplied by the reader: `work/images_20261128/p200_band1.png`; `work/images_20261128/p200_band2.png`; `work/images_20261128/p200_band3.png`.

- Rows 2940, 2941, 2942, 2943: **confirmed**. 2026-11-28 04:04:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Rechecked each limite inductive and ordonné filtrant clause against bands 1-3 and the supplied English rule. The replacement terms describe the identical neighborhood order and identical direct-limit classes.

Exact event references: FAC-20261128-R2940 at SECOND_READING.jsonl line 16; FAC-20261128-R2941 at SECOND_READING.jsonl line 17; FAC-20261128-R2942 at SECOND_READING.jsonl line 18; FAC-20261128-R2943 at SECOND_READING.jsonl line 19.

Image locators supplied by the reader: `work/images_20261128/p200_band1.png`; `work/images_20261128/p200_band2.png`; `work/images_20261128/p200_band3.png`.

- Rows 3040: **confirmed**. 2026-11-28 05:27:22 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan italicizes limite inductive; the standard preserves authorial emphasis.

Exact event references: FAC-20261128-R3040 at SECOND_READING.jsonl line 3040.

Image locators supplied by the reader: `FAC_CHECK/evidence/recurrence_p200_emphasis.png`.

- Rows 3041: **confirmed**. 2026-11-28 05:27:22 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Both parenthetical comparisons print resp.; the standard retains this abbreviation.

Exact event references: FAC-20261128-R3041 at SECOND_READING.jsonl line 3041.

Image locators supplied by the reader: `FAC_CHECK/evidence/recurrence_p200_resp.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-001: diplomatic lines 114-114; corrected lines 114-114; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

<!-- FAC-CONTINUATION-PAGE-200 END -->

### Printed page 201

- Scan: PDF page 6, scan idx 5; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 144-168; `sources/french-corrected/fac_body.tex`, lines 144-168.
- English comparison: sources/english/components/002_I_1_3_construction_of_sheaves.tex, lines 38-56; sources/english/components/003_I_1_4_gluing_of_sheaves.tex, lines 7-19 through the existence-proof introduction.
- Visual reading: Full page, three bands, and 3x crops of both coincide occurrences read. The first occurrence lacks its diaeresis; the second has it and was retained exactly. Checked all primed t_i, double subscripts on phi, rho in the example, inverse exponent -1 on eta_j, and the order ij/jk/ik in the cocycle. Rejoined the French statement across the p.200/201 seam and restored the printed run-in heading 4. English sentence meanings and formulas agree. The printed rho in the example is retained: restriction of functions intertwines with restriction of their germ sections under iota, so its mathematical map is determined.
- Existing corrected-French entries: None on this page.
- New changes: {'corrected/misprint of the original': 1, 'as-printed/structure': 2, 'corrected/structure': 2}
- Completed: 2026-11-18 12:40:12 UTC.

<!-- FAC-CONTINUATION-PAGE-201 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 144-168: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 144-168: current printed-page marker block.
- `sources/english/components/002_I_1_3_construction_of_sheaves.tex`, lines 1-54: whole-component context; header locates printed pages 200-201.
- `sources/english/components/003_I_1_4_gluing_of_sheaves.tex`, lines 1-21: whole-component context; header locates printed pages 201-202.

Reader page accounts (wording retained):

- 2026-11-28 04:04:47 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 5.

All bands read and all six page correction rows checked, including the accent, heading join and italic cross-page formula.

Explicitly listed reviewed rows: 8, 9, 10, 11, 12, 1905.

Latest row-verdict counts: confirmed 7.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 8, 9, 10, 11, 12, 1905: **confirmed**. 2026-11-28 04:04:47 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Band 1 distinguishes the first coincide without a diaeresis from the later coïncide. The opening compatibility formula continues the italic statement from page 200 as inline text. Band 2 shows heading 4 and Soit on one line. Footnote placement and unchanged seam markers preserve that continuous statement.

Exact event references: FAC-20261128-R8 at SECOND_READING.jsonl line 20; FAC-20261128-R9 at SECOND_READING.jsonl line 21; FAC-20261128-R10 at SECOND_READING.jsonl line 22; FAC-20261128-R11 at SECOND_READING.jsonl line 23; FAC-20261128-R12 at SECOND_READING.jsonl line 24; FAC-20261128-R1905 at SECOND_READING.jsonl line 25.

Image locators supplied by the reader: `work/images_20261128/p201_band1.png`; `work/images_20261128/p201_band2.png`; `work/images_20261128/p201_band3.png`.

- Rows 3042: **confirmed**. 2026-11-28 05:27:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The operative word restriction is italic in the scan; italicize its existing English predicate without rewriting the sentence.

Exact event references: FAC-20261128-R3042 at SECOND_READING.jsonl line 3042.

Image locators supplied by the reader: `FAC_CHECK/evidence/recurrence_p201_emphasis.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-002: diplomatic lines 147-147; corrected lines 147-147; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

<!-- FAC-CONTINUATION-PAGE-201 END -->

### Printed page 202

- Scan: PDF page 7, scan idx 6; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 169-195; `sources/french-corrected/fac_body.tex`, lines 169-195.
- English comparison: components/003_I_1_4_gluing_of_sheaves.tex lines 19-21; components/004_I_1_5_extension_and_restriction.tex lines 7-29; components/005_I_1_6_sheaves_of_rings_and_modules.tex line 9 through the opening clause.
- Visual reading: Read the full page and three enlarged overlapping bands; additionally enlarged the gluing index and reversed restriction arrow. Checked all k,j,i indices, theta compositions, rho and phi variance, the primes of s, membership signs, the diaeresis in coïncident, Gothic F and G, the closedness hypothesis and extension by zero. Restored both run-in numbered headings. Removed two editorial English footnotes absent from the author text; their reasons are retained by the correction verdicts and the separate notes.
- Existing corrected-French entries: FAC-FR-C0001 confirmed: evaluation to Gamma(U,F_i) and its inverse are explicitly checked. FAC-FR-C0002 confirmed: restriction is precomposition by U to V, hence F_V to F_U. Printed forms remain in the as-printed layer.
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2, 'English/translation': 2}
- Completed: 2026-11-18 12:44:50 UTC.

Notation addition (page 203): Gothic sheaves A,F,G,H use `\mathfrak{...}` in all layers; the printed integer sheaf uses bold upright `\mathbf{Z}`. Script commands inherited in this page are transcription deviations, with the same stalks and identity maps throughout.

<!-- FAC-CONTINUATION-PAGE-202 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 169-195: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 169-195: current printed-page marker block.
- `sources/english/components/003_I_1_4_gluing_of_sheaves.tex`, lines 1-21: whole-component context; header locates printed pages 201-202.
- `sources/english/components/004_I_1_5_extension_and_restriction.tex`, lines 1-29: whole-component context; header locates printed pages 202-202.
- `sources/english/components/005_I_1_6_sheaves_of_rings_and_modules.tex`, lines 1-21: whole-component context; header locates printed pages 202-203.

Reader page accounts (wording retained):

- 2026-11-28 04:05:37 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 6.

All bands and eight rows inspected. Both inherited corrected-French differences confirmed by their explicit projection/inverse and restriction maps; check events appended.

Explicitly listed reviewed rows: 13, 14, 15, 16, 17, 18, 2311, 2312.

Additional reader-supplied fields:

```json
{
  "existing_corrections": "Gamma(U_i,F_i) to Gamma(U,F_i); restriction F_U to F_V corrected to F_V to F_U."
}
```

Latest row-verdict counts: confirmed 8.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 13, 14, 15, 16, 17, 18, 2311, 2312: **confirmed**. 2026-11-28 04:05:37 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three enlarged bands show inline starts for headings 5 and 6, no printed editorial footnotes, a short restriction arrow in Proposition 5, and a plain arrow in x to s(x). Existing corrected-French emendations were also read: the gluing component s_i is defined on U intersect U_i = U, and restriction sends sections on V to sections on U for U contained in V.

Exact event references: FAC-20261128-R13 at SECOND_READING.jsonl line 26; FAC-20261128-R14 at SECOND_READING.jsonl line 27; FAC-20261128-R15 at SECOND_READING.jsonl line 28; FAC-20261128-R16 at SECOND_READING.jsonl line 29; FAC-20261128-R17 at SECOND_READING.jsonl line 30; FAC-20261128-R18 at SECOND_READING.jsonl line 31; FAC-20261128-R2311 at SECOND_READING.jsonl line 32; FAC-20261128-R2312 at SECOND_READING.jsonl line 33.

Image locators supplied by the reader: `work/images_20261128/p202_band1.png`; `work/images_20261128/p202_band2.png`; `work/images_20261128/p202_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-003: diplomatic lines 170-170; corrected lines 170-170; original C IDs: FAC-FR-C0001.
  Association: exact region bytes on the same printed page.

```json
[["_i", ""]]
```

- FR-DIFF-004: diplomatic lines 190-190; corrected lines 190-190; original C IDs: FAC-FR-C0002.
  Association: exact region bytes on the same printed page.

```json
[["U", "V"], ["V", "U"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0001: confirmed. - Existing corrected-French entries: FAC-FR-C0001 confirmed: evaluation to Gamma(U,F_i) and its inverse are explicitly checked. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 318.

- FAC-FR-C0002: confirmed. FAC-FR-C0002 confirmed: restriction is precomposition by U to V, hence F_V to F_U. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 318.

<!-- FAC-CONTINUATION-PAGE-202 END -->

### Printed page 203

- Scan: PDF page 8, scan idx 7; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 196-222; `sources/french-corrected/fac_body.tex`, lines 196-222.
- English comparison: components/005_I_1_6_sheaves_of_rings_and_modules.tex lines 9-23; components/006_I_1_7_subsheaf_and_quotient_sheaf.tex lines 7-24 through the no. 3 reference.
- Visual reading: Full page and three enlarged bands read line by line, with larger accent/alphabet and integer/heading crops. Corrected script-for-Gothic alphabet substitutions, the omitted grave on à valeurs, the weight of both Z symbols, and the bold run-in heading 7. All restriction indices, psi/phi compatibility, membership signs, the prime on (b′), quotient subscripts and inclusions match the image. The multiplication and module formulas and every English sentence were compared with corrected French; no mathematical emendation was needed.
- Existing corrected-French entries: No corrected-French emendation on this page. Existing transcription repairs T0001-T0007 confirmed visually as membership signs, not epsilon letters.
- New changes: {'as-printed/reading': 13, 'as-printed/structure': 1, 'corrected/reading': 13, 'corrected/structure': 1, 'English/reading': 12}
- Completed: 2026-11-18 12:46:34 UTC.

<!-- FAC-CONTINUATION-PAGE-203 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 196-222: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 196-222: current printed-page marker block.
- `sources/english/components/005_I_1_6_sheaves_of_rings_and_modules.tex`, lines 1-21: whole-component context; header locates printed pages 202-203.
- `sources/english/components/006_I_1_7_subsheaf_and_quotient_sheaf.tex`, lines 1-36: whole-component context; header locates printed pages 203-204.

Reader page accounts (wording retained):

- 2026-11-28 04:06:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 7.

Read all bands and every page correction row; Gothic alphabets, bold Z, grave accent, heading join, inline compatibility and low product dots confirmed.

Explicitly listed reviewed rows: 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 1906, 2313, 2314, 2315.

Latest row-verdict counts: confirmed 44.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 1906, 2313, 2314, 2315: **confirmed**. 2026-11-28 04:06:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three enlarged bands inspected. The sheaf/ring/module letters A,F,G,H have the Gothic forms used in the replacements, the two integer Z symbols are bold upright, à valeurs carries its grave accent, and heading 7 runs into Soient. The module compatibility formula is inline, and the two action arrows and product dots are printed with the plain arrow and low dot used in the current sources.

Exact event references: FAC-20261128-R19 at SECOND_READING.jsonl line 34; FAC-20261128-R20 at SECOND_READING.jsonl line 35; FAC-20261128-R21 at SECOND_READING.jsonl line 36; FAC-20261128-R22 at SECOND_READING.jsonl line 37; FAC-20261128-R23 at SECOND_READING.jsonl line 38; FAC-20261128-R24 at SECOND_READING.jsonl line 39; FAC-20261128-R25 at SECOND_READING.jsonl line 40; FAC-20261128-R26 at SECOND_READING.jsonl line 41; FAC-20261128-R27 at SECOND_READING.jsonl line 42; FAC-20261128-R28 at SECOND_READING.jsonl line 43; FAC-20261128-R29 at SECOND_READING.jsonl line 44; FAC-20261128-R30 at SECOND_READING.jsonl line 45; FAC-20261128-R31 at SECOND_READING.jsonl line 46; FAC-20261128-R32 at SECOND_READING.jsonl line 47; FAC-20261128-R33 at SECOND_READING.jsonl line 48; FAC-20261128-R34 at SECOND_READING.jsonl line 49; FAC-20261128-R35 at SECOND_READING.jsonl line 50; FAC-20261128-R36 at SECOND_READING.jsonl line 51; FAC-20261128-R37 at SECOND_READING.jsonl line 52; FAC-20261128-R38 at SECOND_READING.jsonl line 53; FAC-20261128-R39 at SECOND_READING.jsonl line 54; FAC-20261128-R40 at SECOND_READING.jsonl line 55; FAC-20261128-R41 at SECOND_READING.jsonl line 56; FAC-20261128-R42 at SECOND_READING.jsonl line 57; FAC-20261128-R43 at SECOND_READING.jsonl line 58; FAC-20261128-R44 at SECOND_READING.jsonl line 59; FAC-20261128-R45 at SECOND_READING.jsonl line 60; FAC-20261128-R46 at SECOND_READING.jsonl line 61; FAC-20261128-R47 at SECOND_READING.jsonl line 62; FAC-20261128-R48 at SECOND_READING.jsonl line 63; FAC-20261128-R49 at SECOND_READING.jsonl line 64; FAC-20261128-R50 at SECOND_READING.jsonl line 65; FAC-20261128-R51 at SECOND_READING.jsonl line 66; FAC-20261128-R52 at SECOND_READING.jsonl line 67; FAC-20261128-R53 at SECOND_READING.jsonl line 68; FAC-20261128-R54 at SECOND_READING.jsonl line 69; FAC-20261128-R55 at SECOND_READING.jsonl line 70; FAC-20261128-R56 at SECOND_READING.jsonl line 71; FAC-20261128-R57 at SECOND_READING.jsonl line 72; FAC-20261128-R58 at SECOND_READING.jsonl line 73; FAC-20261128-R1906 at SECOND_READING.jsonl line 74; FAC-20261128-R2313 at SECOND_READING.jsonl line 75; FAC-20261128-R2314 at SECOND_READING.jsonl line 76; FAC-20261128-R2315 at SECOND_READING.jsonl line 77.

Image locators supplied by the reader: `work/images_20261128/p203_band1.png`; `work/images_20261128/p203_band2.png`; `work/images_20261128/p203_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-203 END -->

### Printed page 204

- Scan: PDF page 9, scan idx 8; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 223-250; `sources/french-corrected/fac_body.tex`, lines 223-250.
- English comparison: components/006_I_1_7_subsheaf_and_quotient_sheaf.tex lines 24-40 after the colon; components/007_I_1_8_homomorphisms.tex lines 7-27.
- Visual reading: Full page and three enlarged bands checked, with additional crops for omitted stalk subscripts and the unaccented coincide. Restored the Gothic A,F,G,H alphabet, bold run-in heading 8 and the corrected-only diaeresis. Removed the editorial English footnote explaining C0003; the mathematical correction itself remains. Verified all kernel/image signs, membership symbols, inverse exponent, restriction indices, displayed exact sequences and reference 24. English paragraphs preserve the author’s stated local and global qualifications.
- Existing corrected-French entries: FAC-FR-C0003 confirmed by the printed omission and the canonical inclusions of kernel and image in the source and target stalk modules. Existing transcription repairs T0008-T0010 confirmed as membership signs.
- New changes: {'English/translation': 1, 'as-printed/reading': 10, 'corrected/reading': 10, 'English/reading': 14, 'as-printed/structure': 1, 'corrected/structure': 1, 'corrected/misprint of the original': 1}
- Completed: 2026-11-18 12:47:47 UTC.

<!-- FAC-CONTINUATION-PAGE-204 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 223-250: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 223-250: current printed-page marker block.
- `sources/english/components/006_I_1_7_subsheaf_and_quotient_sheaf.tex`, lines 1-36: whole-component context; header locates printed pages 203-204.
- `sources/english/components/007_I_1_8_homomorphisms.tex`, lines 1-28: whole-component context; header locates printed pages 204-205.

Reader page accounts (wording retained):

- 2026-11-28 04:07:09 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 8.

All page rows rechecked. Current French differences are the omitted stalk subscripts in Proposition 7 and the missing diaeresis, both retained with their existing reasons. Intermediate display-grouping operations are historical; current aligned arrays checked.

Explicitly listed reviewed rows: 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 1907, 1908, 1909, 1910, 1911, 1913, 1914, 2316, 2317, 2318, 2320, 2321, 2322.

Additional reader-supplied fields:

```json
{
  "existing_corrections": "F and G in the stalk argument corrected to F_x and G_x; coincide corrected to coïncide."
}
```

Latest row-verdict counts: confirmed 51.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 1907, 1908, 1909, 1910, 1911, 1913, 1914, 2316, 2317, 2318, 2320, 2321, 2322: **confirmed**. 2026-11-28 05:28:05 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three bands and the new 2x accent crop. A,F,G,H are Gothic throughout these exact replacements; heading 8 runs into Soient. Both opening formulas are inline; the terminal exact sequences are one aligned two-row block with short arrows. The intervening blank line introduced by grouping was removed by rows 1913-1914; the final array preserves printed alignment. The enlarged word in the exact-sequence paragraph is coincide: the i carries a single dot and no diaeresis. The as-printed layer retains coincide; the corrected French spelling is coïncide. This clarification supersedes the earlier garbled description of the same crop. Proposition 7 visibly omits x on F and G, whereas N_x and I_x are respectively submodules of F_x and G_x via the kernel inclusion and image inclusion.

Exact event references: FAC-20261128-R59 at SECOND_READING.jsonl line 3045; FAC-20261128-R60 at SECOND_READING.jsonl line 3046; FAC-20261128-R61 at SECOND_READING.jsonl line 3047; FAC-20261128-R62 at SECOND_READING.jsonl line 3048; FAC-20261128-R63 at SECOND_READING.jsonl line 3049; FAC-20261128-R64 at SECOND_READING.jsonl line 3050; FAC-20261128-R65 at SECOND_READING.jsonl line 3051; FAC-20261128-R66 at SECOND_READING.jsonl line 3052; FAC-20261128-R67 at SECOND_READING.jsonl line 3053; FAC-20261128-R68 at SECOND_READING.jsonl line 3054; FAC-20261128-R69 at SECOND_READING.jsonl line 3055; FAC-20261128-R70 at SECOND_READING.jsonl line 3056; FAC-20261128-R71 at SECOND_READING.jsonl line 3057; FAC-20261128-R72 at SECOND_READING.jsonl line 3058; FAC-20261128-R73 at SECOND_READING.jsonl line 3059; FAC-20261128-R74 at SECOND_READING.jsonl line 3060; FAC-20261128-R75 at SECOND_READING.jsonl line 3061; FAC-20261128-R76 at SECOND_READING.jsonl line 3062; FAC-20261128-R77 at SECOND_READING.jsonl line 3063; FAC-20261128-R78 at SECOND_READING.jsonl line 3064; FAC-20261128-R79 at SECOND_READING.jsonl line 3065; FAC-20261128-R80 at SECOND_READING.jsonl line 3066; FAC-20261128-R81 at SECOND_READING.jsonl line 3067; FAC-20261128-R82 at SECOND_READING.jsonl line 3068; FAC-20261128-R83 at SECOND_READING.jsonl line 3069; FAC-20261128-R84 at SECOND_READING.jsonl line 3070; FAC-20261128-R85 at SECOND_READING.jsonl line 3071; FAC-20261128-R86 at SECOND_READING.jsonl line 3072; FAC-20261128-R87 at SECOND_READING.jsonl line 3073; FAC-20261128-R88 at SECOND_READING.jsonl line 3074; FAC-20261128-R89 at SECOND_READING.jsonl line 3075; FAC-20261128-R90 at SECOND_READING.jsonl line 3076; FAC-20261128-R91 at SECOND_READING.jsonl line 3077; FAC-20261128-R92 at SECOND_READING.jsonl line 3078; FAC-20261128-R93 at SECOND_READING.jsonl line 3079; FAC-20261128-R94 at SECOND_READING.jsonl line 3080; FAC-20261128-R95 at SECOND_READING.jsonl line 3081; FAC-20261128-R96 at SECOND_READING.jsonl line 3082; FAC-20261128-R1907 at SECOND_READING.jsonl line 3083; FAC-20261128-R1908 at SECOND_READING.jsonl line 3084; FAC-20261128-R1909 at SECOND_READING.jsonl line 3085; FAC-20261128-R1910 at SECOND_READING.jsonl line 3086; FAC-20261128-R1911 at SECOND_READING.jsonl line 3087; FAC-20261128-R1913 at SECOND_READING.jsonl line 3088; FAC-20261128-R1914 at SECOND_READING.jsonl line 3089; FAC-20261128-R2316 at SECOND_READING.jsonl line 3090; FAC-20261128-R2317 at SECOND_READING.jsonl line 3091; FAC-20261128-R2318 at SECOND_READING.jsonl line 3092; FAC-20261128-R2320 at SECOND_READING.jsonl line 3093; FAC-20261128-R2321 at SECOND_READING.jsonl line 3094; FAC-20261128-R2322 at SECOND_READING.jsonl line 3095.

Image locators supplied by the reader: `work/images_20261128/p204_band1.png`; `work/images_20261128/p204_band2.png`; `work/images_20261128/p204_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-005: diplomatic lines 238-238; corrected lines 238-238; original C IDs: FAC-FR-C0003.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "_x"], ["", "_x"]]
```

- FR-DIFF-006: diplomatic lines 240-240; corrected lines 240-240; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0003: confirmed. - Existing corrected-French entries: FAC-FR-C0003 confirmed by the printed omission and the canonical inclusions of kernel and image in the source and target stalk modules. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 489.

<!-- FAC-CONTINUATION-PAGE-204 END -->

### Printed page 205

- Scan: PDF page 10, scan idx 9; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 251-269; `sources/french-corrected/fac_body.tex`, lines 251-269.
- English comparison: components/007_I_1_8_homomorphisms.tex lines 29-33; components/008_I_1_9_direct_sum.tex lines 7-11; components/009_I_1_10_tensor_product.tex lines 7-31 through Finally.
- Visual reading: Full page and three enlarged bands read; the formés detail was enlarged again. Checked every direct-sum and tensor-product alphabet, lower ring labels, stalk subscripts, i indices, exponent p, limits indexed by x in U, transition-map variance and references [6] Chap. II §2 / Chap. VI Exer. 18. Restored Gothic alphabets and bold run-in headings 9 and 10. Applied the supplied glossary’s inductive limit in two English occurrences. The finite sums and all stated constructions have the same source objects and maps.
- Existing corrected-French entries: FAC-FR-C0004 confirmed: the print has formés; its participle qualifies the feminine singular partie, requiring formée in corrected French. The underlying subset is explicitly the pairs with equal projection and is unchanged.
- New changes: {'as-printed/reading': 8, 'corrected/reading': 8, 'as-printed/structure': 2, 'corrected/structure': 2, 'English/reading': 16, 'English/translation': 2}
- Completed: 2026-11-18 12:49:01 UTC.

<!-- FAC-CONTINUATION-PAGE-205 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 251-269: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 251-269: current printed-page marker block.
- `sources/english/components/007_I_1_8_homomorphisms.tex`, lines 1-28: whole-component context; header locates printed pages 204-205.
- `sources/english/components/008_I_1_9_direct_sum.tex`, lines 1-11: whole-component context; header locates printed pages 205-205.
- `sources/english/components/009_I_1_10_tensor_product.tex`, lines 1-57: whole-component context; header locates printed pages 205-206.

Reader page accounts (wording retained):

- 2026-11-28 04:07:37 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 9.

All bands and correction entries reviewed. Restored direct-limit terminology at both occurrences. Retained the original formés and corrected formée in their respective layers.

Explicitly listed reviewed rows: 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 1912, 1915, 1916, 2319, 2323, 2324, 2325, 2326, 2327, 2328, 2329, 2330, 2331, 2332, 2333, 133, 134, 2944, 2945.

Additional reader-supplied fields:

```json
{
  "existing_corrections": "formés to formée agrees with partie."
}
```

Latest row-verdict counts: amended 2; confirmed 53.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 1912, 1915, 1916, 2319, 2323, 2324, 2325, 2326, 2327, 2328, 2329, 2330, 2331, 2332, 2333: **confirmed**. 2026-11-28 04:07:37 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three bands: Gothic A,F,G,H throughout; inline starts for headings 9 and 10; the square identity, tensor-section map and final lim expression run inline. All three sums have the large glyph and no index underneath or beside them; the assignment arrows are plain. The final lim notation has side conditions x in U, no arrow adornment, no extra parentheses. The print has formés with partie as antecedent; corrected formée restores agreement.

Exact event references: FAC-20261128-R97 at SECOND_READING.jsonl line 129; FAC-20261128-R98 at SECOND_READING.jsonl line 130; FAC-20261128-R99 at SECOND_READING.jsonl line 131; FAC-20261128-R100 at SECOND_READING.jsonl line 132; FAC-20261128-R101 at SECOND_READING.jsonl line 133; FAC-20261128-R102 at SECOND_READING.jsonl line 134; FAC-20261128-R103 at SECOND_READING.jsonl line 135; FAC-20261128-R104 at SECOND_READING.jsonl line 136; FAC-20261128-R105 at SECOND_READING.jsonl line 137; FAC-20261128-R106 at SECOND_READING.jsonl line 138; FAC-20261128-R107 at SECOND_READING.jsonl line 139; FAC-20261128-R108 at SECOND_READING.jsonl line 140; FAC-20261128-R109 at SECOND_READING.jsonl line 141; FAC-20261128-R110 at SECOND_READING.jsonl line 142; FAC-20261128-R111 at SECOND_READING.jsonl line 143; FAC-20261128-R112 at SECOND_READING.jsonl line 144; FAC-20261128-R113 at SECOND_READING.jsonl line 145; FAC-20261128-R114 at SECOND_READING.jsonl line 146; FAC-20261128-R115 at SECOND_READING.jsonl line 147; FAC-20261128-R116 at SECOND_READING.jsonl line 148; FAC-20261128-R117 at SECOND_READING.jsonl line 149; FAC-20261128-R118 at SECOND_READING.jsonl line 150; FAC-20261128-R119 at SECOND_READING.jsonl line 151; FAC-20261128-R120 at SECOND_READING.jsonl line 152; FAC-20261128-R121 at SECOND_READING.jsonl line 153; FAC-20261128-R122 at SECOND_READING.jsonl line 154; FAC-20261128-R123 at SECOND_READING.jsonl line 155; FAC-20261128-R124 at SECOND_READING.jsonl line 156; FAC-20261128-R125 at SECOND_READING.jsonl line 157; FAC-20261128-R126 at SECOND_READING.jsonl line 158; FAC-20261128-R127 at SECOND_READING.jsonl line 159; FAC-20261128-R128 at SECOND_READING.jsonl line 160; FAC-20261128-R129 at SECOND_READING.jsonl line 161; FAC-20261128-R130 at SECOND_READING.jsonl line 162; FAC-20261128-R131 at SECOND_READING.jsonl line 163; FAC-20261128-R132 at SECOND_READING.jsonl line 164; FAC-20261128-R1912 at SECOND_READING.jsonl line 165; FAC-20261128-R1915 at SECOND_READING.jsonl line 166; FAC-20261128-R1916 at SECOND_READING.jsonl line 167; FAC-20261128-R2319 at SECOND_READING.jsonl line 168; FAC-20261128-R2323 at SECOND_READING.jsonl line 169; FAC-20261128-R2324 at SECOND_READING.jsonl line 170; FAC-20261128-R2325 at SECOND_READING.jsonl line 171; FAC-20261128-R2326 at SECOND_READING.jsonl line 172; FAC-20261128-R2327 at SECOND_READING.jsonl line 173; FAC-20261128-R2328 at SECOND_READING.jsonl line 174; FAC-20261128-R2329 at SECOND_READING.jsonl line 175; FAC-20261128-R2330 at SECOND_READING.jsonl line 176; FAC-20261128-R2331 at SECOND_READING.jsonl line 177; FAC-20261128-R2332 at SECOND_READING.jsonl line 178; FAC-20261128-R2333 at SECOND_READING.jsonl line 179.

Image locators supplied by the reader: `work/images_20261128/p205_band1.png`; `work/images_20261128/p205_band2.png`; `work/images_20261128/p205_band3.png`.

- Rows 133, 134: **amended**. 2026-11-28 04:07:37 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Revision-b English direct limit(s) supersedes the older glossary choice inductive limit(s); corresponding exact deltas appended after scan rereading.

Exact event references: FAC-20261128-R133 at SECOND_READING.jsonl line 180; FAC-20261128-R134 at SECOND_READING.jsonl line 181.

Image locators supplied by the reader: `work/images_20261128/p205_band1.png`; `work/images_20261128/p205_band2.png`; `work/images_20261128/p205_band3.png`.

- Rows 2944, 2945: **confirmed**. 2026-11-28 04:07:37 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Re-read the two limite(s) inductive(s) clauses in bands 1 and 3; direct limit(s) is the supplied English standard and preserves the identical quotient classes and structure maps.

Exact event references: FAC-20261128-R2944 at SECOND_READING.jsonl line 182; FAC-20261128-R2945 at SECOND_READING.jsonl line 183.

Image locators supplied by the reader: `work/images_20261128/p205_band1.png`; `work/images_20261128/p205_band2.png`; `work/images_20261128/p205_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-007: diplomatic lines 256-256; corrected lines 256-256; original C IDs: FAC-FR-C0004.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["s", "e"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0004: confirmed. - Existing corrected-French entries: FAC-FR-C0004 confirmed: the print has formés; its participle qualifies the feminine singular partie, requiring formée in corrected French. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 607.

<!-- FAC-CONTINUATION-PAGE-205 END -->

### Printed page 206

- Scan: PDF page 11, scan idx 10; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 270-310; `sources/french-corrected/fac_body.tex`, lines 270-310.
- English comparison: components/009_I_1_10_tensor_product.tex lines 31-65 beginning after Finally; components/010_I_1_11_and_I_2_12_definitions.tex lines 7-25.
- Visual reading: Full page and three enlarged bands compared. Checked single/double primes on F, the primes on G, tensor ring subscripts, four canonical isomorphisms, K in associativity, Hom stalk subscripts, rho and contravariance in phi, and reference 14. Printed Hom is upright roman without an underline. Restored Gothic alphabets and bold run-in heading 11. English content and specified maps agree with corrected French; no mathematical emendation found. A helper stopped safely on a repeated TeX fragment; its location logic was tightened and the remaining edits completed. Page 207 had been pre-rendered and its text packet emitted before this record, but its image comparison had not begun.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 12, 'corrected/reading': 12, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 25}
- Completed: 2026-11-18 12:50:16 UTC.

<!-- FAC-CONTINUATION-PAGE-206 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 270-310: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 270-310: current printed-page marker block.
- `sources/english/components/009_I_1_10_tensor_product.tex`, lines 1-57: whole-component context; header locates printed pages 205-206.
- `sources/english/components/010_I_1_11_and_I_2_12_definitions.tex`, lines 1-98: whole-component context; header locates printed pages 206-208.

Reader page accounts (wording retained):

- 2026-11-28 04:07:55 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 10.

All correction rows and four isomorphism signs inspected, including the primes and subscript x in the Hom stalk map.

Explicitly listed reviewed rows: 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 1899, 2334, 2335, 2336, 2337.

Latest row-verdict counts: confirmed 56.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 1899, 2334, 2335, 2336, 2337: **confirmed**. 2026-11-28 04:07:54 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three bands read. The tensor and Hom formulas show the Gothic A,F,G,H,K letters, short arrows, and four two-wave isomorphism glyphs encoded by approx. The source and target primes in the exact sequences and Hom map agree with the scan. Heading 11 is bold and shares its final printed line with Soient. No difference between the current French layers on this page.

Exact event references: FAC-20261128-R135 at SECOND_READING.jsonl line 184; FAC-20261128-R136 at SECOND_READING.jsonl line 185; FAC-20261128-R137 at SECOND_READING.jsonl line 186; FAC-20261128-R138 at SECOND_READING.jsonl line 187; FAC-20261128-R139 at SECOND_READING.jsonl line 188; FAC-20261128-R140 at SECOND_READING.jsonl line 189; FAC-20261128-R141 at SECOND_READING.jsonl line 190; FAC-20261128-R142 at SECOND_READING.jsonl line 191; FAC-20261128-R143 at SECOND_READING.jsonl line 192; FAC-20261128-R144 at SECOND_READING.jsonl line 193; FAC-20261128-R145 at SECOND_READING.jsonl line 194; FAC-20261128-R146 at SECOND_READING.jsonl line 195; FAC-20261128-R147 at SECOND_READING.jsonl line 196; FAC-20261128-R148 at SECOND_READING.jsonl line 197; FAC-20261128-R149 at SECOND_READING.jsonl line 198; FAC-20261128-R150 at SECOND_READING.jsonl line 199; FAC-20261128-R151 at SECOND_READING.jsonl line 200; FAC-20261128-R152 at SECOND_READING.jsonl line 201; FAC-20261128-R153 at SECOND_READING.jsonl line 202; FAC-20261128-R154 at SECOND_READING.jsonl line 203; FAC-20261128-R155 at SECOND_READING.jsonl line 204; FAC-20261128-R156 at SECOND_READING.jsonl line 205; FAC-20261128-R157 at SECOND_READING.jsonl line 206; FAC-20261128-R158 at SECOND_READING.jsonl line 207; FAC-20261128-R159 at SECOND_READING.jsonl line 208; FAC-20261128-R160 at SECOND_READING.jsonl line 209; FAC-20261128-R161 at SECOND_READING.jsonl line 210; FAC-20261128-R162 at SECOND_READING.jsonl line 211; FAC-20261128-R163 at SECOND_READING.jsonl line 212; FAC-20261128-R164 at SECOND_READING.jsonl line 213; FAC-20261128-R165 at SECOND_READING.jsonl line 214; FAC-20261128-R166 at SECOND_READING.jsonl line 215; FAC-20261128-R167 at SECOND_READING.jsonl line 216; FAC-20261128-R168 at SECOND_READING.jsonl line 217; FAC-20261128-R169 at SECOND_READING.jsonl line 218; FAC-20261128-R170 at SECOND_READING.jsonl line 219; FAC-20261128-R171 at SECOND_READING.jsonl line 220; FAC-20261128-R172 at SECOND_READING.jsonl line 221; FAC-20261128-R173 at SECOND_READING.jsonl line 222; FAC-20261128-R174 at SECOND_READING.jsonl line 223; FAC-20261128-R175 at SECOND_READING.jsonl line 224; FAC-20261128-R176 at SECOND_READING.jsonl line 225; FAC-20261128-R177 at SECOND_READING.jsonl line 226; FAC-20261128-R178 at SECOND_READING.jsonl line 227; FAC-20261128-R179 at SECOND_READING.jsonl line 228; FAC-20261128-R180 at SECOND_READING.jsonl line 229; FAC-20261128-R181 at SECOND_READING.jsonl line 230; FAC-20261128-R182 at SECOND_READING.jsonl line 231; FAC-20261128-R183 at SECOND_READING.jsonl line 232; FAC-20261128-R184 at SECOND_READING.jsonl line 233; FAC-20261128-R185 at SECOND_READING.jsonl line 234; FAC-20261128-R1899 at SECOND_READING.jsonl line 235; FAC-20261128-R2334 at SECOND_READING.jsonl line 236; FAC-20261128-R2335 at SECOND_READING.jsonl line 237; FAC-20261128-R2336 at SECOND_READING.jsonl line 238; FAC-20261128-R2337 at SECOND_READING.jsonl line 239.

Image locators supplied by the reader: `work/images_20261128/p206_band1.png`; `work/images_20261128/p206_band2.png`; `work/images_20261128/p206_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-206 END -->

### Printed page 207

- Scan: PDF page 12, scan idx 11; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 311-350; `sources/french-corrected/fac_body.tex`, lines 311-350.
- English comparison: components/010_I_1_11_and_I_2_12_definitions.tex lines 27-83.
- Visual reading: Read full image and all three enlarged bands. Checked the initial exact sequence and Hom variance, all single/double primes, the three canonical isomorphisms, the section-2 assumptions, sums with upper limits i=p and j=p, p/q indices, the relation sheaf R, canonical basis formulas, definition 1, proposition 1 and its finite-neighborhood proof. Restored Gothic letters and the printed heading structures. The English states the same definitions and proof, with finite type terminology agreeing with the glossary.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 12, 'corrected/reading': 12, 'as-printed/structure': 2, 'corrected/structure': 2, 'English/reading': 18}
- Completed: 2026-11-18 12:50:56 UTC.

<!-- FAC-CONTINUATION-PAGE-207 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 311-351: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 311-351: current printed-page marker block.
- `sources/english/components/010_I_1_11_and_I_2_12_definitions.tex`, lines 1-98: whole-component context; header locates printed pages 206-208.

Reader page accounts (wording retained):

- 2026-11-28 04:10:42 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 11.

All listed operations and earlier readings confirmed against the newly rendered page; French layers have no current difference.

Explicitly listed reviewed rows: 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 1900, 1917, 1918, 1919, 1920, 1921, 2338, 2339, 2340, 2341, 2342, 2343, 2345, 2346, 2347, 2348, 2349, 2350, 2351, 2352, 2353, 2354, 2355, 2356, 2357.

Latest row-verdict counts: confirmed 71.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 1900, 1917, 1918, 1919, 1920, 1921, 2338, 2339, 2340, 2341, 2342, 2343, 2345, 2346, 2347, 2348, 2349, 2350, 2351, 2352, 2353, 2354, 2355, 2356, 2357: **confirmed**. 2026-11-28 04:10:41 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three 400-dpi bands show the Gothic A,F,G,R, the three two-wave isomorphism signs, the opening inline exact sequence and Hom(A,G) formula, the paired displayed direct-sum identities, centered ellipses, and full-size sums with complete i=p or j=p bounds at the right. Section 2 is centered; heading 12 runs into Soit. Current French layers agree.

Exact event references: FAC-20261128-R186 at SECOND_READING.jsonl line 240; FAC-20261128-R187 at SECOND_READING.jsonl line 241; FAC-20261128-R188 at SECOND_READING.jsonl line 242; FAC-20261128-R189 at SECOND_READING.jsonl line 243; FAC-20261128-R190 at SECOND_READING.jsonl line 244; FAC-20261128-R191 at SECOND_READING.jsonl line 245; FAC-20261128-R192 at SECOND_READING.jsonl line 246; FAC-20261128-R193 at SECOND_READING.jsonl line 247; FAC-20261128-R194 at SECOND_READING.jsonl line 248; FAC-20261128-R195 at SECOND_READING.jsonl line 249; FAC-20261128-R196 at SECOND_READING.jsonl line 250; FAC-20261128-R197 at SECOND_READING.jsonl line 251; FAC-20261128-R198 at SECOND_READING.jsonl line 252; FAC-20261128-R199 at SECOND_READING.jsonl line 253; FAC-20261128-R200 at SECOND_READING.jsonl line 254; FAC-20261128-R201 at SECOND_READING.jsonl line 255; FAC-20261128-R202 at SECOND_READING.jsonl line 256; FAC-20261128-R203 at SECOND_READING.jsonl line 257; FAC-20261128-R204 at SECOND_READING.jsonl line 258; FAC-20261128-R205 at SECOND_READING.jsonl line 259; FAC-20261128-R206 at SECOND_READING.jsonl line 260; FAC-20261128-R207 at SECOND_READING.jsonl line 261; FAC-20261128-R208 at SECOND_READING.jsonl line 262; FAC-20261128-R209 at SECOND_READING.jsonl line 263; FAC-20261128-R210 at SECOND_READING.jsonl line 264; FAC-20261128-R211 at SECOND_READING.jsonl line 265; FAC-20261128-R212 at SECOND_READING.jsonl line 266; FAC-20261128-R213 at SECOND_READING.jsonl line 267; FAC-20261128-R214 at SECOND_READING.jsonl line 268; FAC-20261128-R215 at SECOND_READING.jsonl line 269; FAC-20261128-R216 at SECOND_READING.jsonl line 270; FAC-20261128-R217 at SECOND_READING.jsonl line 271; FAC-20261128-R218 at SECOND_READING.jsonl line 272; FAC-20261128-R219 at SECOND_READING.jsonl line 273; FAC-20261128-R220 at SECOND_READING.jsonl line 274; FAC-20261128-R221 at SECOND_READING.jsonl line 275; FAC-20261128-R222 at SECOND_READING.jsonl line 276; FAC-20261128-R223 at SECOND_READING.jsonl line 277; FAC-20261128-R224 at SECOND_READING.jsonl line 278; FAC-20261128-R225 at SECOND_READING.jsonl line 279; FAC-20261128-R226 at SECOND_READING.jsonl line 280; FAC-20261128-R227 at SECOND_READING.jsonl line 281; FAC-20261128-R228 at SECOND_READING.jsonl line 282; FAC-20261128-R229 at SECOND_READING.jsonl line 283; FAC-20261128-R230 at SECOND_READING.jsonl line 284; FAC-20261128-R231 at SECOND_READING.jsonl line 285; FAC-20261128-R1900 at SECOND_READING.jsonl line 286; FAC-20261128-R1917 at SECOND_READING.jsonl line 287; FAC-20261128-R1918 at SECOND_READING.jsonl line 288; FAC-20261128-R1919 at SECOND_READING.jsonl line 289; FAC-20261128-R1920 at SECOND_READING.jsonl line 290; FAC-20261128-R1921 at SECOND_READING.jsonl line 291; FAC-20261128-R2338 at SECOND_READING.jsonl line 292; FAC-20261128-R2339 at SECOND_READING.jsonl line 293; FAC-20261128-R2340 at SECOND_READING.jsonl line 294; FAC-20261128-R2341 at SECOND_READING.jsonl line 295; FAC-20261128-R2342 at SECOND_READING.jsonl line 296; FAC-20261128-R2343 at SECOND_READING.jsonl line 297; FAC-20261128-R2345 at SECOND_READING.jsonl line 298; FAC-20261128-R2346 at SECOND_READING.jsonl line 299; FAC-20261128-R2347 at SECOND_READING.jsonl line 300; FAC-20261128-R2348 at SECOND_READING.jsonl line 301; FAC-20261128-R2349 at SECOND_READING.jsonl line 302; FAC-20261128-R2350 at SECOND_READING.jsonl line 303; FAC-20261128-R2351 at SECOND_READING.jsonl line 304; FAC-20261128-R2352 at SECOND_READING.jsonl line 305; FAC-20261128-R2353 at SECOND_READING.jsonl line 306; FAC-20261128-R2354 at SECOND_READING.jsonl line 307; FAC-20261128-R2355 at SECOND_READING.jsonl line 308; FAC-20261128-R2356 at SECOND_READING.jsonl line 309; FAC-20261128-R2357 at SECOND_READING.jsonl line 310.

Image locators supplied by the reader: `work/images_20261128/p207_band1.png`; `work/images_20261128/p207_band2.png`; `work/images_20261128/p207_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-207 END -->

### Printed page 208

- Scan: PDF page 13, scan idx 12; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 351-383; `sources/french-corrected/fac_body.tex`, lines 351-383.
- English comparison: components/010_I_1_11_and_I_2_12_definitions.tex lines 85–103 and components/011_I_2_13_main_properties.tex lines 7–33, paragraph by paragraph.
- Visual reading: Entire 400-dpi page and all three enlarged bands inspected, including α, β, γ; q/p/r/s upper and lower indices; primes; the relation-sheaf subscript y; both summation bounds; and heading 13. Original plural appartiennent confirmed and repaired only in corrected French. The printed f_j^i de A^r is retained as coordinate notation: for each j, the relation section is f_j=(f_j^1,...,f_j^r), and pr_i(f_j)=f_j^i is its scalar coefficient in the evaluation map (a_i)↦Σa_it_i. This explicit interpretation accounts for the following formula without altering author wording. No translation omission or added paragraph found.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 11, 'corrected/reading': 11, 'corrected/misprint of the original': 1, 'English/reading': 13}
- Completed: 2026-11-18 12:54:24 UTC.

<!-- FAC-CONTINUATION-PAGE-208 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 352-384: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 352-384: current printed-page marker block.
- `sources/english/components/010_I_1_11_and_I_2_12_definitions.tex`, lines 1-98: whole-component context; header locates printed pages 206-208.
- `sources/english/components/011_I_2_13_main_properties.tex`, lines 1-51: whole-component context; header locates printed pages 208-209.

Reader page accounts (wording retained):

- 2026-11-28 04:10:58 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 12.

Confirmed all listed current operations; the only current French-layer difference is the singular verb agreement appartienne.

Explicitly listed reviewed rows: 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 1893, 1922, 1923, 2344, 2358, 2359, 2360, 2361, 2362, 2363, 2364, 2365, 2366, 2367, 2368, 2370, 2371, 2372, 2380, 2381, 2394, 2395, 2396, 2397.

Latest row-verdict counts: confirmed 61.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 1893, 1922, 1923, 2344, 2358, 2359, 2360, 2361, 2362, 2363, 2364, 2365, 2366, 2367, 2368, 2370, 2371, 2372, 2380, 2381, 2394, 2395, 2396, 2397: **confirmed**. 2026-11-28 04:10:58 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three new 400-dpi bands. The Gothic A,F,G,H,R,S, centered ellipses, side bounds i=p,j=q,i=r, product dots, inline exact sequence and u_j definition match the scan. Proposition 3 reads sous-faisceau de type fini; the English phrase preserves the same generating surjection. The scan prints appartiennent with une famille; corrected appartienne changes grammatical agreement while the tuple and relation membership are identical.

Exact event references: FAC-20261128-R232 at SECOND_READING.jsonl line 311; FAC-20261128-R233 at SECOND_READING.jsonl line 312; FAC-20261128-R234 at SECOND_READING.jsonl line 313; FAC-20261128-R235 at SECOND_READING.jsonl line 314; FAC-20261128-R236 at SECOND_READING.jsonl line 315; FAC-20261128-R237 at SECOND_READING.jsonl line 316; FAC-20261128-R238 at SECOND_READING.jsonl line 317; FAC-20261128-R239 at SECOND_READING.jsonl line 318; FAC-20261128-R240 at SECOND_READING.jsonl line 319; FAC-20261128-R241 at SECOND_READING.jsonl line 320; FAC-20261128-R242 at SECOND_READING.jsonl line 321; FAC-20261128-R243 at SECOND_READING.jsonl line 322; FAC-20261128-R244 at SECOND_READING.jsonl line 323; FAC-20261128-R245 at SECOND_READING.jsonl line 324; FAC-20261128-R246 at SECOND_READING.jsonl line 325; FAC-20261128-R247 at SECOND_READING.jsonl line 326; FAC-20261128-R248 at SECOND_READING.jsonl line 327; FAC-20261128-R249 at SECOND_READING.jsonl line 328; FAC-20261128-R250 at SECOND_READING.jsonl line 329; FAC-20261128-R251 at SECOND_READING.jsonl line 330; FAC-20261128-R252 at SECOND_READING.jsonl line 331; FAC-20261128-R253 at SECOND_READING.jsonl line 332; FAC-20261128-R254 at SECOND_READING.jsonl line 333; FAC-20261128-R255 at SECOND_READING.jsonl line 334; FAC-20261128-R256 at SECOND_READING.jsonl line 335; FAC-20261128-R257 at SECOND_READING.jsonl line 336; FAC-20261128-R258 at SECOND_READING.jsonl line 337; FAC-20261128-R259 at SECOND_READING.jsonl line 338; FAC-20261128-R260 at SECOND_READING.jsonl line 339; FAC-20261128-R261 at SECOND_READING.jsonl line 340; FAC-20261128-R262 at SECOND_READING.jsonl line 341; FAC-20261128-R263 at SECOND_READING.jsonl line 342; FAC-20261128-R264 at SECOND_READING.jsonl line 343; FAC-20261128-R265 at SECOND_READING.jsonl line 344; FAC-20261128-R266 at SECOND_READING.jsonl line 345; FAC-20261128-R267 at SECOND_READING.jsonl line 346; FAC-20261128-R1893 at SECOND_READING.jsonl line 347; FAC-20261128-R1922 at SECOND_READING.jsonl line 348; FAC-20261128-R1923 at SECOND_READING.jsonl line 349; FAC-20261128-R2344 at SECOND_READING.jsonl line 350; FAC-20261128-R2358 at SECOND_READING.jsonl line 351; FAC-20261128-R2359 at SECOND_READING.jsonl line 352; FAC-20261128-R2360 at SECOND_READING.jsonl line 353; FAC-20261128-R2361 at SECOND_READING.jsonl line 354; FAC-20261128-R2362 at SECOND_READING.jsonl line 355; FAC-20261128-R2363 at SECOND_READING.jsonl line 356; FAC-20261128-R2364 at SECOND_READING.jsonl line 357; FAC-20261128-R2365 at SECOND_READING.jsonl line 358; FAC-20261128-R2366 at SECOND_READING.jsonl line 359; FAC-20261128-R2367 at SECOND_READING.jsonl line 360; FAC-20261128-R2368 at SECOND_READING.jsonl line 361; FAC-20261128-R2370 at SECOND_READING.jsonl line 362; FAC-20261128-R2371 at SECOND_READING.jsonl line 363; FAC-20261128-R2372 at SECOND_READING.jsonl line 364; FAC-20261128-R2380 at SECOND_READING.jsonl line 365; FAC-20261128-R2381 at SECOND_READING.jsonl line 366; FAC-20261128-R2394 at SECOND_READING.jsonl line 367; FAC-20261128-R2395 at SECOND_READING.jsonl line 368; FAC-20261128-R2396 at SECOND_READING.jsonl line 369; FAC-20261128-R2397 at SECOND_READING.jsonl line 370.

Image locators supplied by the reader: `work/images_20261128/p208_band1.png`; `work/images_20261128/p208_band2.png`; `work/images_20261128/p208_band3.png`.

- Rows 3043: **confirmed**. 2026-11-28 05:27:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan has two paired resp. clauses. Restore both abbreviations required by the standard and the exact F/H and n/s correspondence.

Exact event references: FAC-20261128-R3043 at SECOND_READING.jsonl line 3043.

Image locators supplied by the reader: `FAC_CHECK/evidence/recurrence_p208_resp.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-008: diplomatic lines 377-377; corrected lines 377-377; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["nt", ""]]
```

<!-- FAC-CONTINUATION-PAGE-208 END -->

### Printed page 209

- Scan: PDF page 14, scan idx 13; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 384-419; `sources/french-corrected/fac_body.tex`, lines 384-419.
- English comparison: components/011_I_2_13_main_properties.tex lines 34–61 and components/012_I_2_14_operations_on_coherent_sheaves.tex lines 7–31, plus the opening surjectivity clause in line 33.
- Visual reading: Full page and three enlarged bands inspected. Checked every f_j^i/g_k^j index and summation bound, both kernel/image/cokernel sequences, the quotient target H/G, tensor coefficient A, powers q and p, and both levels of x subscripts in the Hom comparison. Printed φ for the tensor-induced map retained, with its action a⊗g↦φ(a)⊗g. French alphabets already agree. English alphabet repairs and bold run-in heading restoration logged; no original emendation added.
- Existing corrected-French entries: No corrected-French emendation on this page. Prior transcription repairs FAC-FR-T0011 and T0012 (membership signs) confirmed visually.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'English/reading': 17}
- Completed: 2026-11-18 12:55:19 UTC.

<!-- FAC-CONTINUATION-PAGE-209 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 385-420: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 385-420: current printed-page marker block.
- `sources/english/components/011_I_2_13_main_properties.tex`, lines 1-51: whole-component context; header locates printed pages 208-209.
- `sources/english/components/012_I_2_14_operations_on_coherent_sheaves.tex`, lines 1-48: whole-component context; header locates printed pages 209-210.

Reader page accounts (wording retained):

- 2026-11-28 04:11:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 13.

Confirmed all listed operations against the whole page; no current French-layer difference.

Explicitly listed reviewed rows: 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 1924, 1925, 1926, 1927, 1928, 2369, 2373, 2374, 2375, 2376, 2377, 2378, 2379, 2382, 2383, 2384, 2385, 2386, 2387, 2388, 2389, 2390, 2391, 2392, 2393, 2398, 2399, 2400, 2401, 2402.

Latest row-verdict counts: confirmed 49.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 1924, 1925, 1926, 1927, 1928, 2369, 2373, 2374, 2375, 2376, 2377, 2378, 2379, 2382, 2383, 2384, 2385, 2386, 2387, 2388, 2389, 2390, 2391, 2392, 2393, 2398, 2399, 2400, 2401, 2402: **confirmed**. 2026-11-28 04:11:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three new 400-dpi bands show every full-size inline sum with complete right-side bounds, centered multiplication dots and relation ellipses. The relation generator is printed as its component sum without an added tuple. The two exact sequences are aligned at corresponding entries and arrows. Heading 14 runs into Nous; the tensor cokernel morphism runs inline, while rho is displayed. Gothic letters and the short arrows agree. Current French layers agree.

Exact event references: FAC-20261128-R268 at SECOND_READING.jsonl line 371; FAC-20261128-R269 at SECOND_READING.jsonl line 372; FAC-20261128-R270 at SECOND_READING.jsonl line 373; FAC-20261128-R271 at SECOND_READING.jsonl line 374; FAC-20261128-R272 at SECOND_READING.jsonl line 375; FAC-20261128-R273 at SECOND_READING.jsonl line 376; FAC-20261128-R274 at SECOND_READING.jsonl line 377; FAC-20261128-R275 at SECOND_READING.jsonl line 378; FAC-20261128-R276 at SECOND_READING.jsonl line 379; FAC-20261128-R277 at SECOND_READING.jsonl line 380; FAC-20261128-R278 at SECOND_READING.jsonl line 381; FAC-20261128-R279 at SECOND_READING.jsonl line 382; FAC-20261128-R280 at SECOND_READING.jsonl line 383; FAC-20261128-R281 at SECOND_READING.jsonl line 384; FAC-20261128-R282 at SECOND_READING.jsonl line 385; FAC-20261128-R283 at SECOND_READING.jsonl line 386; FAC-20261128-R284 at SECOND_READING.jsonl line 387; FAC-20261128-R285 at SECOND_READING.jsonl line 388; FAC-20261128-R286 at SECOND_READING.jsonl line 389; FAC-20261128-R1924 at SECOND_READING.jsonl line 390; FAC-20261128-R1925 at SECOND_READING.jsonl line 391; FAC-20261128-R1926 at SECOND_READING.jsonl line 392; FAC-20261128-R1927 at SECOND_READING.jsonl line 393; FAC-20261128-R1928 at SECOND_READING.jsonl line 394; FAC-20261128-R2369 at SECOND_READING.jsonl line 395; FAC-20261128-R2373 at SECOND_READING.jsonl line 396; FAC-20261128-R2374 at SECOND_READING.jsonl line 397; FAC-20261128-R2375 at SECOND_READING.jsonl line 398; FAC-20261128-R2376 at SECOND_READING.jsonl line 399; FAC-20261128-R2377 at SECOND_READING.jsonl line 400; FAC-20261128-R2378 at SECOND_READING.jsonl line 401; FAC-20261128-R2379 at SECOND_READING.jsonl line 402; FAC-20261128-R2382 at SECOND_READING.jsonl line 403; FAC-20261128-R2383 at SECOND_READING.jsonl line 404; FAC-20261128-R2384 at SECOND_READING.jsonl line 405; FAC-20261128-R2385 at SECOND_READING.jsonl line 406; FAC-20261128-R2386 at SECOND_READING.jsonl line 407; FAC-20261128-R2387 at SECOND_READING.jsonl line 408; FAC-20261128-R2388 at SECOND_READING.jsonl line 409; FAC-20261128-R2389 at SECOND_READING.jsonl line 410; FAC-20261128-R2390 at SECOND_READING.jsonl line 411; FAC-20261128-R2391 at SECOND_READING.jsonl line 412; FAC-20261128-R2392 at SECOND_READING.jsonl line 413; FAC-20261128-R2393 at SECOND_READING.jsonl line 414; FAC-20261128-R2398 at SECOND_READING.jsonl line 415; FAC-20261128-R2399 at SECOND_READING.jsonl line 416; FAC-20261128-R2400 at SECOND_READING.jsonl line 417; FAC-20261128-R2401 at SECOND_READING.jsonl line 418; FAC-20261128-R2402 at SECOND_READING.jsonl line 419.

Image locators supplied by the reader: `work/images_20261128/p209_band1.png`; `work/images_20261128/p209_band2.png`; `work/images_20261128/p209_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-209 END -->

### Printed page 210

- Scan: PDF page 15, scan idx 14; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 420-452; `sources/french-corrected/fac_body.tex`, lines 420-452.
- English comparison: components/012_I_2_14_operations_on_coherent_sheaves.tex lines 33–56 and components/013_I_2_15_coherent_sheaves_of_rings.tex lines 8–24.
- Visual reading: Full image and all three enlarged bands inspected. Checked p_j/f_j^i indices, ψ_x and ψ_y, all membership signs, Hom sequence with powers p then q, no. 37/Proposition 1, Oka references [3] XV and [5] §5. Correct French Gothic alphabets retained. Restored English Gothic letters and the bold run-in heading; removed only the added editorial footnote, retaining the corrected reference and its source comment.
- Existing corrected-French entries: FAC-FR-C0005 confirmed: the print says Proposition 2 and the condition is Definition 2(b), as the next definition spells out. FAC-FR-T0013–T0015 membership repairs confirmed.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'English/reading': 15, 'English/translation': 1}
- Completed: 2026-11-18 12:55:58 UTC.

<!-- FAC-CONTINUATION-PAGE-210 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 421-453: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 421-453: current printed-page marker block.
- `sources/english/components/012_I_2_14_operations_on_coherent_sheaves.tex`, lines 1-48: whole-component context; header locates printed pages 209-210.
- `sources/english/components/013_I_2_15_coherent_sheaves_of_rings.tex`, lines 1-43: whole-component context; header locates printed pages 210-211.

Reader page accounts (wording retained):

- 2026-11-28 04:12:02 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 14.

Confirmed all operations and the inherited Proposition 2 -> Definition 2 reference repair; diplomatic wording preserved.

Explicitly listed reviewed rows: 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 1929, 1930, 2403, 2404, 2405, 2406, 2407, 2408, 2409, 2410, 2411, 2412, 2413, 2414, 2415, 2416, 2417, 2418, 2419, 2420, 2421.

Latest row-verdict counts: confirmed 39.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 1929, 1930, 2403, 2404, 2405, 2406, 2407, 2408, 2409, 2410, 2411, 2412, 2413, 2414, 2415, 2416, 2417, 2418, 2419, 2420, 2421: **confirmed**. 2026-11-28 04:12:02 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three newly rendered bands checked: Gothic alphabets, centered ellipses, the three unindexed full-size inline sums, complete i=p right-side bounds, the inline p_j and presentation formulas and short arrows match. The author has no explanatory footnote here. The scan says Proposition 2 in no.15; corrected Definition 2 identifies the actual condition (b) on relations visible on p.208. A is generated by its unit, so its coherence requires precisely that remaining relation condition.

Exact event references: FAC-20261128-R287 at SECOND_READING.jsonl line 420; FAC-20261128-R288 at SECOND_READING.jsonl line 421; FAC-20261128-R289 at SECOND_READING.jsonl line 422; FAC-20261128-R290 at SECOND_READING.jsonl line 423; FAC-20261128-R291 at SECOND_READING.jsonl line 424; FAC-20261128-R292 at SECOND_READING.jsonl line 425; FAC-20261128-R293 at SECOND_READING.jsonl line 426; FAC-20261128-R294 at SECOND_READING.jsonl line 427; FAC-20261128-R295 at SECOND_READING.jsonl line 428; FAC-20261128-R296 at SECOND_READING.jsonl line 429; FAC-20261128-R297 at SECOND_READING.jsonl line 430; FAC-20261128-R298 at SECOND_READING.jsonl line 431; FAC-20261128-R299 at SECOND_READING.jsonl line 432; FAC-20261128-R300 at SECOND_READING.jsonl line 433; FAC-20261128-R301 at SECOND_READING.jsonl line 434; FAC-20261128-R302 at SECOND_READING.jsonl line 435; FAC-20261128-R303 at SECOND_READING.jsonl line 436; FAC-20261128-R304 at SECOND_READING.jsonl line 437; FAC-20261128-R1929 at SECOND_READING.jsonl line 438; FAC-20261128-R1930 at SECOND_READING.jsonl line 439; FAC-20261128-R2403 at SECOND_READING.jsonl line 440; FAC-20261128-R2404 at SECOND_READING.jsonl line 441; FAC-20261128-R2405 at SECOND_READING.jsonl line 442; FAC-20261128-R2406 at SECOND_READING.jsonl line 443; FAC-20261128-R2407 at SECOND_READING.jsonl line 444; FAC-20261128-R2408 at SECOND_READING.jsonl line 445; FAC-20261128-R2409 at SECOND_READING.jsonl line 446; FAC-20261128-R2410 at SECOND_READING.jsonl line 447; FAC-20261128-R2411 at SECOND_READING.jsonl line 448; FAC-20261128-R2412 at SECOND_READING.jsonl line 449; FAC-20261128-R2413 at SECOND_READING.jsonl line 450; FAC-20261128-R2414 at SECOND_READING.jsonl line 451; FAC-20261128-R2415 at SECOND_READING.jsonl line 452; FAC-20261128-R2416 at SECOND_READING.jsonl line 453; FAC-20261128-R2417 at SECOND_READING.jsonl line 454; FAC-20261128-R2418 at SECOND_READING.jsonl line 455; FAC-20261128-R2419 at SECOND_READING.jsonl line 456; FAC-20261128-R2420 at SECOND_READING.jsonl line 457; FAC-20261128-R2421 at SECOND_READING.jsonl line 458.

Image locators supplied by the reader: `work/images_20261128/p210_band1.png`; `work/images_20261128/p210_band2.png`; `work/images_20261128/p210_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-009: diplomatic lines 439-439; corrected lines 439-439; original C IDs: FAC-FR-C0005.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["Propos", "Défin"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0005: confirmed. - Existing corrected-French entries: FAC-FR-C0005 confirmed: the print says Proposition 2 and the condition is Definition 2(b), as the next definition spells out. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 1184.

<!-- FAC-CONTINUATION-PAGE-210 END -->

### Printed page 211

- Scan: PDF page 16, scan idx 15; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 453-479; `sources/french-corrected/fac_body.tex`, lines 453-479.
- English comparison: components/013_I_2_15_coherent_sheaves_of_rings.tex lines 26–46; components/014_I_2_16_change_of_rings.tex lines 7–22; components/015_I_2_17_extension_and_restriction.tex lines 7–15 through over U.
- Visual reading: Full image and all three enlarged bands inspected, including annihilator stalk indices, the order F:G, every quotient A/J, the powers p/q and extension superscript X. A separate 3× accent crop confirms the printed considèrera with grave; it is retained in both French layers. Headings 16 and 17 already reproduce the bold run-in structure. Gothic alphabets restored in all three layers. English conductor retained with the author’s exact definition Ann(G/F); no glossary entry for transporteur overrides that defined usage.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 10, 'corrected/reading': 10, 'English/reading': 16}
- Completed: 2026-11-18 12:56:55 UTC.

<!-- FAC-CONTINUATION-PAGE-211 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 454-480: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 454-480: current printed-page marker block.
- `sources/english/components/013_I_2_15_coherent_sheaves_of_rings.tex`, lines 1-43: whole-component context; header locates printed pages 210-211.
- `sources/english/components/014_I_2_16_change_of_rings.tex`, lines 1-18: whole-component context; header locates printed pages 211-211.
- `sources/english/components/015_I_2_17_extension_and_restriction.tex`, lines 1-25: whole-component context; header locates printed pages 211-212.

Reader page accounts (wording retained):

- 2026-11-28 04:12:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 15.

Confirmed all listed operations against the new image; no current French-layer difference.

Explicitly listed reviewed rows: 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 1931, 1932, 1933, 2422, 2423, 2424, 2425, 2426.

Latest row-verdict counts: confirmed 44.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 1931, 1932, 1933, 2422, 2423, 2424, 2425, 2426: **confirmed**. 2026-11-28 04:12:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read the three new 400-dpi bands. Gothic A,F,G,J and the x,p,q superscripts and subscripts agree; the multiplication in Proposition 9 is a low dot. The annihilator, quotient and cokernel maps run inline with ordinary short arrows; the section list has centered ellipsis. Headings 16 and 17 run into their first sentences. Current French layers agree.

Exact event references: FAC-20261128-R305 at SECOND_READING.jsonl line 459; FAC-20261128-R306 at SECOND_READING.jsonl line 460; FAC-20261128-R307 at SECOND_READING.jsonl line 461; FAC-20261128-R308 at SECOND_READING.jsonl line 462; FAC-20261128-R309 at SECOND_READING.jsonl line 463; FAC-20261128-R310 at SECOND_READING.jsonl line 464; FAC-20261128-R311 at SECOND_READING.jsonl line 465; FAC-20261128-R312 at SECOND_READING.jsonl line 466; FAC-20261128-R313 at SECOND_READING.jsonl line 467; FAC-20261128-R314 at SECOND_READING.jsonl line 468; FAC-20261128-R315 at SECOND_READING.jsonl line 469; FAC-20261128-R316 at SECOND_READING.jsonl line 470; FAC-20261128-R317 at SECOND_READING.jsonl line 471; FAC-20261128-R318 at SECOND_READING.jsonl line 472; FAC-20261128-R319 at SECOND_READING.jsonl line 473; FAC-20261128-R320 at SECOND_READING.jsonl line 474; FAC-20261128-R321 at SECOND_READING.jsonl line 475; FAC-20261128-R322 at SECOND_READING.jsonl line 476; FAC-20261128-R323 at SECOND_READING.jsonl line 477; FAC-20261128-R324 at SECOND_READING.jsonl line 478; FAC-20261128-R325 at SECOND_READING.jsonl line 479; FAC-20261128-R326 at SECOND_READING.jsonl line 480; FAC-20261128-R327 at SECOND_READING.jsonl line 481; FAC-20261128-R328 at SECOND_READING.jsonl line 482; FAC-20261128-R329 at SECOND_READING.jsonl line 483; FAC-20261128-R330 at SECOND_READING.jsonl line 484; FAC-20261128-R331 at SECOND_READING.jsonl line 485; FAC-20261128-R332 at SECOND_READING.jsonl line 486; FAC-20261128-R333 at SECOND_READING.jsonl line 487; FAC-20261128-R334 at SECOND_READING.jsonl line 488; FAC-20261128-R335 at SECOND_READING.jsonl line 489; FAC-20261128-R336 at SECOND_READING.jsonl line 490; FAC-20261128-R337 at SECOND_READING.jsonl line 491; FAC-20261128-R338 at SECOND_READING.jsonl line 492; FAC-20261128-R339 at SECOND_READING.jsonl line 493; FAC-20261128-R340 at SECOND_READING.jsonl line 494; FAC-20261128-R1931 at SECOND_READING.jsonl line 495; FAC-20261128-R1932 at SECOND_READING.jsonl line 496; FAC-20261128-R1933 at SECOND_READING.jsonl line 497; FAC-20261128-R2422 at SECOND_READING.jsonl line 498; FAC-20261128-R2423 at SECOND_READING.jsonl line 499; FAC-20261128-R2424 at SECOND_READING.jsonl line 500; FAC-20261128-R2425 at SECOND_READING.jsonl line 501; FAC-20261128-R2426 at SECOND_READING.jsonl line 502.

Image locators supplied by the reader: `work/images_20261128/p211_band1.png`; `work/images_20261128/p211_band2.png`; `work/images_20261128/p211_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-211 END -->

### Printed page 212

- Scan: PDF page 17, scan idx 16; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 480-526; `sources/french-corrected/fac_body.tex`, lines 480-526.
- English comparison: components/015_I_2_17_extension_and_restriction.tex lines 15 from and conversely through line 25; components/016_I_3_18_cochains_of_a_covering.tex lines 5–30; components/017_I_3_19_simplicial_operations.tex lines 8–28 through cochain.
- Visual reading: Full page and three enlarged bands inspected. Checked X extension superscripts, i_0 and i_p, σ0/σp, ε_σ, C prime p, the infinite direct-sum bounds, the upper s-prime/lower s on c, the inclusion |s-prime|⊂|s|, and bold roman Z. Both alternating conditions are present in English with their indices intact. Restored Gothic A/F in the indicated passages and centered bold §3; no original misprint found.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 7, 'corrected/reading': 7, 'English/reading': 8}
- Completed: 2026-11-18 12:57:47 UTC.

<!-- FAC-CONTINUATION-PAGE-212 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 481-527: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 481-527: current printed-page marker block.
- `sources/english/components/015_I_2_17_extension_and_restriction.tex`, lines 1-25: whole-component context; header locates printed pages 211-212.
- `sources/english/components/016_I_3_18_cochains_of_a_covering.tex`, lines 1-28: whole-component context; header locates printed pages 212-212.
- `sources/english/components/017_I_3_19_simplicial_operations.tex`, lines 1-42: whole-component context; header locates printed pages 212-213.

Reader page accounts (wording retained):

- 2026-11-28 04:12:41 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 16.

Confirmed all listed operations; no current French-layer difference.

Explicitly listed reviewed rows: 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354, 355, 356, 357, 358, 359, 360, 361, 362, 1934, 1935, 2427, 2428, 2429, 2430, 2431, 2432, 2433, 2434, 2435, 2436, 2437, 2438, 2439, 2440, 2441.

Latest row-verdict counts: confirmed 39.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354, 355, 356, 357, 358, 359, 360, 361, 362, 1934, 1935, 2427, 2428, 2429, 2430, 2431, 2432, 2433, 2434, 2435, 2436, 2437, 2438, 2439, 2440, 2441: **confirmed**. 2026-11-28 04:12:41 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The new 400-dpi bands show the Gothic sheaf letters, centered section-3 heading, centered list ellipses, an unindexed full-size product in the cochain definition, the full-size inline K(I) sum with right-side bounds, and the h(s) display with right-side s-prime index, multiplication dot, and the coefficient clause at the right. The subset and membership signs, cochain primes and simplex subscripts are legible. Current French layers agree.

Exact event references: FAC-20261128-R341 at SECOND_READING.jsonl line 503; FAC-20261128-R342 at SECOND_READING.jsonl line 504; FAC-20261128-R343 at SECOND_READING.jsonl line 505; FAC-20261128-R344 at SECOND_READING.jsonl line 506; FAC-20261128-R345 at SECOND_READING.jsonl line 507; FAC-20261128-R346 at SECOND_READING.jsonl line 508; FAC-20261128-R347 at SECOND_READING.jsonl line 509; FAC-20261128-R348 at SECOND_READING.jsonl line 510; FAC-20261128-R349 at SECOND_READING.jsonl line 511; FAC-20261128-R350 at SECOND_READING.jsonl line 512; FAC-20261128-R351 at SECOND_READING.jsonl line 513; FAC-20261128-R352 at SECOND_READING.jsonl line 514; FAC-20261128-R353 at SECOND_READING.jsonl line 515; FAC-20261128-R354 at SECOND_READING.jsonl line 516; FAC-20261128-R355 at SECOND_READING.jsonl line 517; FAC-20261128-R356 at SECOND_READING.jsonl line 518; FAC-20261128-R357 at SECOND_READING.jsonl line 519; FAC-20261128-R358 at SECOND_READING.jsonl line 520; FAC-20261128-R359 at SECOND_READING.jsonl line 521; FAC-20261128-R360 at SECOND_READING.jsonl line 522; FAC-20261128-R361 at SECOND_READING.jsonl line 523; FAC-20261128-R362 at SECOND_READING.jsonl line 524; FAC-20261128-R1934 at SECOND_READING.jsonl line 525; FAC-20261128-R1935 at SECOND_READING.jsonl line 526; FAC-20261128-R2427 at SECOND_READING.jsonl line 527; FAC-20261128-R2428 at SECOND_READING.jsonl line 528; FAC-20261128-R2429 at SECOND_READING.jsonl line 529; FAC-20261128-R2430 at SECOND_READING.jsonl line 530; FAC-20261128-R2431 at SECOND_READING.jsonl line 531; FAC-20261128-R2432 at SECOND_READING.jsonl line 532; FAC-20261128-R2433 at SECOND_READING.jsonl line 533; FAC-20261128-R2434 at SECOND_READING.jsonl line 534; FAC-20261128-R2435 at SECOND_READING.jsonl line 535; FAC-20261128-R2436 at SECOND_READING.jsonl line 536; FAC-20261128-R2437 at SECOND_READING.jsonl line 537; FAC-20261128-R2438 at SECOND_READING.jsonl line 538; FAC-20261128-R2439 at SECOND_READING.jsonl line 539; FAC-20261128-R2440 at SECOND_READING.jsonl line 540; FAC-20261128-R2441 at SECOND_READING.jsonl line 541.

Image locators supplied by the reader: `work/images_20261128/p212_band1.png`; `work/images_20261128/p212_band2.png`; `work/images_20261128/p212_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-212 END -->

### Printed page 213

- Scan: PDF page 18, scan idx 17; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 527-578; `sources/french-corrected/fac_body.tex`, lines 527-578.
- English comparison: components/017_I_3_19_simplicial_operations.tex lines 28 from degree q through line 46; components/018_I_3_20_cochain_complexes.tex lines 8–43.
- Visual reading: Full page and three enlarged bands inspected; separate 3× crops adjudicate the omitted lower index of ρ and missing diaeresis in coincide. Checked contravariant composition order, every transposed t, all j=0 through j=p+1 bounds, hats over omitted i_j, the restriction arrow, H^0 and H prime q. Restored heading continuity and a printed display comma. Corrected French and English retain the indexed restriction map; English formula alphabets repaired.
- Existing corrected-French entries: FAC-FR-T0016 is reclassified: its claim that the prose scan contains lower s is overturned; diplomatic now reads ρ^{s-prime}, corrected retains ρ_s^{s-prime} as justified original emendation AUD-M213-RHO. T0017 membership repairs confirmed. New corrected-French diaeresis repair logged.
- New changes: {'as-printed/reading': 3, 'corrected/reading': 2, 'corrected/misprint of the original': 1, 'English/reading': 11}
- Completed: 2026-11-18 12:59:57 UTC.

<!-- FAC-CONTINUATION-PAGE-213 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 528-579: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 528-579: current printed-page marker block.
- `sources/english/components/017_I_3_19_simplicial_operations.tex`, lines 1-42: whole-component context; header locates printed pages 212-213.
- `sources/english/components/018_I_3_20_cochain_complexes.tex`, lines 1-70: whole-component context; header locates printed pages 213-214.

Reader page accounts (wording retained):

- 2026-11-28 04:14:01 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 17.

Confirmed current formulas and both original-print repairs (missing lower s and diaeresis); amended earlier rows 366-367 because their operation introduced a duplicated comma, already repaired by 2447-2448.

Explicitly listed reviewed rows: 363, 364, 365, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 379, 1936, 2442, 2443, 2444, 2445, 2446, 2447, 2448, 2449, 2450, 2451, 2452, 2932, 366, 367.

Latest row-verdict counts: amended 2; confirmed 28.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 363, 364, 365, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 379, 1936, 2442, 2443, 2444, 2445, 2446, 2447, 2448, 2449, 2450, 2451, 2452, 2932: **confirmed**. 2026-11-28 04:14:01 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The new whole-page bands and separately enlarged rho/accent crops show rho^{s-prime} without a lower s in the prose, coincide with a single first-i dot, all displayed transpose and boundary formulas, ordinary assignment arrows, small omission hats, and complete right-side sum bounds. The corrected lower s identifies the restriction Gamma(U_s-prime,F) -> Gamma(U_s,F), v -> v restricted to U_s, since U_s is contained in U_s-prime. The boundary display has one comma, as repaired by rows 2447-2448. The global inequality-alias row is supported here by the double-bar p>=0 on the just-read p.212; its final rendered effect will be checked at build.

Exact event references: FAC-20261128-R363 at SECOND_READING.jsonl line 542; FAC-20261128-R364 at SECOND_READING.jsonl line 543; FAC-20261128-R365 at SECOND_READING.jsonl line 544; FAC-20261128-R368 at SECOND_READING.jsonl line 545; FAC-20261128-R369 at SECOND_READING.jsonl line 546; FAC-20261128-R370 at SECOND_READING.jsonl line 547; FAC-20261128-R371 at SECOND_READING.jsonl line 548; FAC-20261128-R372 at SECOND_READING.jsonl line 549; FAC-20261128-R373 at SECOND_READING.jsonl line 550; FAC-20261128-R374 at SECOND_READING.jsonl line 551; FAC-20261128-R375 at SECOND_READING.jsonl line 552; FAC-20261128-R376 at SECOND_READING.jsonl line 553; FAC-20261128-R377 at SECOND_READING.jsonl line 554; FAC-20261128-R378 at SECOND_READING.jsonl line 555; FAC-20261128-R379 at SECOND_READING.jsonl line 556; FAC-20261128-R1936 at SECOND_READING.jsonl line 557; FAC-20261128-R2442 at SECOND_READING.jsonl line 558; FAC-20261128-R2443 at SECOND_READING.jsonl line 559; FAC-20261128-R2444 at SECOND_READING.jsonl line 560; FAC-20261128-R2445 at SECOND_READING.jsonl line 561; FAC-20261128-R2446 at SECOND_READING.jsonl line 562; FAC-20261128-R2447 at SECOND_READING.jsonl line 563; FAC-20261128-R2448 at SECOND_READING.jsonl line 564; FAC-20261128-R2449 at SECOND_READING.jsonl line 565; FAC-20261128-R2450 at SECOND_READING.jsonl line 566; FAC-20261128-R2451 at SECOND_READING.jsonl line 567; FAC-20261128-R2452 at SECOND_READING.jsonl line 568; FAC-20261128-R2932 at SECOND_READING.jsonl line 569.

Image locators supplied by the reader: `work/images_20261128/p213_band1.png`; `work/images_20261128/p213_band2.png`; `work/images_20261128/p213_band3.png`.

- Rows 366, 367: **amended**. 2026-11-28 04:14:01 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: these prefix replacements introduced a second comma after K_p(I), whereas the newly rendered scan has exactly one. Their source effect has already been repaired by rows 2447 and 2448, now visually confirmed. The historical old/new strings remain for exact ledger replay.

Exact event references: FAC-20261128-R366 at SECOND_READING.jsonl line 570; FAC-20261128-R367 at SECOND_READING.jsonl line 571.

Image locators supplied by the reader: `work/images_20261128/p213_band1.png`; `work/images_20261128/p213_band2.png`; `work/images_20261128/p213_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-010: diplomatic lines 534-534; corrected lines 534-534; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", "_s"]]
```

- FR-DIFF-011: diplomatic lines 573-573; corrected lines 573-573; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

<!-- FAC-CONTINUATION-PAGE-213 END -->

### Printed page 214

- Scan: PDF page 19, scan idx 18; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 579-632; `sources/french-corrected/fac_body.tex`, lines 579-632.
- English comparison: `sources/english/components/018_I_3_20_cochain_complexes.tex`, lines 45-80; `019_I_3_21_finer_coverings.tex`, lines 10-38.
- Visual reading: Full page and all three enlarged bands read line by line. Checked repeated-index condition, sorting permutation, transpose marks, the two homotopy identities, restriction indices, all tau primes, and the upper summation bound h=q-1. Restored the run-in heading 21 and Gothic F in the English. The printed phrase opérateur d’homotopie is retained; the displayed identity explicitly makes the degree-zero projection homotopic to the identity through the degree-minus-one transpose of k. This terminology is reserved for a separate note.
- Existing corrected-French entries: No original-misprint entry. FAC-FR-T0018 confirmed: i and j belong to their index sets and f belongs to the indicated cochain group; the membership glyphs were inspected.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 12}
- Completed: 2026-11-18 13:03:15 UTC.

<!-- FAC-CONTINUATION-PAGE-214 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 580-633: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 580-633: current printed-page marker block.
- `sources/english/components/018_I_3_20_cochain_complexes.tex`, lines 1-70: whole-component context; header locates printed pages 213-214.
- `sources/english/components/019_I_3_21_finer_coverings.tex`, lines 1-40: whole-component context; header locates printed pages 214-215.

Reader page accounts (wording retained):

- 2026-11-28 04:14:22 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 18.

All listed operations confirmed; no current French-layer difference.

Explicitly listed reviewed rows: 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393, 1937, 1938, 1939, 1940, 2453, 2454, 2455, 2456, 2457, 2458.

Latest row-verdict counts: confirmed 24.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393, 1937, 1938, 1939, 1940, 2453, 2454, 2455, 2456, 2457, 2458: **confirmed**. 2026-11-28 04:14:22 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three new bands checked. The two h-values have double parentheses and centered ellipses; their conditions and the order relation run in prose. The chain identity 1-h is inline and its transposed identity is displayed. The empty-set glyph is the narrow slashed form; the refinement assignment and cohomology maps use ordinary arrows. The homotopy sum has h=0 and h=q-1 to its right, with the tau/tau-prime switch at i_h. Gothic alphabets and q>=0 double bars agree. Current French layers agree.

Exact event references: FAC-20261128-R380 at SECOND_READING.jsonl line 572; FAC-20261128-R381 at SECOND_READING.jsonl line 573; FAC-20261128-R382 at SECOND_READING.jsonl line 574; FAC-20261128-R383 at SECOND_READING.jsonl line 575; FAC-20261128-R384 at SECOND_READING.jsonl line 576; FAC-20261128-R385 at SECOND_READING.jsonl line 577; FAC-20261128-R386 at SECOND_READING.jsonl line 578; FAC-20261128-R387 at SECOND_READING.jsonl line 579; FAC-20261128-R388 at SECOND_READING.jsonl line 580; FAC-20261128-R389 at SECOND_READING.jsonl line 581; FAC-20261128-R390 at SECOND_READING.jsonl line 582; FAC-20261128-R391 at SECOND_READING.jsonl line 583; FAC-20261128-R392 at SECOND_READING.jsonl line 584; FAC-20261128-R393 at SECOND_READING.jsonl line 585; FAC-20261128-R1937 at SECOND_READING.jsonl line 586; FAC-20261128-R1938 at SECOND_READING.jsonl line 587; FAC-20261128-R1939 at SECOND_READING.jsonl line 588; FAC-20261128-R1940 at SECOND_READING.jsonl line 589; FAC-20261128-R2453 at SECOND_READING.jsonl line 590; FAC-20261128-R2454 at SECOND_READING.jsonl line 591; FAC-20261128-R2455 at SECOND_READING.jsonl line 592; FAC-20261128-R2456 at SECOND_READING.jsonl line 593; FAC-20261128-R2457 at SECOND_READING.jsonl line 594; FAC-20261128-R2458 at SECOND_READING.jsonl line 595.

Image locators supplied by the reader: `work/images_20261128/p214_band1.png`; `work/images_20261128/p214_band2.png`; `work/images_20261128/p214_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-214 END -->

### Printed page 215

- Scan: PDF page 20, scan idx 19; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 633-662; `sources/french-corrected/fac_body.tex`, lines 633-662.
- English comparison: `sources/english/components/019_I_3_21_finer_coverings.tex`, line 40; `020_I_3_22_cohomology_groups_of_X.tex`, lines 7-51; `021_I_3_23_homomorphisms_of_sheaves.tex`, lines 9-22.
- Visual reading: Full 400-dpi page and three enlarged bands compared. Checked all covering alphabets (including Gothic P), inverse transition maps, equivalence-class relation, q exponents, H0, memberships, and the author footnote. Headings 22 and 23 restored as run-in paragraphs; footnote 2 restored as a footnote. English letters follow the corrected French, and filtered/inductive limit follow the supplied glossary with the same maps and representative classes. No French misprint found.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'English/reading': 16, 'English/translation': 4}
- Completed: 2026-11-18 13:03:57 UTC.

<!-- FAC-CONTINUATION-PAGE-215 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 634-663: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 634-663: current printed-page marker block.
- `sources/english/components/019_I_3_21_finer_coverings.tex`, lines 1-40: whole-component context; header locates printed pages 214-215.
- `sources/english/components/020_I_3_22_cohomology_groups_of_X.tex`, lines 1-34: whole-component context; header locates printed pages 215-215.
- `sources/english/components/021_I_3_23_homomorphisms_of_sheaves.tex`, lines 1-28: whole-component context; header locates printed pages 215-216.

Reader page accounts (wording retained):

- 2026-11-28 04:15:32 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 19.

All graphic operations confirmed. Amended rows 416-419 under revision b; appended seven terminology rows for filtering, direct limit, and the two resp. abbreviations. No French-layer difference.

Explicitly listed reviewed rows: 394, 395, 396, 397, 398, 399, 400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 2459, 2460, 2461, 2462, 2463, 416, 417, 418, 419, 2946, 2947, 2948, 2949, 2950, 2951, 2952.

Latest row-verdict counts: amended 4; confirmed 41.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 394, 395, 396, 397, 398, 399, 400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 2459, 2460, 2461, 2462, 2463: **confirmed**. 2026-11-28 04:15:32 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three new 400-dpi bands confirm Gothic alphabets, headings 22 and 23 running into their first sentences, footnote 2, inline common-refinement, sigma, equivalence and induced-map formulas, and the short ordinary arrows. The closing phi-star map is displayed. Current French layers agree.

Exact event references: FAC-20261128-R394 at SECOND_READING.jsonl line 596; FAC-20261128-R395 at SECOND_READING.jsonl line 597; FAC-20261128-R396 at SECOND_READING.jsonl line 598; FAC-20261128-R397 at SECOND_READING.jsonl line 599; FAC-20261128-R398 at SECOND_READING.jsonl line 600; FAC-20261128-R399 at SECOND_READING.jsonl line 601; FAC-20261128-R400 at SECOND_READING.jsonl line 602; FAC-20261128-R401 at SECOND_READING.jsonl line 603; FAC-20261128-R402 at SECOND_READING.jsonl line 604; FAC-20261128-R403 at SECOND_READING.jsonl line 605; FAC-20261128-R404 at SECOND_READING.jsonl line 606; FAC-20261128-R405 at SECOND_READING.jsonl line 607; FAC-20261128-R406 at SECOND_READING.jsonl line 608; FAC-20261128-R407 at SECOND_READING.jsonl line 609; FAC-20261128-R408 at SECOND_READING.jsonl line 610; FAC-20261128-R409 at SECOND_READING.jsonl line 611; FAC-20261128-R410 at SECOND_READING.jsonl line 612; FAC-20261128-R411 at SECOND_READING.jsonl line 613; FAC-20261128-R412 at SECOND_READING.jsonl line 614; FAC-20261128-R413 at SECOND_READING.jsonl line 615; FAC-20261128-R414 at SECOND_READING.jsonl line 616; FAC-20261128-R415 at SECOND_READING.jsonl line 617; FAC-20261128-R1941 at SECOND_READING.jsonl line 618; FAC-20261128-R1942 at SECOND_READING.jsonl line 619; FAC-20261128-R1943 at SECOND_READING.jsonl line 620; FAC-20261128-R1944 at SECOND_READING.jsonl line 621; FAC-20261128-R1945 at SECOND_READING.jsonl line 622; FAC-20261128-R1946 at SECOND_READING.jsonl line 623; FAC-20261128-R1947 at SECOND_READING.jsonl line 624; FAC-20261128-R2459 at SECOND_READING.jsonl line 625; FAC-20261128-R2460 at SECOND_READING.jsonl line 626; FAC-20261128-R2461 at SECOND_READING.jsonl line 627; FAC-20261128-R2462 at SECOND_READING.jsonl line 628; FAC-20261128-R2463 at SECOND_READING.jsonl line 629.

Image locators supplied by the reader: `work/images_20261128/p215_band1.png`; `work/images_20261128/p215_band2.png`; `work/images_20261128/p215_band3.png`.

- Rows 416, 417, 418, 419: **amended**. 2026-11-28 04:15:32 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: the older glossary choices filtered and inductive limit are superseded by revision b. New terminology rows restore direct limit and prescribe filtering at exactly these passages, with identity on the refinement diagram and on each equivalence class [U,x].

Exact event references: FAC-20261128-R416 at SECOND_READING.jsonl line 630; FAC-20261128-R417 at SECOND_READING.jsonl line 631; FAC-20261128-R418 at SECOND_READING.jsonl line 632; FAC-20261128-R419 at SECOND_READING.jsonl line 633.

Image locators supplied by the reader: `work/images_20261128/p215_band1.png`; `work/images_20261128/p215_band2.png`; `work/images_20261128/p215_band3.png`.

- Rows 2946, 2947, 2948, 2949, 2950, 2951, 2952: **confirmed**. 2026-11-28 04:15:32 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Compared each replacement with the just-read definition and cofinal-family paragraph: filtrant/filtrante, limite inductive, and both printed resp. now follow revision b. The groups, refinement maps, equivalence relation, and paired cases are unchanged.

Exact event references: FAC-20261128-R2946 at SECOND_READING.jsonl line 634; FAC-20261128-R2947 at SECOND_READING.jsonl line 635; FAC-20261128-R2948 at SECOND_READING.jsonl line 636; FAC-20261128-R2949 at SECOND_READING.jsonl line 637; FAC-20261128-R2950 at SECOND_READING.jsonl line 638; FAC-20261128-R2951 at SECOND_READING.jsonl line 639; FAC-20261128-R2952 at SECOND_READING.jsonl line 640.

Image locators supplied by the reader: `work/images_20261128/p215_band1.png`; `work/images_20261128/p215_band2.png`; `work/images_20261128/p215_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-215 END -->

### Printed page 216

- Scan: PDF page 21, scan idx 20; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 663-725; `sources/french-corrected/fac_body.tex`, lines 663-725.
- English comparison: `sources/english/components/021_I_3_23_homomorphisms_of_sheaves.tex`, lines 24-34; `022_I_3_24_exact_sequence_general_case.tex`, lines 11-59.
- Visual reading: Full page, three enlarged bands, and 3x crops of coincide and the extra star inspected. Checked all eight diagram nodes and nine arrows, the three left-side tau labels, C0/H0 subscripts, q+1 and q-1, and the first sequence without a terminal zero. Run-in heading and English Gothic alphabets restored. Corrected French adds the diaeresis in coïncide; diplomatic keeps the printed spelling. The extra English editorial footnote was removed; inductive limit follows the glossary.
- Existing corrected-French entries: FAC-FR-C0006 confirmed: print has application tau-star; corrected tau names the auxiliary map I→J whose induced cohomology map is being proved independent. See evidence/p216_tau_star.png and the targeted check event.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'corrected/misprint of the original': 1, 'English/reading': 29, 'English/translation': 2}
- Completed: 2026-11-18 13:04:42 UTC.

<!-- FAC-CONTINUATION-PAGE-216 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 664-726: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 664-726: current printed-page marker block.
- `sources/english/components/021_I_3_23_homomorphisms_of_sheaves.tex`, lines 1-28: whole-component context; header locates printed pages 215-216.
- `sources/english/components/022_I_3_24_exact_sequence_general_case.tex`, lines 1-101: whole-component context; header locates printed pages 216-217.

Reader page accounts (wording retained):

- 2026-11-28 04:16:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 20.

Confirmed scan operations and the two French-layer differences (diaeresis and tau-star -> tau). Amended earlier limit terminology and appended one terminology correction.

Explicitly listed reviewed rows: 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 1948, 1949, 1950, 2464, 2465, 2466, 2467, 2468, 2469, 453, 2953.

Latest row-verdict counts: amended 1; confirmed 43.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 1948, 1949, 1950, 2464, 2465, 2466, 2467, 2468, 2469: **confirmed**. 2026-11-28 04:16:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The new bands confirm all Gothic letters, inline heading/exact-sequence placement, displayed complex and cohomology sequences, and the nine-arrow diagram with three downward tau labels. The first word coincide has one dot on the first i. The print says choice of tau-star below the diagram; corrected tau identifies the refinement function I -> J. The p.214 cochain homotopy k commutes with the coefficient map B -> C, so it preserves the image C_0 and equates the induced cohomology maps. The explanatory footnote is absent from the print.

Exact event references: FAC-20261128-R420 at SECOND_READING.jsonl line 641; FAC-20261128-R421 at SECOND_READING.jsonl line 642; FAC-20261128-R422 at SECOND_READING.jsonl line 643; FAC-20261128-R423 at SECOND_READING.jsonl line 644; FAC-20261128-R424 at SECOND_READING.jsonl line 645; FAC-20261128-R425 at SECOND_READING.jsonl line 646; FAC-20261128-R426 at SECOND_READING.jsonl line 647; FAC-20261128-R427 at SECOND_READING.jsonl line 648; FAC-20261128-R428 at SECOND_READING.jsonl line 649; FAC-20261128-R429 at SECOND_READING.jsonl line 650; FAC-20261128-R430 at SECOND_READING.jsonl line 651; FAC-20261128-R431 at SECOND_READING.jsonl line 652; FAC-20261128-R432 at SECOND_READING.jsonl line 653; FAC-20261128-R433 at SECOND_READING.jsonl line 654; FAC-20261128-R434 at SECOND_READING.jsonl line 655; FAC-20261128-R435 at SECOND_READING.jsonl line 656; FAC-20261128-R436 at SECOND_READING.jsonl line 657; FAC-20261128-R437 at SECOND_READING.jsonl line 658; FAC-20261128-R438 at SECOND_READING.jsonl line 659; FAC-20261128-R439 at SECOND_READING.jsonl line 660; FAC-20261128-R440 at SECOND_READING.jsonl line 661; FAC-20261128-R441 at SECOND_READING.jsonl line 662; FAC-20261128-R442 at SECOND_READING.jsonl line 663; FAC-20261128-R443 at SECOND_READING.jsonl line 664; FAC-20261128-R444 at SECOND_READING.jsonl line 665; FAC-20261128-R445 at SECOND_READING.jsonl line 666; FAC-20261128-R446 at SECOND_READING.jsonl line 667; FAC-20261128-R447 at SECOND_READING.jsonl line 668; FAC-20261128-R448 at SECOND_READING.jsonl line 669; FAC-20261128-R449 at SECOND_READING.jsonl line 670; FAC-20261128-R450 at SECOND_READING.jsonl line 671; FAC-20261128-R451 at SECOND_READING.jsonl line 672; FAC-20261128-R452 at SECOND_READING.jsonl line 673; FAC-20261128-R1948 at SECOND_READING.jsonl line 674; FAC-20261128-R1949 at SECOND_READING.jsonl line 675; FAC-20261128-R1950 at SECOND_READING.jsonl line 676; FAC-20261128-R2464 at SECOND_READING.jsonl line 677; FAC-20261128-R2465 at SECOND_READING.jsonl line 678; FAC-20261128-R2466 at SECOND_READING.jsonl line 679; FAC-20261128-R2467 at SECOND_READING.jsonl line 680; FAC-20261128-R2468 at SECOND_READING.jsonl line 681; FAC-20261128-R2469 at SECOND_READING.jsonl line 682.

Image locators supplied by the reader: `work/images_20261128/p216_band1.png`; `work/images_20261128/p216_band2.png`; `work/images_20261128/p216_band3.png`.

- Rows 453: **amended**. 2026-11-28 04:16:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: revision b supersedes the older inductive-limit glossary choice; the new terminology row restores direct limit with the identical diagram and class map.

Exact event references: FAC-20261128-R453 at SECOND_READING.jsonl line 683.

Image locators supplied by the reader: `work/images_20261128/p216_band1.png`; `work/images_20261128/p216_band2.png`; `work/images_20261128/p216_band3.png`.

- Rows 2953: **confirmed**. 2026-11-28 04:16:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The printed limite inductive refers to the refinement-system quotient just constructed. Direct limit follows revision b and preserves every transition and representative.

Exact event references: FAC-20261128-R2953 at SECOND_READING.jsonl line 684.

Image locators supplied by the reader: `work/images_20261128/p216_band1.png`; `work/images_20261128/p216_band2.png`; `work/images_20261128/p216_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-012: diplomatic lines 666-666; corrected lines 666-666; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

- FR-DIFF-013: diplomatic lines 724-724; corrected lines 724-724; original C IDs: FAC-FR-C0006.
  Association: exact region bytes on the same printed page.

```json
[["^*", ""]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0006: confirmed. - Existing corrected-French entries: FAC-FR-C0006 confirmed: print has application tau-star; corrected tau names the auxiliary map I→J whose induced cohomology map is being proved independent. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 1731.

<!-- FAC-CONTINUATION-PAGE-216 END -->

### Printed page 217

- Scan: PDF page 22, scan idx 21; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 726-784; `sources/french-corrected/fac_body.tex`, lines 726-784.
- English comparison: `sources/english/components/022_I_3_24_exact_sequence_general_case.tex`, lines 61-116; `023_I_3_25_exact_sequence_paracompact_case.tex`, lines 9-10.
- Visual reading: Full page, three enlarged bands, and 3x crops inspected. The parenthetical definition of d has both closing parentheses; C-prime-subscript-0 in the kernel paragraph really has a prime, retained in every layer. All degrees, zero subscripts, memberships, arrows, and the blank after cohomologue à checked. No new French reading change. English Gothic letters and inductive limit repaired; editorial blank-restoration footnote moved out of author text. Audit-script page extraction was tightened to genuine percent-bar markers because an inherited comment repeats printed p. 217; no source marker was changed.
- Existing corrected-French entries: FAC-FR-C0007 confirmed: the inkless blank is retained as quad in the diplomatic layer, and 0 in corrected French follows from tau z=d(tau f). Evidence/p217_blank.png records the scan.
- New changes: {'English/reading': 20, 'English/translation': 2}
- Completed: 2026-11-18 13:05:52 UTC.

<!-- FAC-CONTINUATION-PAGE-217 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 727-785: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 727-785: current printed-page marker block.
- `sources/english/components/022_I_3_24_exact_sequence_general_case.tex`, lines 1-101: whole-component context; header locates printed pages 216-217.
- `sources/english/components/023_I_3_25_exact_sequence_paracompact_case.tex`, lines 1-68: whole-component context; header locates printed pages 217-218.

Reader page accounts (wording retained):

- 2026-11-28 04:17:16 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 21.

Confirmed the original omission of zero and all listed scan operations; inspected and retained the printed U_x. Applied one direct-limit terminology change.

Explicitly listed reviewed rows: 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471, 472, 473, 474, 1951, 1952, 2470, 2471, 2472, 2473, 2474, 2475, 2476, 2477, 2478, 475, 2954.

Latest row-verdict counts: amended 1; confirmed 33.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471, 472, 473, 474, 1951, 1952, 2470, 2471, 2472, 2473, 2474, 2475, 2476, 2477, 2478: **confirmed**. 2026-11-28 04:17:16 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all new 400-dpi bands and enlarged the lemma subscript U_x and the missing-zero passage. U_x is visibly present. The print leaves a blank after cohomologue à; the corrected 0 is forced by tau z=tau(df)=d(tau f) with tau f in C_0^0, making tau z a boundary. Gothic letters, H_0 indices, q+1 exponents, short arrows and inline connecting maps agree. The editorial explanation footnote is absent from the print.

Exact event references: FAC-20261128-R454 at SECOND_READING.jsonl line 685; FAC-20261128-R455 at SECOND_READING.jsonl line 686; FAC-20261128-R456 at SECOND_READING.jsonl line 687; FAC-20261128-R457 at SECOND_READING.jsonl line 688; FAC-20261128-R458 at SECOND_READING.jsonl line 689; FAC-20261128-R459 at SECOND_READING.jsonl line 690; FAC-20261128-R460 at SECOND_READING.jsonl line 691; FAC-20261128-R461 at SECOND_READING.jsonl line 692; FAC-20261128-R462 at SECOND_READING.jsonl line 693; FAC-20261128-R463 at SECOND_READING.jsonl line 694; FAC-20261128-R464 at SECOND_READING.jsonl line 695; FAC-20261128-R465 at SECOND_READING.jsonl line 696; FAC-20261128-R466 at SECOND_READING.jsonl line 697; FAC-20261128-R467 at SECOND_READING.jsonl line 698; FAC-20261128-R468 at SECOND_READING.jsonl line 699; FAC-20261128-R469 at SECOND_READING.jsonl line 700; FAC-20261128-R470 at SECOND_READING.jsonl line 701; FAC-20261128-R471 at SECOND_READING.jsonl line 702; FAC-20261128-R472 at SECOND_READING.jsonl line 703; FAC-20261128-R473 at SECOND_READING.jsonl line 704; FAC-20261128-R474 at SECOND_READING.jsonl line 705; FAC-20261128-R1951 at SECOND_READING.jsonl line 706; FAC-20261128-R1952 at SECOND_READING.jsonl line 707; FAC-20261128-R2470 at SECOND_READING.jsonl line 708; FAC-20261128-R2471 at SECOND_READING.jsonl line 709; FAC-20261128-R2472 at SECOND_READING.jsonl line 710; FAC-20261128-R2473 at SECOND_READING.jsonl line 711; FAC-20261128-R2474 at SECOND_READING.jsonl line 712; FAC-20261128-R2475 at SECOND_READING.jsonl line 713; FAC-20261128-R2476 at SECOND_READING.jsonl line 714; FAC-20261128-R2477 at SECOND_READING.jsonl line 715; FAC-20261128-R2478 at SECOND_READING.jsonl line 716.

Image locators supplied by the reader: `work/images_20261128/p217_band1.png`; `work/images_20261128/p217_band2.png`; `work/images_20261128/p217_band3.png`.

- Rows 475: **amended**. 2026-11-28 04:17:16 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: revision b prescribes direct limit; the appended terminology row restores this wording and adjusts the English article, with the identical refinement-system quotient.

Exact event references: FAC-20261128-R475 at SECOND_READING.jsonl line 717.

Image locators supplied by the reader: `work/images_20261128/p217_band1.png`; `work/images_20261128/p217_band2.png`; `work/images_20261128/p217_band3.png`.

- Rows 2954: **confirmed**. 2026-11-28 04:17:16 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The first sentence visibly reads limite inductive; direct limit with article a follows revision b, without altering the exact sequences or their transition maps.

Exact event references: FAC-20261128-R2954 at SECOND_READING.jsonl line 718.

Image locators supplied by the reader: `work/images_20261128/p217_band1.png`; `work/images_20261128/p217_band2.png`; `work/images_20261128/p217_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-014: diplomatic lines 771-771; corrected lines 771-771; original C IDs: FAC-FR-C0007.
  Association: exact region bytes on the same printed page.

```json
[["\\quad", "$0$"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0007: confirmed. - Existing corrected-French entries: FAC-FR-C0007 confirmed: the inkless blank is retained as quad in the diplomatic layer, and 0 in corrected French follows from tau z=d(tau f). Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 1831.

<!-- FAC-CONTINUATION-PAGE-217 END -->

### Printed page 218

- Scan: PDF page 23, scan idx 22; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 785-840; `sources/french-corrected/fac_body.tex`, lines 785-840.
- English comparison: `sources/english/components/023_I_3_25_exact_sequence_paracompact_case.tex`, lines 13-76 after edits; `024_I_3_26_cohomology_of_closed_subspace.tex`, lines 9-21.
- Visual reading: Full 400-dpi page and all enlarged bands read. Five 3x crops distinguish the real closure bar, the unbarred W_j in (a), plain U, beta(b)_x, and the comma before the restricted-intersection equality. FAC-FR-T0019 is withdrawn: the original has W_j, and all layers now reproduce that reading. Gothic alphabets restored in English; three editorial footnotes and a repeated explanatory composite display removed from the translated author text. Checked q degrees, zero subscripts, x0/xk indices, inequality glyphs, every prime, and the continuation commutant at the page end.
- Existing corrected-French entries: FAC-FR-C0008, C0009, C0010 confirmed, with explicit section/restriction maps in CHECK_EVENTS. FAC-FR-T0019 rejected and reverted in both French layers and English: there is no bar in condition (a), while the preceding closure has a separate visible bar. This is a transcription reversal, not a newly discovered original misprint.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'English/reading': 25, 'English/translation': 5}
- Completed: 2026-11-18 13:07:13 UTC.

<!-- FAC-CONTINUATION-PAGE-218 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 786-839: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 786-839: current printed-page marker block.
- `sources/english/components/023_I_3_25_exact_sequence_paracompact_case.tex`, lines 1-68: whole-component context; header locates printed pages 217-218.
- `sources/english/components/024_I_3_26_cohomology_of_closed_subspace.tex`, lines 1-45: whole-component context; header locates printed pages 218-219.

Reader page accounts (wording retained):

- 2026-11-28 04:18:04 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 22.

Confirmed three current original-print repairs and all listed scan operations; the unbarred W_j is retained. Added two resp. terminology rows.

Explicitly listed reviewed rows: 476, 477, 478, 479, 480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490, 491, 492, 493, 494, 495, 496, 497, 498, 499, 500, 501, 502, 503, 504, 505, 506, 507, 1953, 1954, 1955, 1956, 1957, 1958, 2479, 2480, 2481, 2482, 2483, 2484, 2485, 2486, 2487, 2488, 2489, 2490, 2491, 2492, 2493, 2494, 2495, 2496, 2497, 2498, 2499, 2500, 2501, 2955, 2956.

Latest row-verdict counts: confirmed 63.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 476, 477, 478, 479, 480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490, 491, 492, 493, 494, 495, 496, 497, 498, 499, 500, 501, 502, 503, 504, 505, 506, 507, 1953, 1954, 1955, 1956, 1957, 1958, 2479, 2480, 2481, 2482, 2483, 2484, 2485, 2486, 2487, 2488, 2489, 2490, 2491, 2492, 2493, 2494, 2495, 2496, 2497, 2498, 2499, 2500, 2501: **confirmed**. 2026-11-28 04:18:04 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three new 400-dpi bands and enlarged W_j, beta(b)_x and the stray comma. Condition (a) has unbarred W_j, compared with the closure bar in the preceding line. The print has plain U in C_0^q(U,C), a subscript x on beta(b), and a comma before the restriction-set equality. Corrected U in Gothic denotes the covering (U_x); the lift equality is an equality of sections beta_Ux0(b)=f restricted to U_x0, with restriction to the common intersection; the isolated stalk subscript x is removed. The equality U_prime=Y intersect U is retained without the stray comma. All short arrows, inline/display positions, empty-set glyphs and centered i-index ellipses match. The removed editorial footnotes and extra composite display are absent from the scan.

Exact event references: FAC-20261128-R476 at SECOND_READING.jsonl line 719; FAC-20261128-R477 at SECOND_READING.jsonl line 720; FAC-20261128-R478 at SECOND_READING.jsonl line 721; FAC-20261128-R479 at SECOND_READING.jsonl line 722; FAC-20261128-R480 at SECOND_READING.jsonl line 723; FAC-20261128-R481 at SECOND_READING.jsonl line 724; FAC-20261128-R482 at SECOND_READING.jsonl line 725; FAC-20261128-R483 at SECOND_READING.jsonl line 726; FAC-20261128-R484 at SECOND_READING.jsonl line 727; FAC-20261128-R485 at SECOND_READING.jsonl line 728; FAC-20261128-R486 at SECOND_READING.jsonl line 729; FAC-20261128-R487 at SECOND_READING.jsonl line 730; FAC-20261128-R488 at SECOND_READING.jsonl line 731; FAC-20261128-R489 at SECOND_READING.jsonl line 732; FAC-20261128-R490 at SECOND_READING.jsonl line 733; FAC-20261128-R491 at SECOND_READING.jsonl line 734; FAC-20261128-R492 at SECOND_READING.jsonl line 735; FAC-20261128-R493 at SECOND_READING.jsonl line 736; FAC-20261128-R494 at SECOND_READING.jsonl line 737; FAC-20261128-R495 at SECOND_READING.jsonl line 738; FAC-20261128-R496 at SECOND_READING.jsonl line 739; FAC-20261128-R497 at SECOND_READING.jsonl line 740; FAC-20261128-R498 at SECOND_READING.jsonl line 741; FAC-20261128-R499 at SECOND_READING.jsonl line 742; FAC-20261128-R500 at SECOND_READING.jsonl line 743; FAC-20261128-R501 at SECOND_READING.jsonl line 744; FAC-20261128-R502 at SECOND_READING.jsonl line 745; FAC-20261128-R503 at SECOND_READING.jsonl line 746; FAC-20261128-R504 at SECOND_READING.jsonl line 747; FAC-20261128-R505 at SECOND_READING.jsonl line 748; FAC-20261128-R506 at SECOND_READING.jsonl line 749; FAC-20261128-R507 at SECOND_READING.jsonl line 750; FAC-20261128-R1953 at SECOND_READING.jsonl line 751; FAC-20261128-R1954 at SECOND_READING.jsonl line 752; FAC-20261128-R1955 at SECOND_READING.jsonl line 753; FAC-20261128-R1956 at SECOND_READING.jsonl line 754; FAC-20261128-R1957 at SECOND_READING.jsonl line 755; FAC-20261128-R1958 at SECOND_READING.jsonl line 756; FAC-20261128-R2479 at SECOND_READING.jsonl line 757; FAC-20261128-R2480 at SECOND_READING.jsonl line 758; FAC-20261128-R2481 at SECOND_READING.jsonl line 759; FAC-20261128-R2482 at SECOND_READING.jsonl line 760; FAC-20261128-R2483 at SECOND_READING.jsonl line 761; FAC-20261128-R2484 at SECOND_READING.jsonl line 762; FAC-20261128-R2485 at SECOND_READING.jsonl line 763; FAC-20261128-R2486 at SECOND_READING.jsonl line 764; FAC-20261128-R2487 at SECOND_READING.jsonl line 765; FAC-20261128-R2488 at SECOND_READING.jsonl line 766; FAC-20261128-R2489 at SECOND_READING.jsonl line 767; FAC-20261128-R2490 at SECOND_READING.jsonl line 768; FAC-20261128-R2491 at SECOND_READING.jsonl line 769; FAC-20261128-R2492 at SECOND_READING.jsonl line 770; FAC-20261128-R2493 at SECOND_READING.jsonl line 771; FAC-20261128-R2494 at SECOND_READING.jsonl line 772; FAC-20261128-R2495 at SECOND_READING.jsonl line 773; FAC-20261128-R2496 at SECOND_READING.jsonl line 774; FAC-20261128-R2497 at SECOND_READING.jsonl line 775; FAC-20261128-R2498 at SECOND_READING.jsonl line 776; FAC-20261128-R2499 at SECOND_READING.jsonl line 777; FAC-20261128-R2500 at SECOND_READING.jsonl line 778; FAC-20261128-R2501 at SECOND_READING.jsonl line 779.

Image locators supplied by the reader: `work/images_20261128/p218_band1.png`; `work/images_20261128/p218_band2.png`; `work/images_20261128/p218_band3.png`.

- Rows 2955, 2956: **confirmed**. 2026-11-28 04:18:04 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Both resp. abbreviations are visible in the enlarged condition (a); the two formula pairs are unchanged and now follow revision b.

Exact event references: FAC-20261128-R2955 at SECOND_READING.jsonl line 780; FAC-20261128-R2956 at SECOND_READING.jsonl line 781.

Image locators supplied by the reader: `work/images_20261128/p218_band1.png`; `work/images_20261128/p218_band2.png`; `work/images_20261128/p218_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-015: diplomatic lines 827-827; corrected lines 827-827; original C IDs: FAC-FR-C0008, FAC-FR-C0009.
  Association: exact region bytes on the same printed page.

```json
[["", "\\mathfrak{"], ["", "}"], ["_x", ""]]
```

- FR-DIFF-016: diplomatic lines 839-839; corrected lines 839-839; original C IDs: FAC-FR-C0010.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[[",", " "]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0008: confirmed. - Existing corrected-French entries: FAC-FR-C0008, C0009, C0010 confirmed, with explicit section/restriction maps in CHECK_EVENTS. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 1920.

- FAC-FR-C0009: confirmed. - Existing corrected-French entries: FAC-FR-C0008, C0009, C0010 confirmed, with explicit section/restriction maps in CHECK_EVENTS. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 1920.

- FAC-FR-C0010: confirmed. - Existing corrected-French entries: FAC-FR-C0008, C0009, C0010 confirmed, with explicit section/restriction maps in CHECK_EVENTS. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 1920.

<!-- FAC-CONTINUATION-PAGE-218 END -->

### Printed page 219

- Scan: PDF page 24, scan idx 23; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 839-885; `sources/french-corrected/fac_body.tex`, lines 839-885.
- English comparison: `sources/english/components/024_I_3_26_cohomology_of_closed_subspace.tex`, lines 22-67; `025_I_4_27_double_complexes.tex`, lines 8-47.
- Visual reading: Full page and three enlarged bands read; 3x accent crop inspected. Checked the continuation from p. 218, all covering primes, restriction arrows, the three double-complex identities and both edge-cohomology identifications (I/II, p/0 and 0/q). Restored centered bold §4, run-in bold heading 27, side placement of the displayed summation indices, and paragraph continuity across the page marker. The English formulas regain Gothic F/G. Printed coincide remains diplomatic and is corrected to coïncide.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'corrected/misprint of the original': 1, 'English/reading': 14}
- Completed: 2026-11-18 13:08:33 UTC.

<!-- FAC-CONTINUATION-PAGE-219 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 840-886: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 840-886: current printed-page marker block.
- `sources/english/components/024_I_3_26_cohomology_of_closed_subspace.tex`, lines 1-45: whole-component context; header locates printed pages 218-219.
- `sources/english/components/025_I_4_27_double_complexes.tex`, lines 1-58: whole-component context; header locates printed pages 219-220.

Reader page accounts (wording retained):

- 2026-11-28 04:18:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 23.

Confirmed all listed operations and the corrected-only diaeresis; all mathematical tokens of the French layers agree.

Explicitly listed reviewed rows: 508, 509, 510, 511, 512, 513, 514, 515, 516, 517, 518, 519, 520, 521, 522, 523, 524, 525, 526, 527, 528, 529, 530, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 2502, 2503, 2504, 2505, 2506, 2507, 2508, 2509, 2510, 2511, 2512, 2513.

Latest row-verdict counts: confirmed 43.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 508, 509, 510, 511, 512, 513, 514, 515, 516, 517, 518, 519, 520, 521, 522, 523, 524, 525, 526, 527, 528, 529, 530, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 2502, 2503, 2504, 2505, 2506, 2507, 2508, 2509, 2510, 2511, 2512, 2513: **confirmed**. 2026-11-28 04:18:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three new 400-dpi bands checked: the p.218 sentence continues without a paragraph break; the restriction and comparison maps and their compatibility run inline; the section-4 heading is centered and heading 27 runs into the definition. The K display has right-side p,q index and degree conditions; the K_I sum is full-size inline with right-side bounds. The double-complex primes, p+1/q+1 degrees, I/II labels and cohomology identifications agree. The final coincide visibly has one dot on the first i; its corrected diaeresis preserves the equality d restricted to K_II=d-double-prime.

Exact event references: FAC-20261128-R508 at SECOND_READING.jsonl line 782; FAC-20261128-R509 at SECOND_READING.jsonl line 783; FAC-20261128-R510 at SECOND_READING.jsonl line 784; FAC-20261128-R511 at SECOND_READING.jsonl line 785; FAC-20261128-R512 at SECOND_READING.jsonl line 786; FAC-20261128-R513 at SECOND_READING.jsonl line 787; FAC-20261128-R514 at SECOND_READING.jsonl line 788; FAC-20261128-R515 at SECOND_READING.jsonl line 789; FAC-20261128-R516 at SECOND_READING.jsonl line 790; FAC-20261128-R517 at SECOND_READING.jsonl line 791; FAC-20261128-R518 at SECOND_READING.jsonl line 792; FAC-20261128-R519 at SECOND_READING.jsonl line 793; FAC-20261128-R520 at SECOND_READING.jsonl line 794; FAC-20261128-R521 at SECOND_READING.jsonl line 795; FAC-20261128-R522 at SECOND_READING.jsonl line 796; FAC-20261128-R523 at SECOND_READING.jsonl line 797; FAC-20261128-R524 at SECOND_READING.jsonl line 798; FAC-20261128-R525 at SECOND_READING.jsonl line 799; FAC-20261128-R526 at SECOND_READING.jsonl line 800; FAC-20261128-R527 at SECOND_READING.jsonl line 801; FAC-20261128-R528 at SECOND_READING.jsonl line 802; FAC-20261128-R529 at SECOND_READING.jsonl line 803; FAC-20261128-R530 at SECOND_READING.jsonl line 804; FAC-20261128-R1959 at SECOND_READING.jsonl line 805; FAC-20261128-R1960 at SECOND_READING.jsonl line 806; FAC-20261128-R1961 at SECOND_READING.jsonl line 807; FAC-20261128-R1962 at SECOND_READING.jsonl line 808; FAC-20261128-R1963 at SECOND_READING.jsonl line 809; FAC-20261128-R1964 at SECOND_READING.jsonl line 810; FAC-20261128-R1965 at SECOND_READING.jsonl line 811; FAC-20261128-R1966 at SECOND_READING.jsonl line 812; FAC-20261128-R2502 at SECOND_READING.jsonl line 813; FAC-20261128-R2503 at SECOND_READING.jsonl line 814; FAC-20261128-R2504 at SECOND_READING.jsonl line 815; FAC-20261128-R2505 at SECOND_READING.jsonl line 816; FAC-20261128-R2506 at SECOND_READING.jsonl line 817; FAC-20261128-R2507 at SECOND_READING.jsonl line 818; FAC-20261128-R2508 at SECOND_READING.jsonl line 819; FAC-20261128-R2509 at SECOND_READING.jsonl line 820; FAC-20261128-R2510 at SECOND_READING.jsonl line 821; FAC-20261128-R2511 at SECOND_READING.jsonl line 822; FAC-20261128-R2512 at SECOND_READING.jsonl line 823; FAC-20261128-R2513 at SECOND_READING.jsonl line 824.

Image locators supplied by the reader: `work/images_20261128/p219_band1.png`; `work/images_20261128/p219_band2.png`; `work/images_20261128/p219_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-017: diplomatic lines 884-884; corrected lines 884-884; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

<!-- FAC-CONTINUATION-PAGE-219 END -->

### Printed page 220

- Scan: PDF page 25, scan idx 24; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 886-933; `sources/french-corrected/fac_body.tex`, lines 886-933.
- English comparison: sources/english/components/025_I_4_27_double_complexes.tex, lines 49-70, and sources/english/components/026_I_4_28_double_complex_from_two_coverings.tex, lines 8-76; each paragraph and formula aligned with corrected French.
- Visual reading: Full page and all three bands read; enlarged filtration, degree-order, and missing-hat crops saved in evidence. Proposition, indices, signs, rho maps, sum bounds, Gothic alphabets, heading 28, and punctuation checked.
- Existing corrected-French entries: FAC-FR-C0011, C0012, and C0013 confirmed at high confidence from scan and explicit projection/restriction maps; diplomatic omissions and order retained. Editorial explanations removed from English body for separate notes.
- Second-reading revision (2026-11-18 15:08:27 UTC): FAC-FR-C0011 withdrawn. The ambient direct sum already runs over p,q>=0; q>=h selects its same components, each included by the identity. Restore the printed bound in corrected French and English. C0012 and C0013 remain confirmed. Historical row 534 retains its typesetting operation and receives amended evidence; the restoration is logged by appended rows.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'as-printed/typesetting': 3, 'corrected/typesetting': 3, 'English/reading': 14, 'English/translation': 3}
- Completed: 2026-11-18 13:12:08 UTC.

<!-- FAC-CONTINUATION-PAGE-220 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 887-932: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 887-932: current printed-page marker block.
- `sources/english/components/025_I_4_27_double_complexes.tex`, lines 1-58: whole-component context; header locates printed pages 219-220.
- `sources/english/components/026_I_4_28_double_complex_from_two_coverings.tex`, lines 1-89: whole-component context; header locates printed pages 220-221.

Reader page accounts (wording retained):

- 2026-11-28 04:22:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 24.

Confirmed C0012 by the quotient projection to the q=h row and C0013 by the restriction domain. Confirmed withdrawal of C0011; explicit componentwise identity of the ambient-index sums. Enlarged evidence continuation_p220_indices.png and continuation_p220_hat.png. English paragraphs of nos27-28 compared through the commuting coboundary identities; later no28 paragraphs reserved for p221.

Explicitly listed reviewed rows: 531, 532, 533, 534, 535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 548, 549, 550, 551, 552, 553, 554, 555, 1877, 1878, 1879, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 2514, 2515, 2516, 2517, 2518, 2519, 2520, 2521, 2522, 2523, 2524, 2525, 2526, 2527, 2528, 2535, 2536, 2537, 2538, 2539, 2540, 2541.

Latest row-verdict counts: amended 1; confirmed 58.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 531, 532, 533, 534, 535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 548, 549, 550, 551, 552, 553, 554, 555, 1877, 1878, 1879, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 2514, 2515, 2516, 2517, 2518, 2519, 2520, 2521, 2522, 2523, 2524, 2525, 2526, 2527, 2528, 2535, 2536, 2537, 2538, 2539, 2540, 2541: **confirmed**. 2026-11-28 04:21:59 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three 400-dpi bands and the enlarged indices/hat details confirm the Gothic F, inline and displayed positions, side bounds, centered ellipses, and ordinary arrows. The print has H_I^{h,n-h}; the quotient projection sends the degree-n class of (x^{p,q}) to x^{n-h,h}, with inverse insertion in bidegree (n-h,h), so the corrected H_I^{n-h,h} is justified. The restriction rho_k is from sections on U with i_k omitted to sections on the full intersection, requiring the hat absent in the print. FAC-FR-C0011 remains withdrawn: the p range is the ambient p>=0 bigrading on p219, so both sum notations have identical indexed summands and the componentwise identity is their isomorphism. The removed editorial footnotes are absent in the scan; historical evidence that a corrected bound remained is superseded by rows1877-1879.

Exact event references: FAC-20261128-R531 at SECOND_READING.jsonl line 825; FAC-20261128-R532 at SECOND_READING.jsonl line 826; FAC-20261128-R533 at SECOND_READING.jsonl line 827; FAC-20261128-R534 at SECOND_READING.jsonl line 828; FAC-20261128-R535 at SECOND_READING.jsonl line 829; FAC-20261128-R536 at SECOND_READING.jsonl line 830; FAC-20261128-R537 at SECOND_READING.jsonl line 831; FAC-20261128-R538 at SECOND_READING.jsonl line 832; FAC-20261128-R539 at SECOND_READING.jsonl line 833; FAC-20261128-R540 at SECOND_READING.jsonl line 834; FAC-20261128-R541 at SECOND_READING.jsonl line 835; FAC-20261128-R542 at SECOND_READING.jsonl line 836; FAC-20261128-R543 at SECOND_READING.jsonl line 837; FAC-20261128-R544 at SECOND_READING.jsonl line 838; FAC-20261128-R545 at SECOND_READING.jsonl line 839; FAC-20261128-R546 at SECOND_READING.jsonl line 840; FAC-20261128-R547 at SECOND_READING.jsonl line 841; FAC-20261128-R548 at SECOND_READING.jsonl line 842; FAC-20261128-R549 at SECOND_READING.jsonl line 843; FAC-20261128-R550 at SECOND_READING.jsonl line 844; FAC-20261128-R551 at SECOND_READING.jsonl line 845; FAC-20261128-R552 at SECOND_READING.jsonl line 846; FAC-20261128-R553 at SECOND_READING.jsonl line 847; FAC-20261128-R554 at SECOND_READING.jsonl line 848; FAC-20261128-R555 at SECOND_READING.jsonl line 849; FAC-20261128-R1877 at SECOND_READING.jsonl line 850; FAC-20261128-R1878 at SECOND_READING.jsonl line 851; FAC-20261128-R1879 at SECOND_READING.jsonl line 852; FAC-20261128-R1968 at SECOND_READING.jsonl line 853; FAC-20261128-R1969 at SECOND_READING.jsonl line 854; FAC-20261128-R1970 at SECOND_READING.jsonl line 855; FAC-20261128-R1971 at SECOND_READING.jsonl line 856; FAC-20261128-R1972 at SECOND_READING.jsonl line 857; FAC-20261128-R1973 at SECOND_READING.jsonl line 858; FAC-20261128-R1974 at SECOND_READING.jsonl line 859; FAC-20261128-R1975 at SECOND_READING.jsonl line 860; FAC-20261128-R2514 at SECOND_READING.jsonl line 861; FAC-20261128-R2515 at SECOND_READING.jsonl line 862; FAC-20261128-R2516 at SECOND_READING.jsonl line 863; FAC-20261128-R2517 at SECOND_READING.jsonl line 864; FAC-20261128-R2518 at SECOND_READING.jsonl line 865; FAC-20261128-R2519 at SECOND_READING.jsonl line 866; FAC-20261128-R2520 at SECOND_READING.jsonl line 867; FAC-20261128-R2521 at SECOND_READING.jsonl line 868; FAC-20261128-R2522 at SECOND_READING.jsonl line 869; FAC-20261128-R2523 at SECOND_READING.jsonl line 870; FAC-20261128-R2524 at SECOND_READING.jsonl line 871; FAC-20261128-R2525 at SECOND_READING.jsonl line 872; FAC-20261128-R2526 at SECOND_READING.jsonl line 873; FAC-20261128-R2527 at SECOND_READING.jsonl line 874; FAC-20261128-R2528 at SECOND_READING.jsonl line 875; FAC-20261128-R2535 at SECOND_READING.jsonl line 876; FAC-20261128-R2536 at SECOND_READING.jsonl line 877; FAC-20261128-R2537 at SECOND_READING.jsonl line 878; FAC-20261128-R2538 at SECOND_READING.jsonl line 879; FAC-20261128-R2539 at SECOND_READING.jsonl line 880; FAC-20261128-R2540 at SECOND_READING.jsonl line 881; FAC-20261128-R2541 at SECOND_READING.jsonl line 882.

Image locators supplied by the reader: `work/images_20261128/p220_band1.png`; `work/images_20261128/p220_band2.png`; `work/images_20261128/p220_band3.png`.

- Rows 1967: **amended**. 2026-11-28 04:21:59 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: the scan states a bijection from one cohomology group onto the other in prose, with no arrow formula. The subsequent row2514 restores that wording and its italic scope; retain that repair rather than the intermediate inline arrow.

Exact event references: FAC-20261128-R1967 at SECOND_READING.jsonl line 883.

Image locators supplied by the reader: `work/images_20261128/p220_band1.png`; `work/images_20261128/p220_band2.png`; `work/images_20261128/p220_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-018: diplomatic lines 898-898; corrected lines 898-898; original C IDs: FAC-FR-C0012.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "n-"], ["n-", ""]]
```

- FR-DIFF-019: diplomatic lines 925-925; corrected lines 925-925; original C IDs: FAC-FR-C0013.
  Association: exact region bytes on the same printed page.

```json
[["", "\\hat{"], ["", "}"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0011: withdrawn. - Second-reading revision (2026-11-18 15:08:27 UTC): FAC-FR-C0011 withdrawn. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2140.

- FAC-FR-C0012: confirmed. C0012 and C0013 remain confirmed. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2140.

- FAC-FR-C0013: confirmed. C0012 and C0013 remain confirmed. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2140.

<!-- FAC-CONTINUATION-PAGE-220 END -->

### Printed page 221

- Scan: PDF page 26, scan idx 25; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 932-998; `sources/french-corrected/fac_body.tex`, lines 932-998.
- English comparison: sources/english/components/026_I_4_28_double_complex_from_two_coverings.tex, lines 77-133, and sources/english/components/027_I_4_29_applications.tex, lines 9-67.
- Visual reading: Full page, three bands, and enlarged composition/accent crops inspected. Gothic U/V/W/F, I/II, primes, refinement inequalities, all proposition and lemma statements, and paragraph boundary checked.
- Existing corrected-French entries: FAC-FR-C0014 (coincide) and C0015 (composition order) confirmed at high confidence. The source maps explicitly yield inverse iota-double-prime composed with iota-prime. No new original slip identified.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 33, 'English/translation': 1}
- Completed: 2026-11-18 13:12:44 UTC.

<!-- FAC-CONTINUATION-PAGE-221 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 933-998: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 933-998: current printed-page marker block.
- `sources/english/components/026_I_4_28_double_complex_from_two_coverings.tex`, lines 1-89: whole-component context; header locates printed pages 220-221.
- `sources/english/components/027_I_4_29_applications.tex`, lines 1-111: whole-component context; header locates printed pages 221-222.

Reader page accounts (wording retained):

- 2026-11-28 04:22:54 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 25.

Confirmed composition correction by explicit domain/codomain and action on classes; accent repair. Added centered-subscript-dot repairs in all three layers after 3x inspection. Compared no28 continuation and no29 through the last paragraph. Evidence continuation_p221_composition.png and continuation_p221_subscripts.png.

Explicitly listed reviewed rows: 556, 557, 558, 559, 560, 561, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577, 578, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 2529, 2530, 2531, 2532, 2533, 2534, 2542, 2543, 2544, 2545, 2546, 2547, 2548, 2549, 2550, 2551, 2934, 2935, 2957, 2958, 2959.

Latest row-verdict counts: confirmed 71.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 556, 557, 558, 559, 560, 561, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577, 578, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 2529, 2530, 2531, 2532, 2533, 2534, 2542, 2543, 2544, 2545, 2546, 2547, 2548, 2549, 2550, 2551, 2934, 2935, 2957, 2958, 2959: **confirmed**. 2026-11-28 05:28:05 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three bands and enlarged the composition/accent and subscript details. Confirmed Gothic F/U/V/W, I/II subscripts, p exponent in the sign, primes of iota, full inline products with side bounds, the inline statement maps and final displayed map, and the same-paragraph continuations. The five j-index ellipses per layer are centered; new rows2957-2959 restore them. C0015 composition repair retained (the prior reason mislabelled this C0014; C0014 is the separate coincide to coïncide spelling repair): iota prime maps H(U) into H(U,V), and the inverse of iota double-prime maps H(U,V) to H(V), so their composite on [f] is (iota double-prime)^(-1)(iota prime([f])). The reverse order printed cannot be evaluated on that domain. The print has coincide with one dot, and the corrected accent is justified. No added footnote occurs in print. French respectivement remains full English respectively here.

Exact event references: FAC-20261128-R556 at SECOND_READING.jsonl line 3096; FAC-20261128-R557 at SECOND_READING.jsonl line 3097; FAC-20261128-R558 at SECOND_READING.jsonl line 3098; FAC-20261128-R559 at SECOND_READING.jsonl line 3099; FAC-20261128-R560 at SECOND_READING.jsonl line 3100; FAC-20261128-R561 at SECOND_READING.jsonl line 3101; FAC-20261128-R562 at SECOND_READING.jsonl line 3102; FAC-20261128-R563 at SECOND_READING.jsonl line 3103; FAC-20261128-R564 at SECOND_READING.jsonl line 3104; FAC-20261128-R565 at SECOND_READING.jsonl line 3105; FAC-20261128-R566 at SECOND_READING.jsonl line 3106; FAC-20261128-R567 at SECOND_READING.jsonl line 3107; FAC-20261128-R568 at SECOND_READING.jsonl line 3108; FAC-20261128-R569 at SECOND_READING.jsonl line 3109; FAC-20261128-R570 at SECOND_READING.jsonl line 3110; FAC-20261128-R571 at SECOND_READING.jsonl line 3111; FAC-20261128-R572 at SECOND_READING.jsonl line 3112; FAC-20261128-R573 at SECOND_READING.jsonl line 3113; FAC-20261128-R574 at SECOND_READING.jsonl line 3114; FAC-20261128-R575 at SECOND_READING.jsonl line 3115; FAC-20261128-R576 at SECOND_READING.jsonl line 3116; FAC-20261128-R577 at SECOND_READING.jsonl line 3117; FAC-20261128-R578 at SECOND_READING.jsonl line 3118; FAC-20261128-R579 at SECOND_READING.jsonl line 3119; FAC-20261128-R580 at SECOND_READING.jsonl line 3120; FAC-20261128-R581 at SECOND_READING.jsonl line 3121; FAC-20261128-R582 at SECOND_READING.jsonl line 3122; FAC-20261128-R583 at SECOND_READING.jsonl line 3123; FAC-20261128-R584 at SECOND_READING.jsonl line 3124; FAC-20261128-R585 at SECOND_READING.jsonl line 3125; FAC-20261128-R586 at SECOND_READING.jsonl line 3126; FAC-20261128-R587 at SECOND_READING.jsonl line 3127; FAC-20261128-R588 at SECOND_READING.jsonl line 3128; FAC-20261128-R589 at SECOND_READING.jsonl line 3129; FAC-20261128-R590 at SECOND_READING.jsonl line 3130; FAC-20261128-R591 at SECOND_READING.jsonl line 3131; FAC-20261128-R1976 at SECOND_READING.jsonl line 3132; FAC-20261128-R1977 at SECOND_READING.jsonl line 3133; FAC-20261128-R1978 at SECOND_READING.jsonl line 3134; FAC-20261128-R1979 at SECOND_READING.jsonl line 3135; FAC-20261128-R1980 at SECOND_READING.jsonl line 3136; FAC-20261128-R1981 at SECOND_READING.jsonl line 3137; FAC-20261128-R1982 at SECOND_READING.jsonl line 3138; FAC-20261128-R1983 at SECOND_READING.jsonl line 3139; FAC-20261128-R1984 at SECOND_READING.jsonl line 3140; FAC-20261128-R1985 at SECOND_READING.jsonl line 3141; FAC-20261128-R1986 at SECOND_READING.jsonl line 3142; FAC-20261128-R1987 at SECOND_READING.jsonl line 3143; FAC-20261128-R1988 at SECOND_READING.jsonl line 3144; FAC-20261128-R1989 at SECOND_READING.jsonl line 3145; FAC-20261128-R2529 at SECOND_READING.jsonl line 3146; FAC-20261128-R2530 at SECOND_READING.jsonl line 3147; FAC-20261128-R2531 at SECOND_READING.jsonl line 3148; FAC-20261128-R2532 at SECOND_READING.jsonl line 3149; FAC-20261128-R2533 at SECOND_READING.jsonl line 3150; FAC-20261128-R2534 at SECOND_READING.jsonl line 3151; FAC-20261128-R2542 at SECOND_READING.jsonl line 3152; FAC-20261128-R2543 at SECOND_READING.jsonl line 3153; FAC-20261128-R2544 at SECOND_READING.jsonl line 3154; FAC-20261128-R2545 at SECOND_READING.jsonl line 3155; FAC-20261128-R2546 at SECOND_READING.jsonl line 3156; FAC-20261128-R2547 at SECOND_READING.jsonl line 3157; FAC-20261128-R2548 at SECOND_READING.jsonl line 3158; FAC-20261128-R2549 at SECOND_READING.jsonl line 3159; FAC-20261128-R2550 at SECOND_READING.jsonl line 3160; FAC-20261128-R2551 at SECOND_READING.jsonl line 3161; FAC-20261128-R2934 at SECOND_READING.jsonl line 3162; FAC-20261128-R2935 at SECOND_READING.jsonl line 3163; FAC-20261128-R2957 at SECOND_READING.jsonl line 3164; FAC-20261128-R2958 at SECOND_READING.jsonl line 3165; FAC-20261128-R2959 at SECOND_READING.jsonl line 3166.

Image locators supplied by the reader: `work/images_20261128/p221_band1.png`; `work/images_20261128/p221_band2.png`; `work/images_20261128/p221_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-020: diplomatic lines 987-987; corrected lines 987-987; original C IDs: FAC-FR-C0014, FAC-FR-C0015.
  Association: exact region bytes on the same printed page.

```json
[["", "'^{-1}"], ["'^{-1}", ""], ["i", "ï"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0014: confirmed. - Existing corrected-French entries: FAC-FR-C0014 (coincide) and C0015 (composition order) confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2257.

- FAC-FR-C0015: confirmed. - Existing corrected-French entries: FAC-FR-C0014 (coincide) and C0015 (composition order) confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2257.

<!-- FAC-CONTINUATION-PAGE-221 END -->

### Printed page 222

- Scan: PDF page 27, scan idx 26; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 999-1066; `sources/french-corrected/fac_body.tex`, lines 999-1066.
- English comparison: sources/english/components/027_I_4_29_applications.tex, lines 69-150, and sources/english/components/028_II_1_30_spaces_condition_A.tex, Chapter II heading and opening sentence lines 6-12.
- Visual reading: Full page, all bands, and enlarged terminal-index, domain, and b-prime crops inspected. Full cochain identity, primes and signs, theorem conditions, lim-alpha, references, chapter heading and field convention checked. Original probabilistic wording in Remark 1 retained as author text.
- Existing corrected-French entries: FAC-FR-C0016 and C0017 confirmed at high confidence. The concatenation/restriction map and iota-prime domain justify the corrected formulas. Degree-zero part of the homotopy argument reserved for explanatory notes, with no author-text insertion.
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2, 'English/reading': 14, 'English/translation': 4}
- Completed: 2026-11-18 13:13:51 UTC.

<!-- FAC-CONTINUATION-PAGE-222 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 999-1066: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 999-1066: current printed-page marker block.
- `sources/english/components/027_I_4_29_applications.tex`, lines 1-111: whole-component context; header locates printed pages 221-222.
- `sources/english/components/028_II_1_30_spaces_condition_A.tex`, lines 1-83: whole-component context; header locates printed pages 222-224.

Reader page accounts (wording retained):

- 2026-11-28 04:23:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 26.

Confirmed terminal cochain-index correction by counting n+1 arguments and the restriction domain; confirmed iota-prime source correction. Updated direct limit. Original unproved probability remark is preserved as author text, not asserted by this run. Enlarged evidence continuation_p222_cochain.png and continuation_p222_domain.png.

Explicitly listed reviewed rows: 592, 593, 594, 595, 596, 597, 598, 599, 600, 601, 602, 603, 604, 605, 606, 607, 608, 609, 610, 611, 612, 613, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 2552, 2553, 2554, 2555, 2556, 2557, 2558, 2559, 2560, 2561, 2562, 2563, 2564, 2960.

Latest row-verdict counts: amended 1; confirmed 42.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 592, 593, 594, 595, 596, 597, 598, 599, 600, 601, 602, 603, 604, 605, 606, 607, 608, 609, 611, 612, 613, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 2552, 2553, 2554, 2555, 2556, 2557, 2558, 2559, 2560, 2561, 2562, 2563, 2564, 2960: **confirmed**. 2026-11-28 04:23:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Three 400-dpi bands and enlarged cochain/domain details confirm the small exponents, i/j subscripts, Gothic letters, centered ellipses, short arrows, inline memberships and statement maps, display punctuation, and separate (b-prime) prose paragraph. The printed final tau j_{n-p} supplies n+2 arguments to an n-cochain and exceeds the listed j tuple; the corrected tau j_{n-p-1} supplies (p+1)+(n-p)=n+1 arguments and matches the following inclusion. The corrected iota-prime domain is H^n(U,F), by its previously defined cochain action restricting U-sections to intersections with V; printed V is retained diplomatically. The editorial footnotes are absent. The English direct-limit update is the prescribed name for the same sigma diagram and quotient classes. ChapterII heading and K convention checked against component028.

Exact event references: FAC-20261128-R592 at SECOND_READING.jsonl line 955; FAC-20261128-R593 at SECOND_READING.jsonl line 956; FAC-20261128-R594 at SECOND_READING.jsonl line 957; FAC-20261128-R595 at SECOND_READING.jsonl line 958; FAC-20261128-R596 at SECOND_READING.jsonl line 959; FAC-20261128-R597 at SECOND_READING.jsonl line 960; FAC-20261128-R598 at SECOND_READING.jsonl line 961; FAC-20261128-R599 at SECOND_READING.jsonl line 962; FAC-20261128-R600 at SECOND_READING.jsonl line 963; FAC-20261128-R601 at SECOND_READING.jsonl line 964; FAC-20261128-R602 at SECOND_READING.jsonl line 965; FAC-20261128-R603 at SECOND_READING.jsonl line 966; FAC-20261128-R604 at SECOND_READING.jsonl line 967; FAC-20261128-R605 at SECOND_READING.jsonl line 968; FAC-20261128-R606 at SECOND_READING.jsonl line 969; FAC-20261128-R607 at SECOND_READING.jsonl line 970; FAC-20261128-R608 at SECOND_READING.jsonl line 971; FAC-20261128-R609 at SECOND_READING.jsonl line 972; FAC-20261128-R611 at SECOND_READING.jsonl line 973; FAC-20261128-R612 at SECOND_READING.jsonl line 974; FAC-20261128-R613 at SECOND_READING.jsonl line 975; FAC-20261128-R1990 at SECOND_READING.jsonl line 976; FAC-20261128-R1991 at SECOND_READING.jsonl line 977; FAC-20261128-R1992 at SECOND_READING.jsonl line 978; FAC-20261128-R1993 at SECOND_READING.jsonl line 979; FAC-20261128-R1994 at SECOND_READING.jsonl line 980; FAC-20261128-R1995 at SECOND_READING.jsonl line 981; FAC-20261128-R1996 at SECOND_READING.jsonl line 982; FAC-20261128-R2552 at SECOND_READING.jsonl line 983; FAC-20261128-R2553 at SECOND_READING.jsonl line 984; FAC-20261128-R2554 at SECOND_READING.jsonl line 985; FAC-20261128-R2555 at SECOND_READING.jsonl line 986; FAC-20261128-R2556 at SECOND_READING.jsonl line 987; FAC-20261128-R2557 at SECOND_READING.jsonl line 988; FAC-20261128-R2558 at SECOND_READING.jsonl line 989; FAC-20261128-R2559 at SECOND_READING.jsonl line 990; FAC-20261128-R2560 at SECOND_READING.jsonl line 991; FAC-20261128-R2561 at SECOND_READING.jsonl line 992; FAC-20261128-R2562 at SECOND_READING.jsonl line 993; FAC-20261128-R2563 at SECOND_READING.jsonl line 994; FAC-20261128-R2564 at SECOND_READING.jsonl line 995; FAC-20261128-R2960 at SECOND_READING.jsonl line 996.

Image locators supplied by the reader: `work/images_20261128/p222_band1.png`; `work/images_20261128/p222_band2.png`; `work/images_20261128/p222_band3.png`.

- Rows 610: **amended**. 2026-11-28 04:23:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: the 19 November standard supersedes the older glossary and prescribes direct limit. Row2960 restores that term without changing the covering diagram, structure maps, or quotient classes.

Exact event references: FAC-20261128-R610 at SECOND_READING.jsonl line 997.

Image locators supplied by the reader: `work/images_20261128/p222_band1.png`; `work/images_20261128/p222_band2.png`; `work/images_20261128/p222_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-021: diplomatic lines 1019-1019; corrected lines 1019-1019; original C IDs: FAC-FR-C0016.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "-1"]]
```

- FR-DIFF-022: diplomatic lines 1036-1036; corrected lines 1036-1036; original C IDs: FAC-FR-C0017.
  Association: exact region bytes on the same printed page.

```json
[["V", "U"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0016: confirmed. - Existing corrected-French entries: FAC-FR-C0016 and C0017 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2384.

- FAC-FR-C0017: confirmed. - Existing corrected-French entries: FAC-FR-C0016 and C0017 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2384.

<!-- FAC-CONTINUATION-PAGE-222 END -->

### Printed page 223

- Scan: PDF page 28, scan idx 27; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1067-1104; `sources/french-corrected/fac_body.tex`, lines 1067-1104.
- English comparison: sources/english/components/028_II_1_30_spaces_condition_A.tex, lines 14-90, through the statement of Proposition 3.
- Visual reading: Full page and all bands read; enlarged muni crop confirms the masculine ending in print. Centered bold section heading, upright (A) in heading 30, all bars, subset signs, primes, Sup, and paragraph boundaries checked. The exact printed irreducibility convention is preserved.
- Existing corrected-French entries: FAC-FR-C0018 confirmed at high confidence: variété requires munie; diplomatic muni retained. No additional original emendation.
- New changes: {'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'English/translation': 1}
- Completed: 2026-11-18 13:14:30 UTC.

<!-- FAC-CONTINUATION-PAGE-223 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1067-1104: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1067-1104: current printed-page marker block.
- `sources/english/components/028_II_1_30_spaces_condition_A.tex`, lines 1-83: whole-component context; header locates printed pages 222-224.

Reader page accounts (wording retained):

- 2026-11-28 04:24:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 27.

Withdrawn the earlier erroneous removal of the A-prime proof reference; restored English target. Standard filtering update. French muni/munie agreement confirmed. The three condition/proposition proof paragraphs and irreducible-component proof read through Proposition3 statement.

Explicitly listed reviewed rows: 614, 615, 616, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2565, 2566, 2567, 2568, 2569, 2570, 2571, 2572, 2573, 2961, 2962.

Latest row-verdict counts: amended 1; confirmed 19; withdrawn 1.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 614, 615, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2565, 2566, 2567, 2569, 2570, 2571, 2572, 2573, 2961, 2962: **confirmed**. 2026-11-28 04:24:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three bands and the enlarged Proposition1(a) crop. Confirmed centered section heading, inline descending chains and closures, unindexed unions/intersection, empty-set glyph, roman Sup(n_i), degree qualifiers in prose, and Z_k named without an added union expression. The new filtering term retains the same inclusion diagram. The proof reference is visibly (A-prime), restored by row2962. The French munie agrees with variété; the diplomatic muni is printed. Uniqueness uses Y_i subset Z_k subset Y_i-prime as written; English follows it without a changed set or inclusion.

Exact event references: FAC-20261128-R614 at SECOND_READING.jsonl line 998; FAC-20261128-R615 at SECOND_READING.jsonl line 999; FAC-20261128-R1997 at SECOND_READING.jsonl line 1000; FAC-20261128-R1998 at SECOND_READING.jsonl line 1001; FAC-20261128-R1999 at SECOND_READING.jsonl line 1002; FAC-20261128-R2000 at SECOND_READING.jsonl line 1003; FAC-20261128-R2001 at SECOND_READING.jsonl line 1004; FAC-20261128-R2002 at SECOND_READING.jsonl line 1005; FAC-20261128-R2003 at SECOND_READING.jsonl line 1006; FAC-20261128-R2565 at SECOND_READING.jsonl line 1007; FAC-20261128-R2566 at SECOND_READING.jsonl line 1008; FAC-20261128-R2567 at SECOND_READING.jsonl line 1009; FAC-20261128-R2569 at SECOND_READING.jsonl line 1010; FAC-20261128-R2570 at SECOND_READING.jsonl line 1011; FAC-20261128-R2571 at SECOND_READING.jsonl line 1012; FAC-20261128-R2572 at SECOND_READING.jsonl line 1013; FAC-20261128-R2573 at SECOND_READING.jsonl line 1014; FAC-20261128-R2961 at SECOND_READING.jsonl line 1015; FAC-20261128-R2962 at SECOND_READING.jsonl line 1016.

Image locators supplied by the reader: `work/images_20261128/p223_band1.png`; `work/images_20261128/p223_band2.png`; `work/images_20261128/p223_band3.png`.

- Rows 616: **amended**. 2026-11-28 04:24:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: row2961 applies the new standard filtering to filtrant, preserving every object F_i and inclusion map.

Exact event references: FAC-20261128-R616 at SECOND_READING.jsonl line 1017.

Image locators supplied by the reader: `work/images_20261128/p223_band1.png`; `work/images_20261128/p223_band2.png`; `work/images_20261128/p223_band3.png`.

- Rows 2568: **withdrawn**. 2026-11-28 04:24:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: the 2x crop continuation_p223_Aprime.png clearly contains the prime in (A-prime). Row2962 reverses this mistaken removal and restores the matching existing hyperlink target.

Exact event references: FAC-20261128-R2568 at SECOND_READING.jsonl line 1018.

Image locators supplied by the reader: `work/images_20261128/p223_band1.png`; `work/images_20261128/p223_band2.png`; `work/images_20261128/p223_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-023: diplomatic lines 1082-1082; corrected lines 1082-1082; original C IDs: FAC-FR-C0018.
  Association: exact region bytes on the same printed page.

```json
[["", "e"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0018: confirmed. - Existing corrected-French entries: FAC-FR-C0018 confirmed at high confidence: variété requires munie; diplomatic muni retained. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2484.

<!-- FAC-CONTINUATION-PAGE-223 END -->

### Printed page 224

- Scan: PDF page 29, scan idx 28; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1105-1124; `sources/french-corrected/fac_body.tex`, lines 1105-1124.
- English comparison: sources/english/components/028_II_1_30_spaces_condition_A.tex, lines 92-104, and sources/english/components/029_II_1_31_locally_closed_affine_subsets.tex, lines 8-29.
- Visual reading: Full page, three bands, and enlarged local-ring O and apostrophe crops inspected. The round calligraphic O glyph, Gothic F, epsilon restriction map, membership signs, heading 31, slash fraction and paragraph boundaries checked; O retained. English paragraphs aligned through the invertibility observation.
- Existing corrected-French entries: FAC-FR-C0019 confirmed at high confidence: the extraneous apostrophe after un is printed. FAC-FR-T0020 membership readings confirmed. No further original slip found.
- New changes: {'English/reading': 4}
- Completed: 2026-11-18 13:15:12 UTC.

<!-- FAC-CONTINUATION-PAGE-224 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1105-1124: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1105-1124: current printed-page marker block.
- `sources/english/components/028_II_1_30_spaces_condition_A.tex`, lines 1-83: whole-component context; header locates printed pages 222-224.
- `sources/english/components/029_II_1_31_locally_closed_affine_subsets.tex`, lines 1-42: whole-component context; header locates printed pages 224-225.

Reader page accounts (wording retained):

- 2026-11-28 04:24:54 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 28.

Confirmed original stray apostrophe in un anneau using continuation_p224_article.png. Updated noetherian casing and removed one English paragraph break absent in print. Read no30 proof conclusion and no31 through the regular-section reciprocal sentence.

Explicitly listed reviewed rows: 617, 618, 619, 620, 2004, 2005, 2006, 2007, 2008, 2009, 2574, 2575, 2576, 2577, 2578, 2579, 2580, 2581, 2963, 2964.

Latest row-verdict counts: confirmed 20.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 617, 618, 619, 620, 2004, 2005, 2006, 2007, 2008, 2009, 2574, 2575, 2576, 2577, 2578, 2579, 2580, 2581, 2963, 2964: **confirmed**. 2026-11-28 04:24:54 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The complete 400-dpi bands confirm the inline set decompositions and rational expression, short assignment/restriction arrows, Gothic F with calligraphic O, centered variable-list ellipses, and empty-set shape. The 3x article crop confirms un-prime anneau in the print; corrected un anneau removes the stray apostrophe, with the same ring of regular sections. Lowercase noetherian follows the new standard. The last English paragraph now follows the uninterrupted printed paragraph; all local-ring and regular-function sentences compared.

Exact event references: FAC-20261128-R617 at SECOND_READING.jsonl line 1019; FAC-20261128-R618 at SECOND_READING.jsonl line 1020; FAC-20261128-R619 at SECOND_READING.jsonl line 1021; FAC-20261128-R620 at SECOND_READING.jsonl line 1022; FAC-20261128-R2004 at SECOND_READING.jsonl line 1023; FAC-20261128-R2005 at SECOND_READING.jsonl line 1024; FAC-20261128-R2006 at SECOND_READING.jsonl line 1025; FAC-20261128-R2007 at SECOND_READING.jsonl line 1026; FAC-20261128-R2008 at SECOND_READING.jsonl line 1027; FAC-20261128-R2009 at SECOND_READING.jsonl line 1028; FAC-20261128-R2574 at SECOND_READING.jsonl line 1029; FAC-20261128-R2575 at SECOND_READING.jsonl line 1030; FAC-20261128-R2576 at SECOND_READING.jsonl line 1031; FAC-20261128-R2577 at SECOND_READING.jsonl line 1032; FAC-20261128-R2578 at SECOND_READING.jsonl line 1033; FAC-20261128-R2579 at SECOND_READING.jsonl line 1034; FAC-20261128-R2580 at SECOND_READING.jsonl line 1035; FAC-20261128-R2581 at SECOND_READING.jsonl line 1036; FAC-20261128-R2963 at SECOND_READING.jsonl line 1037; FAC-20261128-R2964 at SECOND_READING.jsonl line 1038.

Image locators supplied by the reader: `work/images_20261128/p224_band1.png`; `work/images_20261128/p224_band2.png`; `work/images_20261128/p224_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-024: diplomatic lines 1122-1122; corrected lines 1122-1122; original C IDs: FAC-FR-C0019.
  Association: exact region bytes on the same printed page.

```json
[["'", ""]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0019: confirmed. - Existing corrected-French entries: FAC-FR-C0019 confirmed at high confidence: the extraneous apostrophe after un is printed. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2559.

<!-- FAC-CONTINUATION-PAGE-224 END -->

### Printed page 225

- Scan: PDF page 30, scan idx 29; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1125-1151; `sources/french-corrected/fac_body.tex`, lines 1125-1151.
- English comparison: components/029_II_1_31_locally_closed_affine_subsets.tex, lines 31-49; components/030_II_1_32_regular_maps.tex in full; components/031_II_1_33_products.tex, heading and opening through product topologies.
- Visual reading: Full page and all bands; enlarged epsilon, polynomes, slash fraction, and pous touti crops inspected. The enlarged epsilon crop confirms the original epsilon_x transcription; an intermediate band-based omission reading was reversed in all three layers with a full ledger trail. Headings, phi/epsilon, ideals, index bounds, literal spelling errors, and product-space opening checked.
- Existing corrected-French entries: FAC-FR-C0021 and C0022 confirmed at high confidence. FAC-FR-C0020 withdrawn as an unproved misprint classification and corrected-French parentheses reverted. The exact localization identity and retained English fraction are documented in CHECK_EVENTS.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'corrected/typesetting': 1, 'English/reading': 1, 'English/translation': 1, 'English/structure': 1}
- Completed: 2026-11-18 13:16:43 UTC.


Page 225 process correction (2026-11-18 13:17:16 UTC): the crop was produced before completion but its returned image was inspected immediately after the completion log. It resolved x beneath epsilon. The intermediate reading was reversed before any page 226 image was opened; those three rows are withdrawn, and three reversal rows preserve exact replay.
<!-- FAC-CONTINUATION-PAGE-225 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1125-1151: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1125-1151: current printed-page marker block.
- `sources/english/components/029_II_1_31_locally_closed_affine_subsets.tex`, lines 1-42: whole-component context; header locates printed pages 224-225.
- `sources/english/components/030_II_1_32_regular_maps.tex`, lines 1-28: whole-component context; header locates printed pages 225-225.
- `sources/english/components/031_II_1_33_products.tex`, lines 1-25: whole-component context; header locates printed pages 225-226.

Reader page accounts (wording retained):

- 2026-11-28 04:25:42 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 29.

Confirmed withdrawal of FAC-FR-C0020 and of three erroneous epsilon-x removals; the restoring rows are confirmed. Verified original accent and pous touti misprints. Added four resp. substitutions, one English paragraph repair, and exact printed denominator-expression parentheses. Evidence continuation_p225_epsilon.png and continuation_p225_word.png.

Explicitly listed reviewed rows: 621, 622, 623, 624, 625, 626, 627, 628, 629, 2010, 2011, 2012, 2013, 2582, 2583, 2584, 2585, 2586, 2587, 2588, 2589, 2590, 2591, 2592, 2965, 2966, 2967, 2968.

Latest row-verdict counts: confirmed 25; withdrawn 3.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 621, 622, 624: **withdrawn**. 2026-11-28 04:25:42 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

corrects the earlier run: the enlarged continuation_p225_epsilon.png shows the x subscript on epsilon in the first proof sentence. These historical removals are fully reversed by rows627-629, which are confirmed.

Exact event references: FAC-20261128-R621 at SECOND_READING.jsonl line 1064; FAC-20261128-R622 at SECOND_READING.jsonl line 1065; FAC-20261128-R624 at SECOND_READING.jsonl line 1066.

Image locators supplied by the reader: `work/images_20261128/p225_band1.png`; `work/images_20261128/p225_band2.png`; `work/images_20261128/p225_band3.png`.

- Rows 623, 625, 626, 627, 628, 629, 2010, 2011, 2012, 2013, 2582, 2583, 2584, 2585, 2586, 2587, 2588, 2589, 2590, 2591, 2592, 2965, 2966, 2967, 2968: **confirmed**. 2026-11-28 04:25:42 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three 400-dpi bands and enlarged epsilon/word crops checked. The x subscript on epsilon is visible, and rows627-629 restore it. C0020 remains withdrawn: the printed slash/product expression is retained; its value is obtained by multiplying numerator and denominator of P/Q by P_1, a unit at x, so (P P_1)/(Q P_1)=P/Q in the local ring. The original polynomes accent omission and pous touti error are visible and justify corrected polynômes and pour tout i. Low dots in the first two I(F) products and centered dots in the final membership/fraction are distinct in the scan. Four resp. abbreviations restored by new standard; proof paragraph and denominator-expression parentheses aligned with the print. The Proposition4 localization and no32 regular-map paragraphs are checked through the no33 opening.

Exact event references: FAC-20261128-R623 at SECOND_READING.jsonl line 1039; FAC-20261128-R625 at SECOND_READING.jsonl line 1040; FAC-20261128-R626 at SECOND_READING.jsonl line 1041; FAC-20261128-R627 at SECOND_READING.jsonl line 1042; FAC-20261128-R628 at SECOND_READING.jsonl line 1043; FAC-20261128-R629 at SECOND_READING.jsonl line 1044; FAC-20261128-R2010 at SECOND_READING.jsonl line 1045; FAC-20261128-R2011 at SECOND_READING.jsonl line 1046; FAC-20261128-R2012 at SECOND_READING.jsonl line 1047; FAC-20261128-R2013 at SECOND_READING.jsonl line 1048; FAC-20261128-R2582 at SECOND_READING.jsonl line 1049; FAC-20261128-R2583 at SECOND_READING.jsonl line 1050; FAC-20261128-R2584 at SECOND_READING.jsonl line 1051; FAC-20261128-R2585 at SECOND_READING.jsonl line 1052; FAC-20261128-R2586 at SECOND_READING.jsonl line 1053; FAC-20261128-R2587 at SECOND_READING.jsonl line 1054; FAC-20261128-R2588 at SECOND_READING.jsonl line 1055; FAC-20261128-R2589 at SECOND_READING.jsonl line 1056; FAC-20261128-R2590 at SECOND_READING.jsonl line 1057; FAC-20261128-R2591 at SECOND_READING.jsonl line 1058; FAC-20261128-R2592 at SECOND_READING.jsonl line 1059; FAC-20261128-R2965 at SECOND_READING.jsonl line 1060; FAC-20261128-R2966 at SECOND_READING.jsonl line 1061; FAC-20261128-R2967 at SECOND_READING.jsonl line 1062; FAC-20261128-R2968 at SECOND_READING.jsonl line 1063.

Image locators supplied by the reader: `work/images_20261128/p225_band1.png`; `work/images_20261128/p225_band2.png`; `work/images_20261128/p225_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-025: diplomatic lines 1129-1129; corrected lines 1129-1129; original C IDs: FAC-FR-C0021.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["o", "ô"]]
```

- FR-DIFF-026: diplomatic lines 1147-1147; corrected lines 1147-1147; original C IDs: FAC-FR-C0022.
  Association: exact region bytes on the same printed page.

```json
[["s", "r"], ["", " $"], ["", "$"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0020: withdrawn. FAC-FR-C0020 withdrawn as an unproved misprint classification and corrected-French parentheses reverted. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2633.

- FAC-FR-C0021: confirmed. - Existing corrected-French entries: FAC-FR-C0021 and C0022 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2633.

- FAC-FR-C0022: confirmed. - Existing corrected-French entries: FAC-FR-C0021 and C0022 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2633.

<!-- FAC-CONTINUATION-PAGE-225 END -->

### Printed page 226

- Scan: PDF page 31, scan idx 30; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1152-1186; `sources/french-corrected/fac_body.tex`, lines 1152-1186.
- English comparison: components/031_II_1_33_products.tex, continuation of line 8 and lines 10-25; components/032_II_1_34_algebraic_variety_structure.tex, lines 8-26.
- Visual reading: Full page, all three bands, and enlarged plain-F and covering-letter crops inspected. The covering letter is Gothic B, confirmed against a B/V font specimen; it remains unchanged. Item 2 prints plain F(X), restored in English. Product statements, indices, VA-I, paragraph structure, and all author wording checked. The empty-factor exception to Proposition 7 and its corollary is recorded with an explicit map for separate notes; no theorem hypothesis has been inserted.
- Existing corrected-French entries: None on this page.
- New changes: {'English/reading': 1}
- Completed: 2026-11-18 13:21:59 UTC.

<!-- FAC-CONTINUATION-PAGE-226 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1152-1186: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1152-1186: current printed-page marker block.
- `sources/english/components/031_II_1_33_products.tex`, lines 1-25: whole-component context; header locates printed pages 225-226.
- `sources/english/components/032_II_1_34_algebraic_variety_structure.tex`, lines 1-69: whole-component context; header locates printed pages 226-228.

Reader page accounts (wording retained):

- 2026-11-28 04:26:52 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 30.

New three-layer Gothic covering-letter repair B to V confirmed by direct enlarged glyph comparison with p220. Retained ordinary F(X) in the definition. Further notes check required for Proposition7 and its corollary on empty factors: U=V=empty makes the product map empty while a nonregular map on the other factor survives; explicit examples and scope to be documented separately.

Explicitly listed reviewed rows: 630, 2593, 2594, 2969, 2970, 2971.

Latest row-verdict counts: confirmed 6.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 630, 2593, 2594, 2969, 2970, 2971: **confirmed**. 2026-11-28 04:26:52 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three 400-dpi bands and 3x/4x crops confirm ordinary italic F(X) in definition item2, short arrows in the element maps, and Gothic V (not the transcribed B) for the finite covering in axiom VA_I. The comparison with the same glyph on p220 gives the letter reading, while the chart family and maps are unchanged. French layers coincide on this page. English products, definition, induced structures and prealgebraic-variety paragraph compared through the final quasi-compactness sentence.

Exact event references: FAC-20261128-R630 at SECOND_READING.jsonl line 1067; FAC-20261128-R2593 at SECOND_READING.jsonl line 1068; FAC-20261128-R2594 at SECOND_READING.jsonl line 1069; FAC-20261128-R2969 at SECOND_READING.jsonl line 1070; FAC-20261128-R2970 at SECOND_READING.jsonl line 1071; FAC-20261128-R2971 at SECOND_READING.jsonl line 1072.

Image locators supplied by the reader: `work/images_20261128/p226_band1.png`; `work/images_20261128/p226_band2.png`; `work/images_20261128/p226_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-226 END -->

### Printed page 227

- Scan: PDF page 32, scan idx 31; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1187-1217; `sources/french-corrected/fac_body.tex`, lines 1187-1217.
- English comparison: components/032_II_1_34_algebraic_variety_structure.tex, lines 28-68, paragraph by paragraph.
- Visual reading: Full page and all three enlarged bands inspected, then separate coincident and reconnait crops. Proposition 8, conditions (a)/(b), product charts and inverse maps, diagonal/VA-II and VA-II-prime, all indices, author examples and punctuation agree. No new source or translation change required.
- Existing corrected-French entries: FAC-FR-C0023 and C0024 confirmed at high confidence: single dots and no circumflex are visible in the printed words; diplomatic preserves those spellings and corrected French restores coïncident and reconnaît.
- New changes: as-printed 0; corrected 0; English 0.
- Completed: 2026-11-18 13:22:45 UTC.

<!-- FAC-CONTINUATION-PAGE-227 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1187-1217: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1187-1217: current printed-page marker block.
- `sources/english/components/032_II_1_34_algebraic_variety_structure.tex`, lines 1-69: whole-component context; header locates printed pages 226-228.

Reader page accounts (wording retained):

- 2026-11-28 04:27:17 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 31.

Confirmed two original accent corrections using continuation_p227_coincident.png and continuation_p227_reconnait.png. Confirmed inline diagonal/chart-image expressions and bundle terminology with identity on local-trivialization data. Entire page of no34 read through examples.

Explicitly listed reviewed rows: 1894, 2014, 2015.

Latest row-verdict counts: confirmed 3.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1894, 2014, 2015: **confirmed**. 2026-11-28 04:27:17 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three bands read; enlarged accents confirm the printed coincident and reconnait, retained diplomatically and corrected to coïncident/reconnaît. X_ij and T_ij are inline, and the printed expressions have no extra parentheses around the intersection or product map. English no34 paragraphs and products/gluing data agree with corrected French. Espace fibré here is an algebraic bundle: row1894 retains the identical total space E, base B, projection p, fiber T and local maps p^{-1}(U)->U times T; the identity on these data and transition maps gives the exact comparison. The new standard has no contrary bundle entry; fiber here is the fiber of p and remains fiber.

Exact event references: FAC-20261128-R1894 at SECOND_READING.jsonl line 1073; FAC-20261128-R2014 at SECOND_READING.jsonl line 1074; FAC-20261128-R2015 at SECOND_READING.jsonl line 1075.

Image locators supplied by the reader: `work/images_20261128/p227_band1.png`; `work/images_20261128/p227_band2.png`; `work/images_20261128/p227_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-027: diplomatic lines 1195-1195; corrected lines 1195-1195; original C IDs: FAC-FR-C0023.
  Association: exact region bytes on the same printed page.

```json
[["i", "ï"]]
```

- FR-DIFF-028: diplomatic lines 1213-1213; corrected lines 1213-1213; original C IDs: FAC-FR-C0024.
  Association: exact region bytes on the same printed page.

```json
[["i", "î"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0023: confirmed. - Existing corrected-French entries: FAC-FR-C0023 and C0024 confirmed at high confidence: single dots and no circumflex are visible in the printed words; diplomatic preserves those spellings and corrected French restores coïncident and reconnaît. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2778.

- FAC-FR-C0024: confirmed. - Existing corrected-French entries: FAC-FR-C0023 and C0024 confirmed at high confidence: single dots and no circumflex are visible in the printed words; diplomatic preserves those spellings and corrected French restores coïncident and reconnaît. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2778.

<!-- FAC-CONTINUATION-PAGE-227 END -->

### Printed page 228

- Scan: PDF page 33, scan idx 32; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1218-1244; `sources/french-corrected/fac_body.tex`, lines 1218-1244.
- English comparison: components/032_II_1_34_algebraic_variety_structure.tex, lines 70-73; components/033_II_1_35_regular_maps_induced_structures_products.tex in full; components/034_II_1_36_rational_function_field.tex, heading and opening sentence.
- Visual reading: Full image, three bands, and enlarged separate O_X/O_x,X crops read. Two primes are absent; Gothic F restored, bold headings 35 and 36 joined to their opening paragraphs. All induced-structure and product maps, chart primes, graph inverse, and author remarks checked. English manifolds follows the supplied glossary.
- Existing corrected-French entries: FAC-FR-T0021 reclassified from scan-visible transcription repair to two original-misprint corrections AUD-M228-OX and AUD-M228-OxX. Diplomatic primes withdrawn; corrected French and English retain them with explicit restriction-map justification.
- New changes: {'as-printed/reading': 3, 'corrected/reading': 1, 'English/reading': 1, 'as-printed/structure': 2, 'corrected/structure': 2, 'English/structure': 1, 'English/translation': 1}
- Completed: 2026-11-18 13:23:52 UTC.

<!-- FAC-CONTINUATION-PAGE-228 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1218-1244: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1218-1244: current printed-page marker block.
- `sources/english/components/032_II_1_34_algebraic_variety_structure.tex`, lines 1-69: whole-component context; header locates printed pages 226-228.
- `sources/english/components/033_II_1_35_regular_maps_induced_structures_products.tex`, lines 1-34: whole-component context; header locates printed pages 228-228.
- `sources/english/components/034_II_1_36_rational_function_field.tex`, lines 1-55: whole-component context; header locates printed pages 228-230.

Reader page accounts (wording retained):

- 2026-11-28 04:27:45 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 32.

Confirmed reclassification of two source-missing primes as original misprints, with explicit germ restriction. Compared no34 remarks and entire no35 plus no36 opening. Empty-factor observation from no33 also bears on the sentence extending Proposition7 here; retain for notes proof check.

Explicitly listed reviewed rows: 631, 632, 633, 634, 635, 636, 637, 638, 639, 640, 641, 2016, 2017, 2018, 2019, 2595, 2596.

Latest row-verdict counts: confirmed 17.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 631, 632, 633, 634, 635, 636, 637, 638, 639, 640, 641, 2016, 2017, 2018, 2019, 2595, 2596: **confirmed**. 2026-11-28 04:27:44 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The three bands and enlarged continuation_p228_primes.png show both missing primes in the induced-sheaf paragraph: printed O_X and O_{x,X}. The corrected O_{X-prime} and O_{x,X-prime} are justified by the explicit restriction map [f]_x to [f restricted to X-prime]_x, whose image is a sheaf on X-prime and a subring of F(X-prime)_x. The diplomatic layer preserves the missing primes; T0021 is therefore reclassified correctly. Gothic F, short arrows, inline induced charts, product graph terms, headings35/36, and all primes on charts checked. Manifolds follows the glossary for the same topological/differentiable/analytic charted spaces and identity maps. The full word respectively translates the printed respectivement here.

Exact event references: FAC-20261128-R631 at SECOND_READING.jsonl line 1076; FAC-20261128-R632 at SECOND_READING.jsonl line 1077; FAC-20261128-R633 at SECOND_READING.jsonl line 1078; FAC-20261128-R634 at SECOND_READING.jsonl line 1079; FAC-20261128-R635 at SECOND_READING.jsonl line 1080; FAC-20261128-R636 at SECOND_READING.jsonl line 1081; FAC-20261128-R637 at SECOND_READING.jsonl line 1082; FAC-20261128-R638 at SECOND_READING.jsonl line 1083; FAC-20261128-R639 at SECOND_READING.jsonl line 1084; FAC-20261128-R640 at SECOND_READING.jsonl line 1085; FAC-20261128-R641 at SECOND_READING.jsonl line 1086; FAC-20261128-R2016 at SECOND_READING.jsonl line 1087; FAC-20261128-R2017 at SECOND_READING.jsonl line 1088; FAC-20261128-R2018 at SECOND_READING.jsonl line 1089; FAC-20261128-R2019 at SECOND_READING.jsonl line 1090; FAC-20261128-R2595 at SECOND_READING.jsonl line 1091; FAC-20261128-R2596 at SECOND_READING.jsonl line 1092.

Image locators supplied by the reader: `work/images_20261128/p228_band1.png`; `work/images_20261128/p228_band2.png`; `work/images_20261128/p228_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-029: diplomatic lines 1233-1233; corrected lines 1233-1233; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", "{"], ["", "'}"], ["", "'"]]
```

<!-- FAC-CONTINUATION-PAGE-228 END -->

### Printed page 229

- Scan: PDF page 34, scan idx 33; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1245-1265; `sources/french-corrected/fac_body.tex`, lines 1245-1265.
- English comparison: components/034_II_1_36_rational_function_field.tex, lines 12-63 through the identification of O_x,X at the page boundary.
- Visual reading: Full page and all three bands read; five enlarged crops confirm point de x and each of the four coincident spellings. Gothic A/K restored in both French layers and F/G/A/K in English. All stalks, restriction maps, intersections, indices, local-constancy arguments and start of Proposition 9 checked. Fraction-field terminology aligned with the glossary via the identical fractions.
- Existing corrected-French entries: FAC-FR-C0025 and C0026 confirmed at high confidence. The printed point de x is malformed, and all four coincident occurrences lack diaereses. Lemma 1 empty-space boundary is separately documented.
- New changes: {'as-printed/reading': 2, 'corrected/reading': 2, 'English/reading': 18, 'English/translation': 3}
- Completed: 2026-11-18 13:24:58 UTC.

<!-- FAC-CONTINUATION-PAGE-229 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1245-1265: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1245-1265: current printed-page marker block.
- `sources/english/components/034_II_1_36_rational_function_field.tex`, lines 1-55: whole-component context; header locates printed pages 228-230.

Reader page accounts (wording retained):

- 2026-11-28 04:30:28 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 33.

All three layers read. Retained original point de x and four coincident spellings diplomatically; corrected grammatical variable reference and coïncident are justified. Confirmed Gothic alphabets, inline formulas, map prose and centered dots. New English changes restore two explicit restriction formulas, évidemment, one paragraph boundary and two resp. abbreviations. Lemma 1 empty-space convention is reserved for a separately typed mathematical note, not a visual verdict.

Explicitly listed reviewed rows: 642, 643, 644, 645, 646, 647, 648, 649, 650, 651, 652, 653, 654, 655, 656, 657, 658, 659, 660, 661, 662, 664, 665, 666, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2597, 2598, 2599, 2600, 2601, 2602, 2603, 2604, 2972, 2973, 2974, 2975, 2976.

Latest row-verdict counts: amended 1; confirmed 43.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 642, 643, 644, 645, 646, 647, 648, 649, 650, 651, 652, 653, 654, 655, 656, 657, 658, 659, 660, 661, 662, 664, 665, 666, 2020, 2021, 2022, 2023, 2024, 2026, 2597, 2598, 2599, 2600, 2601, 2602, 2603, 2604, 2972, 2973, 2974, 2975, 2976: **confirmed**. 2026-11-28 04:30:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Rechecked every listed operation against the three new 400-dpi bands and enlarged details. Gothic F,G,A,K and calligraphic O are distinguished by their printed glyphs; arrows, multiplication dot, centered ellipses and nonempty-intersection formula match. Fraction field is the revised glossary rendering, via the identity a/b -> a/b. Printed point de x is a grammatical misprint: the quantified variable is x in X, so corrected point x is retained. All four printed coincident occurrences have a single dot on the first i; corrected coïncident restores the French spelling. Newly restored restriction formulas, adverb, paragraph and resp. pairs were reread.

Exact event references: FAC-20261128-R642 at SECOND_READING.jsonl line 1093; FAC-20261128-R643 at SECOND_READING.jsonl line 1094; FAC-20261128-R644 at SECOND_READING.jsonl line 1095; FAC-20261128-R645 at SECOND_READING.jsonl line 1096; FAC-20261128-R646 at SECOND_READING.jsonl line 1097; FAC-20261128-R647 at SECOND_READING.jsonl line 1098; FAC-20261128-R648 at SECOND_READING.jsonl line 1099; FAC-20261128-R649 at SECOND_READING.jsonl line 1100; FAC-20261128-R650 at SECOND_READING.jsonl line 1101; FAC-20261128-R651 at SECOND_READING.jsonl line 1102; FAC-20261128-R652 at SECOND_READING.jsonl line 1103; FAC-20261128-R653 at SECOND_READING.jsonl line 1104; FAC-20261128-R654 at SECOND_READING.jsonl line 1105; FAC-20261128-R655 at SECOND_READING.jsonl line 1106; FAC-20261128-R656 at SECOND_READING.jsonl line 1107; FAC-20261128-R657 at SECOND_READING.jsonl line 1108; FAC-20261128-R658 at SECOND_READING.jsonl line 1109; FAC-20261128-R659 at SECOND_READING.jsonl line 1110; FAC-20261128-R660 at SECOND_READING.jsonl line 1111; FAC-20261128-R661 at SECOND_READING.jsonl line 1112; FAC-20261128-R662 at SECOND_READING.jsonl line 1113; FAC-20261128-R664 at SECOND_READING.jsonl line 1114; FAC-20261128-R665 at SECOND_READING.jsonl line 1115; FAC-20261128-R666 at SECOND_READING.jsonl line 1116; FAC-20261128-R2020 at SECOND_READING.jsonl line 1117; FAC-20261128-R2021 at SECOND_READING.jsonl line 1118; FAC-20261128-R2022 at SECOND_READING.jsonl line 1119; FAC-20261128-R2023 at SECOND_READING.jsonl line 1120; FAC-20261128-R2024 at SECOND_READING.jsonl line 1121; FAC-20261128-R2026 at SECOND_READING.jsonl line 1122; FAC-20261128-R2597 at SECOND_READING.jsonl line 1123; FAC-20261128-R2598 at SECOND_READING.jsonl line 1124; FAC-20261128-R2599 at SECOND_READING.jsonl line 1125; FAC-20261128-R2600 at SECOND_READING.jsonl line 1126; FAC-20261128-R2601 at SECOND_READING.jsonl line 1127; FAC-20261128-R2602 at SECOND_READING.jsonl line 1128; FAC-20261128-R2603 at SECOND_READING.jsonl line 1129; FAC-20261128-R2604 at SECOND_READING.jsonl line 1130; FAC-20261128-R2972 at SECOND_READING.jsonl line 1131; FAC-20261128-R2973 at SECOND_READING.jsonl line 1132; FAC-20261128-R2974 at SECOND_READING.jsonl line 1133; FAC-20261128-R2975 at SECOND_READING.jsonl line 1134; FAC-20261128-R2976 at SECOND_READING.jsonl line 1135.

Image locators supplied by the reader: `work/images_20261128/p229_band1.png`; `work/images_20261128/p229_band2.png`; `work/images_20261128/p229_band3.png`.

- Rows 2025: **amended**. 2026-11-28 04:30:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The inline placement was correct but the intermediate arrow expression did not match the printed prose description of phi_U^V from K_V into K_U. Later row 2603 restores that printed form; checked on enlarged indices crop.

Exact event references: FAC-20261128-R2025 at SECOND_READING.jsonl line 1136.

Image locators supplied by the reader: `work/images_20261128/p229_band1.png`; `work/images_20261128/p229_band2.png`; `work/images_20261128/p229_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-030: diplomatic lines 1251-1251; corrected lines 1251-1251; original C IDs: FAC-FR-C0025.
  Association: exact region bytes on the same printed page.

```json
[["de ", ""]]
```

- FR-DIFF-031: diplomatic lines 1259-1259; corrected lines 1259-1259; original C IDs: FAC-FR-C0026.
  Association: exact region bytes on the same printed page.

```json
[["i", "ï"], ["i", "ï"], ["i", "ï"], ["i", "ï"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0025: confirmed. - Existing corrected-French entries: FAC-FR-C0025 and C0026 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2905.

- FAC-FR-C0026: confirmed. - Existing corrected-French entries: FAC-FR-C0025 and C0026 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 2905.

<!-- FAC-CONTINUATION-PAGE-229 END -->

### Printed page 230

- Scan: PDF page 35, scan idx 34; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1266-1286; `sources/french-corrected/fac_body.tex`, lines 1266-1286.
- English comparison: components/034_II_1_36_rational_function_field.tex, line 63 continuation and lines 65-73; components/035_II_2_37_sheaf_of_local_rings.tex, lines 6-40 and opening of line 41 through x in V.
- Visual reading: Full page, three bands, and enlarged period/comma comparison plus unpaired-quote crop inspected. Gothic J/K, centered section heading, sum bounds, upper/lower indices, vanishing relations and original quote omission checked. English missing On a introduction restored; fraction-field terminology corrected.
- Existing corrected-French entries: FAC-FR-C0027 confirmed at high confidence. FAC-FR-T0022 reclassified as original punctuation slip AUD-M230-STALK: diplomatic period restored; corrected comma retained. FAC-FR-T0023 italic V confirmed.
- New changes: {'as-printed/reading': 6, 'corrected/reading': 5, 'English/reading': 5, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'English/structure': 1, 'English/translation': 2}
- Completed: 2026-11-18 13:26:18 UTC.


Process note (2026-11-18 13:27:04 UTC): the Gothic-K edit to English component 034 line 63 was recorded on p.229 for a paragraph continuing onto p.230; its final K occurrence lies on p.230. That occurrence was verified during the p.230 reading. The original ledger entry is retained rather than backdating the scope.

<!-- FAC-CONTINUATION-PAGE-230 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1266-1286: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1266-1286: current printed-page marker block.
- `sources/english/components/034_II_1_36_rational_function_field.tex`, lines 1-55: whole-component context; header locates printed pages 228-230.
- `sources/english/components/035_II_2_37_sheaf_of_local_rings.tex`, lines 1-42: whole-component context; header locates printed pages 230-231.

Reader page accounts (wording retained):

- 2026-11-28 04:31:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 34.

Three layers checked. The two corrected-French departures are the original stalk punctuation x.X -> x,X and missing opening quotation before the first relation; both retained. Confirmed exact alphabets, inline summation bounds and low dot. English gains revised lower-case noetherian and restores two printed paragraph continuations.

Explicitly listed reviewed rows: 663, 667, 668, 669, 670, 671, 672, 673, 674, 675, 676, 677, 678, 679, 680, 681, 682, 683, 684, 685, 686, 687, 1895, 2027, 2028, 2029, 2030, 2031, 2605, 2606, 2607, 2608, 2609, 2610, 2611, 2612, 2613, 2614, 2615, 2977, 2978, 2979.

Latest row-verdict counts: amended 2; confirmed 40.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 663, 667, 668, 669, 670, 671, 672, 673, 674, 675, 676, 677, 678, 679, 680, 681, 682, 683, 684, 685, 686, 687, 1895, 2027, 2028, 2030, 2605, 2606, 2607, 2608, 2609, 2610, 2611, 2612, 2613, 2614, 2615, 2977, 2978, 2979: **confirmed**. 2026-11-28 04:31:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All operations compared with new bands. The period between x and X is visibly printed; the corrected comma restores the already defined stalk O_{x,X}. The quotation before the first summation is absent but the closing quotation is present; the corrected paired quotation is justified. Gothic K,J and calligraphic O, centered heading, four full-size inline sums with side bounds, low I(V).O_x dot, unindexed Sup and the dimension inequalities match. Fraction-field maps a/b -> (a/1)/(b/1) and inverse (a/s)/(b/t) -> at/(bs) verify the naming identification; finite-type extension keeps the identical finite field generators. New English paragraph and noetherian edits were reread.

Exact event references: FAC-20261128-R663 at SECOND_READING.jsonl line 1137; FAC-20261128-R667 at SECOND_READING.jsonl line 1138; FAC-20261128-R668 at SECOND_READING.jsonl line 1139; FAC-20261128-R669 at SECOND_READING.jsonl line 1140; FAC-20261128-R670 at SECOND_READING.jsonl line 1141; FAC-20261128-R671 at SECOND_READING.jsonl line 1142; FAC-20261128-R672 at SECOND_READING.jsonl line 1143; FAC-20261128-R673 at SECOND_READING.jsonl line 1144; FAC-20261128-R674 at SECOND_READING.jsonl line 1145; FAC-20261128-R675 at SECOND_READING.jsonl line 1146; FAC-20261128-R676 at SECOND_READING.jsonl line 1147; FAC-20261128-R677 at SECOND_READING.jsonl line 1148; FAC-20261128-R678 at SECOND_READING.jsonl line 1149; FAC-20261128-R679 at SECOND_READING.jsonl line 1150; FAC-20261128-R680 at SECOND_READING.jsonl line 1151; FAC-20261128-R681 at SECOND_READING.jsonl line 1152; FAC-20261128-R682 at SECOND_READING.jsonl line 1153; FAC-20261128-R683 at SECOND_READING.jsonl line 1154; FAC-20261128-R684 at SECOND_READING.jsonl line 1155; FAC-20261128-R685 at SECOND_READING.jsonl line 1156; FAC-20261128-R686 at SECOND_READING.jsonl line 1157; FAC-20261128-R687 at SECOND_READING.jsonl line 1158; FAC-20261128-R1895 at SECOND_READING.jsonl line 1159; FAC-20261128-R2027 at SECOND_READING.jsonl line 1160; FAC-20261128-R2028 at SECOND_READING.jsonl line 1161; FAC-20261128-R2030 at SECOND_READING.jsonl line 1162; FAC-20261128-R2605 at SECOND_READING.jsonl line 1163; FAC-20261128-R2606 at SECOND_READING.jsonl line 1164; FAC-20261128-R2607 at SECOND_READING.jsonl line 1165; FAC-20261128-R2608 at SECOND_READING.jsonl line 1166; FAC-20261128-R2609 at SECOND_READING.jsonl line 1167; FAC-20261128-R2610 at SECOND_READING.jsonl line 1168; FAC-20261128-R2611 at SECOND_READING.jsonl line 1169; FAC-20261128-R2612 at SECOND_READING.jsonl line 1170; FAC-20261128-R2613 at SECOND_READING.jsonl line 1171; FAC-20261128-R2614 at SECOND_READING.jsonl line 1172; FAC-20261128-R2615 at SECOND_READING.jsonl line 1173; FAC-20261128-R2977 at SECOND_READING.jsonl line 1174; FAC-20261128-R2978 at SECOND_READING.jsonl line 1175; FAC-20261128-R2979 at SECOND_READING.jsonl line 1176.

Image locators supplied by the reader: `work/images_20261128/p230_band1.png`; `work/images_20261128/p230_band2.png`; `work/images_20261128/p230_band3.png`.

- Rows 2029: **amended**. 2026-11-28 04:31:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The intermediate inline formula included an unprinted =0; row 2608 correctly replaces it by the printed sum followed by prose stating vanishing. Confirmed on enlarged summation crop.

Exact event references: FAC-20261128-R2029 at SECOND_READING.jsonl line 1177.

Image locators supplied by the reader: `work/images_20261128/p230_band1.png`; `work/images_20261128/p230_band2.png`; `work/images_20261128/p230_band3.png`.

- Rows 2031: **amended**. 2026-11-28 04:31:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The intermediate equality expression was replaced by row 2615 to retain the printed prose is equal to and low multiplication dot I(V).O_x. Final form confirmed.

Exact event references: FAC-20261128-R2031 at SECOND_READING.jsonl line 1178.

Image locators supplied by the reader: `work/images_20261128/p230_band1.png`; `work/images_20261128/p230_band2.png`; `work/images_20261128/p230_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-032: diplomatic lines 1269-1269; corrected lines 1269-1269; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[[".", ","]]
```

- FR-DIFF-033: diplomatic lines 1280-1280; corrected lines 1280-1280; original C IDs: FAC-FR-C0027.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "``"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0027: confirmed. - Existing corrected-French entries: FAC-FR-C0027 confirmed at high confidence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 3003.

<!-- FAC-CONTINUATION-PAGE-230 END -->

### Printed page 231

- Scan: PDF page 36, scan idx 35; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1287-1312; `sources/french-corrected/fac_body.tex`, lines 1287-1312.
- English comparison: components/035_II_2_37_sheaf_of_local_rings.tex, continuation of line 41 and lines 43-51; components/036_II_2_38_coherent_algebraic_sheaves.tex in full; components/037_II_2_39_ideal_sheaf_closed_subvariety.tex, lines 7-14.
- Visual reading: Full image and all three enlarged bands read. Gothic F/G/J restored. Run-in headings 38/39, quotient-ring sheaf, support and restriction, q-to-p presentation, cohomology coefficients, Proposition 2 and references all checked. The closed-affine local reduction is justified in CHECK_EVENTS by the explicit graph of 1/f.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 8, 'corrected/reading': 8, 'English/reading': 10}
- Completed: 2026-11-18 13:27:04 UTC.

<!-- FAC-CONTINUATION-PAGE-231 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1287-1312: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1287-1312: current printed-page marker block.
- `sources/english/components/035_II_2_37_sheaf_of_local_rings.tex`, lines 1-42: whole-component context; header locates printed pages 230-231.
- `sources/english/components/036_II_2_38_coherent_algebraic_sheaves.tex`, lines 1-19: whole-component context; header locates printed pages 231-231.
- `sources/english/components/037_II_2_39_ideal_sheaf_closed_subvariety.tex`, lines 1-31: whole-component context; header locates printed pages 231-232.

Reader page accounts (wording retained):

- 2026-11-28 04:31:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 35.

Entire page read in all layers, including no. 37 conclusion, no. 38 and no. 39. No corrected-French departure. Confirmed Gothic sheaves versus calligraphic O, the local presentation O_V^q -> O_V^p and the ideal image O -> O_V. Added the missing cf. before references 48 and 57 under the revised register standard.

Explicitly listed reviewed rows: 688, 689, 690, 691, 692, 693, 694, 695, 696, 697, 698, 699, 700, 701, 702, 703, 704, 705, 706, 707, 708, 709, 710, 711, 712, 713, 2032, 2033, 2616, 2617, 2980.

Latest row-verdict counts: confirmed 31.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 688, 689, 690, 691, 692, 693, 694, 695, 696, 697, 698, 699, 700, 701, 702, 703, 704, 705, 706, 707, 708, 709, 710, 711, 712, 713, 2032, 2033, 2616, 2617, 2980: **confirmed**. 2026-11-28 04:31:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read all three layers against the new 400-dpi bands; enlarged the presentation and reference line. Gothic J,F,G and calligraphic O, x,V subscripts, q-to-p presentation, short arrows, numbering and references are printed as retained. The French layers coincide on this page. The omitted cf. is restored without changing either anchor.

Exact event references: FAC-20261128-R688 at SECOND_READING.jsonl line 1179; FAC-20261128-R689 at SECOND_READING.jsonl line 1180; FAC-20261128-R690 at SECOND_READING.jsonl line 1181; FAC-20261128-R691 at SECOND_READING.jsonl line 1182; FAC-20261128-R692 at SECOND_READING.jsonl line 1183; FAC-20261128-R693 at SECOND_READING.jsonl line 1184; FAC-20261128-R694 at SECOND_READING.jsonl line 1185; FAC-20261128-R695 at SECOND_READING.jsonl line 1186; FAC-20261128-R696 at SECOND_READING.jsonl line 1187; FAC-20261128-R697 at SECOND_READING.jsonl line 1188; FAC-20261128-R698 at SECOND_READING.jsonl line 1189; FAC-20261128-R699 at SECOND_READING.jsonl line 1190; FAC-20261128-R700 at SECOND_READING.jsonl line 1191; FAC-20261128-R701 at SECOND_READING.jsonl line 1192; FAC-20261128-R702 at SECOND_READING.jsonl line 1193; FAC-20261128-R703 at SECOND_READING.jsonl line 1194; FAC-20261128-R704 at SECOND_READING.jsonl line 1195; FAC-20261128-R705 at SECOND_READING.jsonl line 1196; FAC-20261128-R706 at SECOND_READING.jsonl line 1197; FAC-20261128-R707 at SECOND_READING.jsonl line 1198; FAC-20261128-R708 at SECOND_READING.jsonl line 1199; FAC-20261128-R709 at SECOND_READING.jsonl line 1200; FAC-20261128-R710 at SECOND_READING.jsonl line 1201; FAC-20261128-R711 at SECOND_READING.jsonl line 1202; FAC-20261128-R712 at SECOND_READING.jsonl line 1203; FAC-20261128-R713 at SECOND_READING.jsonl line 1204; FAC-20261128-R2032 at SECOND_READING.jsonl line 1205; FAC-20261128-R2033 at SECOND_READING.jsonl line 1206; FAC-20261128-R2616 at SECOND_READING.jsonl line 1207; FAC-20261128-R2617 at SECOND_READING.jsonl line 1208; FAC-20261128-R2980 at SECOND_READING.jsonl line 1209.

Image locators supplied by the reader: `work/images_20261128/p231_band1.png`; `work/images_20261128/p231_band2.png`; `work/images_20261128/p231_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-231 END -->

### Printed page 232

- Scan: PDF page 37, scan idx 36; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1313-1334; `sources/french-corrected/fac_body.tex`, lines 1313-1334.
- English comparison: components/037_II_2_39_ideal_sheaf_closed_subvariety.tex, lines 16-31; components/038_II_2_40_sheaves_of_fractional_ideals.tex, lines 7-14 through the common-denominator sentence at the page boundary.
- Visual reading: Full page and all three enlarged bands read. Gothic F/G/J/R restored; exact sequence, support, annihilator, powers, extension exponents V/W, run-in heading 40 and all proof steps checked. The English denominator condition was corrected from nowhere zero to not identically zero, justified by multiplication in K(V) and the explicit 1/t example.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 9, 'corrected/reading': 9, 'English/reading': 9, 'English/translation': 1}
- Completed: 2026-11-18 13:28:03 UTC.

<!-- FAC-CONTINUATION-PAGE-232 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1313-1334: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1313-1334: current printed-page marker block.
- `sources/english/components/037_II_2_39_ideal_sheaf_closed_subvariety.tex`, lines 1-31: whole-component context; header locates printed pages 231-232.
- `sources/english/components/038_II_2_40_sheaves_of_fractional_ideals.tex`, lines 1-14: whole-component context; header locates printed pages 232-233.

Reader page accounts (wording retained):

- 2026-11-28 04:31:48 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 36.

Read all three layers. No French-layer departure. Confirmed displayed exact sequence and all sheaf indices. Confirmed earlier English correction of h nowhere zero to h not identically zero by the explicit 1/t example and multiplication-by-h kernel equality; record a targeted proof event separately. Restored two parenthetical resp. pairs.

Explicitly listed reviewed rows: 714, 715, 716, 717, 718, 719, 720, 721, 722, 723, 724, 725, 726, 727, 728, 729, 730, 731, 732, 733, 734, 735, 736, 737, 738, 739, 740, 741, 2618, 2619, 2620, 2981, 2982.

Latest row-verdict counts: confirmed 33.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 714, 715, 716, 717, 718, 719, 720, 721, 722, 723, 724, 725, 726, 727, 728, 729, 730, 731, 732, 733, 734, 735, 736, 737, 738, 739, 740, 741, 2618, 2619, 2620, 2981, 2982: **confirmed**. 2026-11-28 04:31:48 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers compared to the new 400-dpi page and enlarged exact sequence/denominator details. Gothic J,F,G,R, calligraphic O, superscript V and subscript W, short arrows, centered dots and reference numbers agree. The rational denominator is nonzero as a rational function, not required to be a unit at x: on A1 the representation 1/t = 1/t at x=0 has regular numerator and denominator, with denominator vanishing at x. Multiplication by h in K(V) takes sum a_i f_i to sum a_i g_i, so the relation submodules are literally equal. The two resp. pairs have been restored.

Exact event references: FAC-20261128-R714 at SECOND_READING.jsonl line 1210; FAC-20261128-R715 at SECOND_READING.jsonl line 1211; FAC-20261128-R716 at SECOND_READING.jsonl line 1212; FAC-20261128-R717 at SECOND_READING.jsonl line 1213; FAC-20261128-R718 at SECOND_READING.jsonl line 1214; FAC-20261128-R719 at SECOND_READING.jsonl line 1215; FAC-20261128-R720 at SECOND_READING.jsonl line 1216; FAC-20261128-R721 at SECOND_READING.jsonl line 1217; FAC-20261128-R722 at SECOND_READING.jsonl line 1218; FAC-20261128-R723 at SECOND_READING.jsonl line 1219; FAC-20261128-R724 at SECOND_READING.jsonl line 1220; FAC-20261128-R725 at SECOND_READING.jsonl line 1221; FAC-20261128-R726 at SECOND_READING.jsonl line 1222; FAC-20261128-R727 at SECOND_READING.jsonl line 1223; FAC-20261128-R728 at SECOND_READING.jsonl line 1224; FAC-20261128-R729 at SECOND_READING.jsonl line 1225; FAC-20261128-R730 at SECOND_READING.jsonl line 1226; FAC-20261128-R731 at SECOND_READING.jsonl line 1227; FAC-20261128-R732 at SECOND_READING.jsonl line 1228; FAC-20261128-R733 at SECOND_READING.jsonl line 1229; FAC-20261128-R734 at SECOND_READING.jsonl line 1230; FAC-20261128-R735 at SECOND_READING.jsonl line 1231; FAC-20261128-R736 at SECOND_READING.jsonl line 1232; FAC-20261128-R737 at SECOND_READING.jsonl line 1233; FAC-20261128-R738 at SECOND_READING.jsonl line 1234; FAC-20261128-R739 at SECOND_READING.jsonl line 1235; FAC-20261128-R740 at SECOND_READING.jsonl line 1236; FAC-20261128-R741 at SECOND_READING.jsonl line 1237; FAC-20261128-R2618 at SECOND_READING.jsonl line 1238; FAC-20261128-R2619 at SECOND_READING.jsonl line 1239; FAC-20261128-R2620 at SECOND_READING.jsonl line 1240; FAC-20261128-R2981 at SECOND_READING.jsonl line 1241; FAC-20261128-R2982 at SECOND_READING.jsonl line 1242.

Image locators supplied by the reader: `work/images_20261128/p232_band1.png`; `work/images_20261128/p232_band2.png`; `work/images_20261128/p232_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-232 END -->

### Printed page 233

- Scan: PDF page 38, scan idx 37; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1335-1361; `sources/french-corrected/fac_body.tex`, lines 1335-1361.
- English comparison: `sources/english/components/038_II_2_40_sheaves_of_fractional_ideals.tex`, line 14 continuation; `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex`, lines 1–35; `sources/english/components/040_II_3_42_affine_varieties.tex`, lines 1–13 through the first definition.
- Visual reading: Full 400-dpi page and three enlarged overlapping bands: checked Gothic R, S, F; round O; restriction superscript/subscript; GL bold; Ω, p-covectors, h^{p,q}, all Betti indices, ≥ with doubled equality, accents, references, author notes 3–4, run-in headings 41–42 and centered §3. Restored the indicated alphabets and heading/footnote structures. English formulas and all paragraphs compared; espace fibré rendered bundle throughout this page under the supplied glossary. Author historical proposals and qualifications preserved. The converse construction after Proposition 5 has an explicit transition-matrix check event.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 6, 'corrected/reading': 6, 'as-printed/structure': 5, 'corrected/structure': 5, 'English/reading': 6, 'English/translation': 5}
- Completed: 2026-11-18 13:33:09 UTC.

### Hourly checkpoint 01

Saved successfully after printed page 233, at approximately 13:34 UTC on 2026-11-18: FAC_CHECK_checkpoint_01.zip, 5,991,498 bytes. The first hourly target was 13:31:38 UTC; the save followed completion of the active page. Exact replay passed for all 88 supplied source files, with 774 recorded changes and 37 completed pages. No earlier checkpoint existed.

<!-- FAC-CONTINUATION-PAGE-233 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1335-1357: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1335-1357: current printed-page marker block.
- `sources/english/components/038_II_2_40_sheaves_of_fractional_ideals.tex`, lines 1-14: whole-component context; header locates printed pages 232-233.
- `sources/english/components/039_II_2_41_sheaf_associated_fiber_space.tex`, lines 1-29: whole-component context; header locates printed pages 233-233.
- `sources/english/components/040_II_3_42_affine_varieties.tex`, lines 1-46: whole-component context; header locates printed pages 233-234.

Reader page accounts (wording retained):

- 2026-11-28 04:32:22 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 37.

All layers read, including no. 40 conclusion, no. 41, footnotes 3–4 and opening of no. 42. French layers coincide. Confirmed all sheaf letters, restriction-map indices, the h^{p,q} and B_n inline formulas, GL boldface and author footnotes; no new source correction. Mathematical status of the proposed general Betti numbers belongs to later notes.

Explicitly listed reviewed rows: 742, 743, 744, 745, 746, 747, 748, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 769, 770, 771, 772, 773, 774, 2034, 2035, 2036, 2621, 2622, 2623, 2624, 2625, 2626.

Latest row-verdict counts: confirmed 43.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 742, 743, 744, 745, 746, 747, 748, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 769, 770, 771, 772, 773, 774, 2034, 2035, 2036, 2621, 2622, 2623, 2624, 2625, 2626: **confirmed**. 2026-11-28 04:32:22 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Three new 400-dpi bands and enlarged restriction indices, full-size sum and footnotes inspected. Gothic R,S,F, bold GL, calligraphic O and Greek Omega, all r,p,q indices, printed short arrows and side-bound sum agree. Heading run-ins and centered section heading follow print. Footnotes 3 and 4 remain author notes with the correct anchors and citations. Bundle retains the same total space, projection, vector fibers, GL(r,K) transition matrices and section sheaf, with identity maps on all this datum; new standard/glossary provides no competing replacement for the whole term. The author’s prospective discussion of Betti numbers is retained as author text.

Exact event references: FAC-20261128-R742 at SECOND_READING.jsonl line 1243; FAC-20261128-R743 at SECOND_READING.jsonl line 1244; FAC-20261128-R744 at SECOND_READING.jsonl line 1245; FAC-20261128-R745 at SECOND_READING.jsonl line 1246; FAC-20261128-R746 at SECOND_READING.jsonl line 1247; FAC-20261128-R747 at SECOND_READING.jsonl line 1248; FAC-20261128-R748 at SECOND_READING.jsonl line 1249; FAC-20261128-R749 at SECOND_READING.jsonl line 1250; FAC-20261128-R750 at SECOND_READING.jsonl line 1251; FAC-20261128-R751 at SECOND_READING.jsonl line 1252; FAC-20261128-R752 at SECOND_READING.jsonl line 1253; FAC-20261128-R753 at SECOND_READING.jsonl line 1254; FAC-20261128-R754 at SECOND_READING.jsonl line 1255; FAC-20261128-R755 at SECOND_READING.jsonl line 1256; FAC-20261128-R756 at SECOND_READING.jsonl line 1257; FAC-20261128-R757 at SECOND_READING.jsonl line 1258; FAC-20261128-R758 at SECOND_READING.jsonl line 1259; FAC-20261128-R759 at SECOND_READING.jsonl line 1260; FAC-20261128-R760 at SECOND_READING.jsonl line 1261; FAC-20261128-R761 at SECOND_READING.jsonl line 1262; FAC-20261128-R762 at SECOND_READING.jsonl line 1263; FAC-20261128-R763 at SECOND_READING.jsonl line 1264; FAC-20261128-R764 at SECOND_READING.jsonl line 1265; FAC-20261128-R765 at SECOND_READING.jsonl line 1266; FAC-20261128-R766 at SECOND_READING.jsonl line 1267; FAC-20261128-R767 at SECOND_READING.jsonl line 1268; FAC-20261128-R768 at SECOND_READING.jsonl line 1269; FAC-20261128-R769 at SECOND_READING.jsonl line 1270; FAC-20261128-R770 at SECOND_READING.jsonl line 1271; FAC-20261128-R771 at SECOND_READING.jsonl line 1272; FAC-20261128-R772 at SECOND_READING.jsonl line 1273; FAC-20261128-R773 at SECOND_READING.jsonl line 1274; FAC-20261128-R774 at SECOND_READING.jsonl line 1275; FAC-20261128-R2034 at SECOND_READING.jsonl line 1276; FAC-20261128-R2035 at SECOND_READING.jsonl line 1277; FAC-20261128-R2036 at SECOND_READING.jsonl line 1278; FAC-20261128-R2621 at SECOND_READING.jsonl line 1279; FAC-20261128-R2622 at SECOND_READING.jsonl line 1280; FAC-20261128-R2623 at SECOND_READING.jsonl line 1281; FAC-20261128-R2624 at SECOND_READING.jsonl line 1282; FAC-20261128-R2625 at SECOND_READING.jsonl line 1283; FAC-20261128-R2626 at SECOND_READING.jsonl line 1284.

Image locators supplied by the reader: `work/images_20261128/p233_band1.png`; `work/images_20261128/p233_band2.png`; `work/images_20261128/p233_band3.png`.

- Rows 3044: **confirmed**. 2026-11-28 05:27:23 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan italicizes forme différentielle, across a line break; preserve that authorial emphasis in the existing English phrase.

Exact event references: FAC-20261128-R3044 at SECOND_READING.jsonl line 3044.

Image locators supplied by the reader: `FAC_CHECK/evidence/recurrence_p233_emphasis.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-233 END -->

### Printed page 234

- Scan: PDF page 39, scan idx 38; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1358-1388; `sources/french-corrected/fac_body.tex`, lines 1358-1388.
- English comparison: `sources/english/components/040_II_3_42_affine_varieties.tex`, lines 13–46; `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex`, lines 1–8 through Let V be.
- Visual reading: Full 400-dpi page and three enlarged bands checked line by line: products and closed subvarieties, diagonal map and both occurrences of Δ∩U×V, VA_II, V_f, λ.f(x), π and ω and the order of their compositions, primed U/F, polynomial accents, Gothic U and all covering indices. Heading 43 restored as run-in. Joined the interrupted sentence across the preceding author-footnote commands and page marker; all note text and markers preserved. English agrees paragraph by paragraph. The nonseparated intersection remark is supported by an explicit doubled-plane example in the event ledger.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2}
- Completed: 2026-11-18 13:34:47 UTC.

Process note, 2026-11-18 13:36:29 UTC: the first p. 235 edit call stopped at its initial uniqueness assertion, before any edit. A following queued call rendered and printed the text packet for p. 236 early; no p. 236 image was viewed and no p. 236 decision was made. The p. 235 edit was retried with full-line context and completed before viewing p. 236.

<!-- FAC-CONTINUATION-PAGE-234 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1358-1388: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1358-1388: current printed-page marker block.
- `sources/english/components/040_II_3_42_affine_varieties.tex`, lines 1-46: whole-component context; header locates printed pages 233-234.
- `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex`, lines 1-62: whole-component context; header locates printed pages 234-236.

Reader page accounts (wording retained):

- 2026-11-28 04:32:57 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 38.

All three layers checked. French layers coincide. Confirmed principal-open graph lambda.f(x)=1, mutually inverse pi and omega, primed closed complements, exact covering indices and short arrows. The unparenthesized printed intersection notation is retained; its explicit map is documented. English proof-closing cqfd had been omitted and is restored.

Explicitly listed reviewed rows: 775, 776, 777, 778, 2627, 2628, 2629, 2630, 2631, 2983.

Latest row-verdict counts: confirmed 10.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 775, 776, 777, 778, 2627, 2628, 2629, 2630, 2631, 2983: **confirmed**. 2026-11-28 04:32:57 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers read against the fresh 400-dpi bands. Enlarged lambda product to verify the low dot. Printed short diagonal arrow, both unparenthesized Delta intersection U times V formulas, V_f and V_P, primed U/F, VA_II and covering indices match. Parentheses are not inserted into the printed intersection notation: the map x -> (x,x), with inverse first projection, specifies Delta intersect (U times V) exactly. Page continuation around footnotes and run-in heading 43 agree. Omitted cqfd restored in English.

Exact event references: FAC-20261128-R775 at SECOND_READING.jsonl line 1285; FAC-20261128-R776 at SECOND_READING.jsonl line 1286; FAC-20261128-R777 at SECOND_READING.jsonl line 1287; FAC-20261128-R778 at SECOND_READING.jsonl line 1288; FAC-20261128-R2627 at SECOND_READING.jsonl line 1289; FAC-20261128-R2628 at SECOND_READING.jsonl line 1290; FAC-20261128-R2629 at SECOND_READING.jsonl line 1291; FAC-20261128-R2630 at SECOND_READING.jsonl line 1292; FAC-20261128-R2631 at SECOND_READING.jsonl line 1293; FAC-20261128-R2983 at SECOND_READING.jsonl line 1294.

Image locators supplied by the reader: `work/images_20261128/p234_band1.png`; `work/images_20261128/p234_band2.png`; `work/images_20261128/p234_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-234 END -->

### Printed page 235

- Scan: PDF page 40, scan idx 39; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1389-1426; `sources/french-corrected/fac_body.tex`, lines 1389-1426.
- English comparison: `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex`, lines 8–74 through The hypothesis on s means that.
- Visual reading: Full 400-dpi page, three enlarged bands and dedicated Roman/italic A crops. Round script O restored throughout both French layers; Gothic F in English restored. All indices, ideal letters, membership signs, powers, arithmetic products, accents, displays and conditions (a)–(c) inspected. English compared through the page continuation, with fraction field aligned to glossary. The first intersection formula really contains Roman A: T0024 is withdrawn as a transcription repair, diplomatic Roman A restored, corrected italic A retained as original alphabet slip AUD-M235-A. The identity is on the single quotient ring defined at the page top. The otherwise redundant =A is mathematically true and is retained.
- Existing corrected-French entries: No C entry. T0024 overturned as described; new original alphabet slip AUD-M235-A justifies the corrected-layer italic A.
- New changes: {'as-printed/reading': 8, 'corrected/reading': 7, 'English/reading': 2, 'English/translation': 1}
- Completed: 2026-11-18 13:36:29 UTC.

<!-- FAC-CONTINUATION-PAGE-235 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1389-1426: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1389-1426: current printed-page marker block.
- `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex`, lines 1-62: whole-component context; header locates printed pages 234-236.

Reader page accounts (wording retained):

- 2026-11-28 04:33:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 39.

All layers compared. Retained upright A diplomatically and italic coordinate-ring A in corrected French; recorded exact identification is the identity of K[X]/I(V). Confirmed calligraphic O restorations, all p/q indices, displayed homomorphism and generators, and inline full-size sums. Historical duplicated displaystyle and prose-to-equation intermediate rows amended, with their later repairs confirmed. No new source change.

Explicitly listed reviewed rows: 779, 780, 781, 782, 783, 784, 785, 786, 787, 788, 789, 790, 791, 792, 793, 794, 795, 796, 2037, 2038, 2039, 2040, 2041, 2042, 2632, 2633, 2634, 2635, 2636, 2637, 2638, 2639, 2640, 2641, 2642, 2938.

Latest row-verdict counts: amended 2; confirmed 34.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 779, 780, 781, 782, 783, 784, 785, 786, 787, 788, 789, 790, 791, 792, 793, 794, 795, 796, 2038, 2039, 2040, 2041, 2042, 2632, 2633, 2634, 2635, 2636, 2637, 2638, 2640, 2641, 2642, 2938: **confirmed**. 2026-11-28 04:33:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

New full-page bands and enlarged A/O, two sums and generator indices were inspected. The first intersection identity has upright A in print; corrected italic A denotes the previously defined coordinate ring under its identity map, with no new ring introduced. Structure-sheaf O is calligraphic, F/m/a are Gothic where printed. Both sums have full-size signs, no limits, and centered product dots. Generator lists use centered dots and end in a semicolon. Fraction field is the revised glossary term via identity on fractions. Row 2938 correctly removes the duplicated style command and gives the second sum the same printed size.

Exact event references: FAC-20261128-R779 at SECOND_READING.jsonl line 1295; FAC-20261128-R780 at SECOND_READING.jsonl line 1296; FAC-20261128-R781 at SECOND_READING.jsonl line 1297; FAC-20261128-R782 at SECOND_READING.jsonl line 1298; FAC-20261128-R783 at SECOND_READING.jsonl line 1299; FAC-20261128-R784 at SECOND_READING.jsonl line 1300; FAC-20261128-R785 at SECOND_READING.jsonl line 1301; FAC-20261128-R786 at SECOND_READING.jsonl line 1302; FAC-20261128-R787 at SECOND_READING.jsonl line 1303; FAC-20261128-R788 at SECOND_READING.jsonl line 1304; FAC-20261128-R789 at SECOND_READING.jsonl line 1305; FAC-20261128-R790 at SECOND_READING.jsonl line 1306; FAC-20261128-R791 at SECOND_READING.jsonl line 1307; FAC-20261128-R792 at SECOND_READING.jsonl line 1308; FAC-20261128-R793 at SECOND_READING.jsonl line 1309; FAC-20261128-R794 at SECOND_READING.jsonl line 1310; FAC-20261128-R795 at SECOND_READING.jsonl line 1311; FAC-20261128-R796 at SECOND_READING.jsonl line 1312; FAC-20261128-R2038 at SECOND_READING.jsonl line 1313; FAC-20261128-R2039 at SECOND_READING.jsonl line 1314; FAC-20261128-R2040 at SECOND_READING.jsonl line 1315; FAC-20261128-R2041 at SECOND_READING.jsonl line 1316; FAC-20261128-R2042 at SECOND_READING.jsonl line 1317; FAC-20261128-R2632 at SECOND_READING.jsonl line 1318; FAC-20261128-R2633 at SECOND_READING.jsonl line 1319; FAC-20261128-R2634 at SECOND_READING.jsonl line 1320; FAC-20261128-R2635 at SECOND_READING.jsonl line 1321; FAC-20261128-R2636 at SECOND_READING.jsonl line 1322; FAC-20261128-R2637 at SECOND_READING.jsonl line 1323; FAC-20261128-R2638 at SECOND_READING.jsonl line 1324; FAC-20261128-R2640 at SECOND_READING.jsonl line 1325; FAC-20261128-R2641 at SECOND_READING.jsonl line 1326; FAC-20261128-R2642 at SECOND_READING.jsonl line 1327; FAC-20261128-R2938 at SECOND_READING.jsonl line 1328.

Image locators supplied by the reader: `work/images_20261128/p235_band1.png`; `work/images_20261128/p235_band2.png`; `work/images_20261128/p235_band3.png`.

- Rows 2037: **amended**. 2026-11-28 04:33:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The inline placement was right, but this intermediate equality formula was not printed: the source names A as the quotient ring in prose. Row 2636 restores the actual form, confirmed in the opening band.

Exact event references: FAC-20261128-R2037 at SECOND_READING.jsonl line 1329.

Image locators supplied by the reader: `work/images_20261128/p235_band1.png`; `work/images_20261128/p235_band2.png`; `work/images_20261128/p235_band3.png`.

- Rows 2639: **amended**. 2026-11-28 04:33:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

This operation repeated displaystyle before the first sum instead of sizing the second sum. Row 2938 explicitly repairs both; the enlarged sums crop confirms the current final source.

Exact event references: FAC-20261128-R2639 at SECOND_READING.jsonl line 1330.

Image locators supplied by the reader: `work/images_20261128/p235_band1.png`; `work/images_20261128/p235_band2.png`; `work/images_20261128/p235_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-034: diplomatic lines 1401-1401; corrected lines 1401-1401; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["\\mathrm{", ""], ["}", ""]]
```

<!-- FAC-CONTINUATION-PAGE-235 END -->

### Printed page 236

- Scan: PDF page 41, scan idx 40; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1427-1463; `sources/french-corrected/fac_body.tex`, lines 1427-1463.
- English comparison: `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex`, lines 74–84 from for every x; `sources/english/components/042_II_3_44_vanishing_cohomology_groups.tex`, lines 1–68.
- Visual reading: Full 400-dpi page, three enlarged bands and separate crops for both unaccented verbs and the sign exponent. Checked all σ(x) and stalk indices, i=1 to i=p, Q powers, product indices, finite-family quantifiers, membership, empty-set signs, the two distinct O^p / O_X^p occurrences, display punctuation, no.44 standalone heading and side-position summation bounds. Round O restored in French; English Gothic F restored, added X removed at the precise O^p occurrence, and editorial footnote removed. Its mathematical justification is retained separately. C0029 verified by an explicit cocycle calculation.
- Existing corrected-French entries: C0028 confirmed: coincident and coincideront lack diaereses in their respective cropped occurrences; corrected coïncident/coïncideront retained. C0029 confirmed: print has (-1)^q; corrected (-1)^j is required by the coboundary/cocycle identity.
- New changes: {'as-printed/reading': 7, 'corrected/reading': 7, 'English/reading': 6, 'English/translation': 2}
- Completed: 2026-11-18 13:37:32 UTC.

<!-- FAC-CONTINUATION-PAGE-236 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1427-1462: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1427-1462: current printed-page marker block.
- `sources/english/components/041_II_3_43_preliminary_irreducible_varieties.tex`, lines 1-62: whole-component context; header locates printed pages 234-236.
- `sources/english/components/042_II_3_44_vanishing_cohomology_groups.tex`, lines 1-82: whole-component context; header locates printed pages 236-237.

Reader page accounts (wording retained):

- 2026-11-28 04:35:56 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 40.

Confirmed the two original missing diaereses and the q-to-j coboundary repair by an explicit calculation. Checked every earlier row and all current layers against the rendered page. Restored the English continuing clause after the definition of k; all signs, omission accents, font alphabets and side summation bounds match the source.

Explicitly listed reviewed rows: 797, 798, 799, 800, 801, 802, 803, 804, 805, 806, 807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 818, 2043, 2044, 2045, 2046, 2047, 2048, 2049, 2050, 2053, 2054, 2055, 2056, 2643, 2644, 2645, 2646, 2647, 2648, 2649, 2650, 2651, 2652, 2984.

Latest row-verdict counts: amended 1; confirmed 44.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 797, 798, 799, 800, 801, 802, 803, 804, 805, 806, 807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 818, 2043, 2044, 2046, 2047, 2048, 2049, 2050, 2053, 2054, 2055, 2056, 2643, 2644, 2645, 2646, 2647, 2648, 2649, 2650, 2651, 2652, 2984: **confirmed**. 2026-11-28 04:35:56 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All bands and enlarged sign/diacritic crops checked. Printed O is calligraphic and F/U Gothic; inline sums are full-size with right-hand bounds, all multiple indices have centered dots, the empty set is the slashed-circle form, and the omission accent is narrow. The original q exponent is retained diplomatically; j in the other two layers follows exactly from the alternating coboundary (explicit calculation recorded). Both unaccented coincident/coincideront are visible in print and receive the first-i diaeresis in corrected French. The editorial footnote removal preserves the author text. The continuation clause after the first k display is restored in row 2984.

Exact event references: FAC-20261128-R797 at SECOND_READING.jsonl line 1331; FAC-20261128-R798 at SECOND_READING.jsonl line 1332; FAC-20261128-R799 at SECOND_READING.jsonl line 1333; FAC-20261128-R800 at SECOND_READING.jsonl line 1334; FAC-20261128-R801 at SECOND_READING.jsonl line 1335; FAC-20261128-R802 at SECOND_READING.jsonl line 1336; FAC-20261128-R803 at SECOND_READING.jsonl line 1337; FAC-20261128-R804 at SECOND_READING.jsonl line 1338; FAC-20261128-R805 at SECOND_READING.jsonl line 1339; FAC-20261128-R806 at SECOND_READING.jsonl line 1340; FAC-20261128-R807 at SECOND_READING.jsonl line 1341; FAC-20261128-R808 at SECOND_READING.jsonl line 1342; FAC-20261128-R809 at SECOND_READING.jsonl line 1343; FAC-20261128-R810 at SECOND_READING.jsonl line 1344; FAC-20261128-R811 at SECOND_READING.jsonl line 1345; FAC-20261128-R812 at SECOND_READING.jsonl line 1346; FAC-20261128-R813 at SECOND_READING.jsonl line 1347; FAC-20261128-R814 at SECOND_READING.jsonl line 1348; FAC-20261128-R815 at SECOND_READING.jsonl line 1349; FAC-20261128-R816 at SECOND_READING.jsonl line 1350; FAC-20261128-R817 at SECOND_READING.jsonl line 1351; FAC-20261128-R818 at SECOND_READING.jsonl line 1352; FAC-20261128-R2043 at SECOND_READING.jsonl line 1353; FAC-20261128-R2044 at SECOND_READING.jsonl line 1354; FAC-20261128-R2046 at SECOND_READING.jsonl line 1355; FAC-20261128-R2047 at SECOND_READING.jsonl line 1356; FAC-20261128-R2048 at SECOND_READING.jsonl line 1357; FAC-20261128-R2049 at SECOND_READING.jsonl line 1358; FAC-20261128-R2050 at SECOND_READING.jsonl line 1359; FAC-20261128-R2053 at SECOND_READING.jsonl line 1360; FAC-20261128-R2054 at SECOND_READING.jsonl line 1361; FAC-20261128-R2055 at SECOND_READING.jsonl line 1362; FAC-20261128-R2056 at SECOND_READING.jsonl line 1363; FAC-20261128-R2643 at SECOND_READING.jsonl line 1364; FAC-20261128-R2644 at SECOND_READING.jsonl line 1365; FAC-20261128-R2645 at SECOND_READING.jsonl line 1366; FAC-20261128-R2646 at SECOND_READING.jsonl line 1367; FAC-20261128-R2647 at SECOND_READING.jsonl line 1368; FAC-20261128-R2648 at SECOND_READING.jsonl line 1369; FAC-20261128-R2649 at SECOND_READING.jsonl line 1370; FAC-20261128-R2650 at SECOND_READING.jsonl line 1371; FAC-20261128-R2651 at SECOND_READING.jsonl line 1372; FAC-20261128-R2652 at SECOND_READING.jsonl line 1373; FAC-20261128-R2984 at SECOND_READING.jsonl line 1374.

Image locators supplied by the reader: `work/images_20261128/p236_band1.png`; `work/images_20261128/p236_band2.png`; `work/images_20261128/p236_band3.png`.

- Rows 2045: **amended**. 2026-11-28 04:35:56 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Moving the vanishing formula inline was right, but the intermediate math-mode qquad and nested italic prose were not the printed structure. Row 2645 restores the degree qualifier to the same prose sentence and is confirmed by the first band.

Exact event references: FAC-20261128-R2045 at SECOND_READING.jsonl line 1375.

Image locators supplied by the reader: `work/images_20261128/p236_band1.png`; `work/images_20261128/p236_band2.png`; `work/images_20261128/p236_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-035: diplomatic lines 1437-1437; corrected lines 1437-1437; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["i", "ï"]]
```

- FR-DIFF-036: diplomatic lines 1453-1453; corrected lines 1453-1453; original C IDs: FAC-FR-C0028.
  Association: exact region bytes on the same printed page.

```json
[["i", "ï"]]
```

- FR-DIFF-037: diplomatic lines 1461-1461; corrected lines 1461-1461; original C IDs: FAC-FR-C0029.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["q", "j"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0028: confirmed. - Existing corrected-French entries: C0028 confirmed: coincident and coincideront lack diaereses in their respective cropped occurrences; corrected coïncident/coïncideront retained. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 3537.

- FAC-FR-C0029: confirmed. C0029 confirmed: print has (-1)^q; corrected (-1)^j is required by the coboundary/cocycle identity. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 3537.

<!-- FAC-CONTINUATION-PAGE-236 END -->

### Printed page 237

- Scan: PDF page 42, scan idx 41; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1463-1500; `sources/french-corrected/fac_body.tex`, lines 1463-1500.
- English comparison: `sources/english/components/042_II_3_44_vanishing_cohomology_groups.tex`, lines 69–104; `sources/english/components/043_II_3_45_global_sections_affine_variety.tex`, lines 1–41.
- Visual reading: Full 400-dpi page and all three enlarged bands: first display and same-line cqfd., corollaries 1–3, all ring/sheaf alphabets, no.45 standalone heading, closed embedding and extension-by-zero passage, Q_i and p_i indices, σ_{0i}, prime on s_i, and coïncide diaeresis checked. Restored Gothic F/J in both French layers and English, side sum index and cqfd. placement; removed the false opening paragraph boundary after the preceding display. English paragraphs and formulas agree through s_i′=φ_i(σ_i). The quotient-to-restriction morphism used in Corollary 3 is recorded in CHECK_EVENTS.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 9, 'corrected/reading': 9, 'English/reading': 10, 'as-printed/structure': 2, 'corrected/structure': 2}
- Completed: 2026-11-18 13:38:24 UTC.

<!-- FAC-CONTINUATION-PAGE-237 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1463-1500: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1463-1500: current printed-page marker block.
- `sources/english/components/042_II_3_44_vanishing_cohomology_groups.tex`, lines 1-82: whole-component context; header locates printed pages 236-237.
- `sources/english/components/043_II_3_45_global_sections_affine_variety.tex`, lines 1-61: whole-component context; header locates printed pages 237-238.

Reader page accounts (wording retained):

- 2026-11-28 04:37:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 41.

All prior rows and all layers compared; French layers coincide. Confirmed the final cocycle identity and its printed proof close, the three corollaries, local presentation maps, p_i exponents, sigma_0i and s_i-prime. Restored the English opening conjunction after a comma-ended display. Two intermediate math-mode prose constructions amended by their already recorded later repairs.

Explicitly listed reviewed rows: 819, 820, 821, 822, 823, 824, 825, 826, 827, 828, 829, 830, 831, 832, 833, 834, 835, 836, 837, 838, 839, 840, 841, 842, 843, 844, 845, 846, 847, 848, 849, 850, 2051, 2052, 2057, 2058, 2059, 2060, 2061, 2062, 2073, 2653, 2654, 2655, 2656, 2657, 2658, 2659, 2985.

Latest row-verdict counts: amended 2; confirmed 47.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 819, 820, 821, 822, 823, 824, 825, 826, 827, 828, 829, 830, 831, 832, 833, 834, 835, 836, 837, 838, 839, 840, 841, 842, 843, 844, 845, 846, 847, 848, 849, 850, 2051, 2052, 2057, 2058, 2060, 2062, 2073, 2653, 2654, 2655, 2656, 2657, 2658, 2659, 2985: **confirmed**. 2026-11-28 04:37:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three bands and enlarged cocycle/lemma formulas compared in all layers. The two French layers coincide. Confirmed Gothic F and J, calligraphic O, unindexed O in the corollary proof, short arrows, tuple dots, the prime on s_i, zero-before-i in sigma_0i and the n exponent. The French proof-closing cqfd occupies the display line. English conjunction continuation is repaired; formulas and the full paragraph meanings match corrected French.

Exact event references: FAC-20261128-R819 at SECOND_READING.jsonl line 1376; FAC-20261128-R820 at SECOND_READING.jsonl line 1377; FAC-20261128-R821 at SECOND_READING.jsonl line 1378; FAC-20261128-R822 at SECOND_READING.jsonl line 1379; FAC-20261128-R823 at SECOND_READING.jsonl line 1380; FAC-20261128-R824 at SECOND_READING.jsonl line 1381; FAC-20261128-R825 at SECOND_READING.jsonl line 1382; FAC-20261128-R826 at SECOND_READING.jsonl line 1383; FAC-20261128-R827 at SECOND_READING.jsonl line 1384; FAC-20261128-R828 at SECOND_READING.jsonl line 1385; FAC-20261128-R829 at SECOND_READING.jsonl line 1386; FAC-20261128-R830 at SECOND_READING.jsonl line 1387; FAC-20261128-R831 at SECOND_READING.jsonl line 1388; FAC-20261128-R832 at SECOND_READING.jsonl line 1389; FAC-20261128-R833 at SECOND_READING.jsonl line 1390; FAC-20261128-R834 at SECOND_READING.jsonl line 1391; FAC-20261128-R835 at SECOND_READING.jsonl line 1392; FAC-20261128-R836 at SECOND_READING.jsonl line 1393; FAC-20261128-R837 at SECOND_READING.jsonl line 1394; FAC-20261128-R838 at SECOND_READING.jsonl line 1395; FAC-20261128-R839 at SECOND_READING.jsonl line 1396; FAC-20261128-R840 at SECOND_READING.jsonl line 1397; FAC-20261128-R841 at SECOND_READING.jsonl line 1398; FAC-20261128-R842 at SECOND_READING.jsonl line 1399; FAC-20261128-R843 at SECOND_READING.jsonl line 1400; FAC-20261128-R844 at SECOND_READING.jsonl line 1401; FAC-20261128-R845 at SECOND_READING.jsonl line 1402; FAC-20261128-R846 at SECOND_READING.jsonl line 1403; FAC-20261128-R847 at SECOND_READING.jsonl line 1404; FAC-20261128-R848 at SECOND_READING.jsonl line 1405; FAC-20261128-R849 at SECOND_READING.jsonl line 1406; FAC-20261128-R850 at SECOND_READING.jsonl line 1407; FAC-20261128-R2051 at SECOND_READING.jsonl line 1408; FAC-20261128-R2052 at SECOND_READING.jsonl line 1409; FAC-20261128-R2057 at SECOND_READING.jsonl line 1410; FAC-20261128-R2058 at SECOND_READING.jsonl line 1411; FAC-20261128-R2060 at SECOND_READING.jsonl line 1412; FAC-20261128-R2062 at SECOND_READING.jsonl line 1413; FAC-20261128-R2073 at SECOND_READING.jsonl line 1414; FAC-20261128-R2653 at SECOND_READING.jsonl line 1415; FAC-20261128-R2654 at SECOND_READING.jsonl line 1416; FAC-20261128-R2655 at SECOND_READING.jsonl line 1417; FAC-20261128-R2656 at SECOND_READING.jsonl line 1418; FAC-20261128-R2657 at SECOND_READING.jsonl line 1419; FAC-20261128-R2658 at SECOND_READING.jsonl line 1420; FAC-20261128-R2659 at SECOND_READING.jsonl line 1421; FAC-20261128-R2985 at SECOND_READING.jsonl line 1422.

Image locators supplied by the reader: `work/images_20261128/p237_band1.png`; `work/images_20261128/p237_band2.png`; `work/images_20261128/p237_band3.png`.

- Rows 2059, 2061: **amended**. 2026-11-28 04:37:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The movement inline was correct, but the intermediate over-domain qualifiers were inside math mode with added spacing. Rows 2658 and 2659 put them back in the surrounding prose, matching the scan.

Exact event references: FAC-20261128-R2059 at SECOND_READING.jsonl line 1423; FAC-20261128-R2061 at SECOND_READING.jsonl line 1424.

Image locators supplied by the reader: `work/images_20261128/p237_band1.png`; `work/images_20261128/p237_band2.png`; `work/images_20261128/p237_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-237 END -->

### Printed page 238

- Scan: PDF page 43, scan idx 42; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1501-1530; `sources/french-corrected/fac_body.tex`, lines 1501-1530.
- English comparison: `sources/english/components/043_II_3_45_global_sections_affine_variety.tex`, lines 42–100; `sources/english/components/044_II_3_46_affine_cohomology_coherent_sheaf.tex`, lines 1–43.
- Visual reading: Full 400-dpi page and three enlarged bands inspected: all primes and n,m,n+m powers; the two genuine diaereses at the page opening; Gothic F/A/B/C/J/R and round O; images/kernels; arrow labels α/β; run-in two-line heading 46; short exact sequence zeros, cochain sequence, H^{q+1} and strict q>0. Restored Gothic alphabets, the paragraph before La suite de complexes, English module of finite type, and original emphasis on exactness. The finite uniform-exponent gluing step is recorded as a targeted proof check.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 10, 'corrected/reading': 10, 'English/reading': 27, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/translation': 1}
- Completed: 2026-11-18 13:39:17 UTC.

<!-- FAC-CONTINUATION-PAGE-238 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1501-1530: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1501-1530: current printed-page marker block.
- `sources/english/components/043_II_3_45_global_sections_affine_variety.tex`, lines 1-61: whole-component context; header locates printed pages 237-238.
- `sources/english/components/044_II_3_46_affine_cohomology_coherent_sheaf.tex`, lines 1-54: whole-component context; header locates printed pages 238-239.

Reader page accounts (wording retained):

- 2026-11-28 04:37:34 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 42.

Confirmed the gluing continuation, both corollaries and the start of affine acyclicity in all layers. No French-layer difference. Enlargements confirm primes, exponents and labelled short arrows. English missing paragraph and continuing conjunction repaired; three earlier intermediate formula/prose joins amended by the recorded later repairs.

Explicitly listed reviewed rows: 851, 852, 853, 854, 855, 856, 857, 858, 859, 860, 861, 862, 863, 864, 865, 866, 867, 868, 869, 870, 871, 872, 873, 874, 875, 876, 877, 878, 879, 880, 881, 882, 883, 884, 885, 886, 887, 888, 889, 890, 891, 892, 893, 894, 895, 896, 897, 898, 899, 900, 2063, 2064, 2065, 2066, 2067, 2068, 2069, 2070, 2071, 2072, 2074, 2075, 2076, 2077, 2078, 2660, 2661, 2662, 2663, 2664, 2665, 2666, 2667, 2668, 2669, 2670, 2671, 2672, 2673, 2674, 2675, 2676, 2677, 2678, 2679, 2680, 2681, 2682, 2986, 2987.

Latest row-verdict counts: amended 3; confirmed 87.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 851, 852, 853, 854, 855, 856, 857, 858, 859, 860, 861, 862, 863, 864, 865, 866, 867, 868, 869, 870, 871, 872, 873, 874, 875, 876, 877, 878, 879, 880, 881, 882, 883, 884, 885, 886, 887, 888, 889, 890, 891, 892, 893, 894, 895, 896, 897, 898, 899, 900, 2065, 2066, 2067, 2068, 2069, 2070, 2071, 2072, 2074, 2075, 2077, 2078, 2660, 2661, 2662, 2663, 2664, 2665, 2666, 2667, 2668, 2669, 2670, 2671, 2672, 2673, 2674, 2675, 2676, 2677, 2678, 2679, 2680, 2681, 2682, 2986, 2987: **confirmed**. 2026-11-28 04:37:34 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers, all rows, and enlarged gluing/mapping/cohomology details inspected. French layers coincide. The primes on both s_i/s_j, n+m exponent, centered product dots (and absent dot before final s_0), Gothic A/B/C/J/R/F, alpha/beta labels on short arrows, q+1 and all centered multiple-index dots agree. Module of finite type names the same stalk module with the same finite generating family, preserving its identity and scalar multiplication. The English missing paragraph and conjunction were restored with explicit rows.

Exact event references: FAC-20261128-R851 at SECOND_READING.jsonl line 1425; FAC-20261128-R852 at SECOND_READING.jsonl line 1426; FAC-20261128-R853 at SECOND_READING.jsonl line 1427; FAC-20261128-R854 at SECOND_READING.jsonl line 1428; FAC-20261128-R855 at SECOND_READING.jsonl line 1429; FAC-20261128-R856 at SECOND_READING.jsonl line 1430; FAC-20261128-R857 at SECOND_READING.jsonl line 1431; FAC-20261128-R858 at SECOND_READING.jsonl line 1432; FAC-20261128-R859 at SECOND_READING.jsonl line 1433; FAC-20261128-R860 at SECOND_READING.jsonl line 1434; FAC-20261128-R861 at SECOND_READING.jsonl line 1435; FAC-20261128-R862 at SECOND_READING.jsonl line 1436; FAC-20261128-R863 at SECOND_READING.jsonl line 1437; FAC-20261128-R864 at SECOND_READING.jsonl line 1438; FAC-20261128-R865 at SECOND_READING.jsonl line 1439; FAC-20261128-R866 at SECOND_READING.jsonl line 1440; FAC-20261128-R867 at SECOND_READING.jsonl line 1441; FAC-20261128-R868 at SECOND_READING.jsonl line 1442; FAC-20261128-R869 at SECOND_READING.jsonl line 1443; FAC-20261128-R870 at SECOND_READING.jsonl line 1444; FAC-20261128-R871 at SECOND_READING.jsonl line 1445; FAC-20261128-R872 at SECOND_READING.jsonl line 1446; FAC-20261128-R873 at SECOND_READING.jsonl line 1447; FAC-20261128-R874 at SECOND_READING.jsonl line 1448; FAC-20261128-R875 at SECOND_READING.jsonl line 1449; FAC-20261128-R876 at SECOND_READING.jsonl line 1450; FAC-20261128-R877 at SECOND_READING.jsonl line 1451; FAC-20261128-R878 at SECOND_READING.jsonl line 1452; FAC-20261128-R879 at SECOND_READING.jsonl line 1453; FAC-20261128-R880 at SECOND_READING.jsonl line 1454; FAC-20261128-R881 at SECOND_READING.jsonl line 1455; FAC-20261128-R882 at SECOND_READING.jsonl line 1456; FAC-20261128-R883 at SECOND_READING.jsonl line 1457; FAC-20261128-R884 at SECOND_READING.jsonl line 1458; FAC-20261128-R885 at SECOND_READING.jsonl line 1459; FAC-20261128-R886 at SECOND_READING.jsonl line 1460; FAC-20261128-R887 at SECOND_READING.jsonl line 1461; FAC-20261128-R888 at SECOND_READING.jsonl line 1462; FAC-20261128-R889 at SECOND_READING.jsonl line 1463; FAC-20261128-R890 at SECOND_READING.jsonl line 1464; FAC-20261128-R891 at SECOND_READING.jsonl line 1465; FAC-20261128-R892 at SECOND_READING.jsonl line 1466; FAC-20261128-R893 at SECOND_READING.jsonl line 1467; FAC-20261128-R894 at SECOND_READING.jsonl line 1468; FAC-20261128-R895 at SECOND_READING.jsonl line 1469; FAC-20261128-R896 at SECOND_READING.jsonl line 1470; FAC-20261128-R897 at SECOND_READING.jsonl line 1471; FAC-20261128-R898 at SECOND_READING.jsonl line 1472; FAC-20261128-R899 at SECOND_READING.jsonl line 1473; FAC-20261128-R900 at SECOND_READING.jsonl line 1474; FAC-20261128-R2065 at SECOND_READING.jsonl line 1475; FAC-20261128-R2066 at SECOND_READING.jsonl line 1476; FAC-20261128-R2067 at SECOND_READING.jsonl line 1477; FAC-20261128-R2068 at SECOND_READING.jsonl line 1478; FAC-20261128-R2069 at SECOND_READING.jsonl line 1479; FAC-20261128-R2070 at SECOND_READING.jsonl line 1480; FAC-20261128-R2071 at SECOND_READING.jsonl line 1481; FAC-20261128-R2072 at SECOND_READING.jsonl line 1482; FAC-20261128-R2074 at SECOND_READING.jsonl line 1483; FAC-20261128-R2075 at SECOND_READING.jsonl line 1484; FAC-20261128-R2077 at SECOND_READING.jsonl line 1485; FAC-20261128-R2078 at SECOND_READING.jsonl line 1486; FAC-20261128-R2660 at SECOND_READING.jsonl line 1487; FAC-20261128-R2661 at SECOND_READING.jsonl line 1488; FAC-20261128-R2662 at SECOND_READING.jsonl line 1489; FAC-20261128-R2663 at SECOND_READING.jsonl line 1490; FAC-20261128-R2664 at SECOND_READING.jsonl line 1491; FAC-20261128-R2665 at SECOND_READING.jsonl line 1492; FAC-20261128-R2666 at SECOND_READING.jsonl line 1493; FAC-20261128-R2667 at SECOND_READING.jsonl line 1494; FAC-20261128-R2668 at SECOND_READING.jsonl line 1495; FAC-20261128-R2669 at SECOND_READING.jsonl line 1496; FAC-20261128-R2670 at SECOND_READING.jsonl line 1497; FAC-20261128-R2671 at SECOND_READING.jsonl line 1498; FAC-20261128-R2672 at SECOND_READING.jsonl line 1499; FAC-20261128-R2673 at SECOND_READING.jsonl line 1500; FAC-20261128-R2674 at SECOND_READING.jsonl line 1501; FAC-20261128-R2675 at SECOND_READING.jsonl line 1502; FAC-20261128-R2676 at SECOND_READING.jsonl line 1503; FAC-20261128-R2677 at SECOND_READING.jsonl line 1504; FAC-20261128-R2678 at SECOND_READING.jsonl line 1505; FAC-20261128-R2679 at SECOND_READING.jsonl line 1506; FAC-20261128-R2680 at SECOND_READING.jsonl line 1507; FAC-20261128-R2681 at SECOND_READING.jsonl line 1508; FAC-20261128-R2682 at SECOND_READING.jsonl line 1509; FAC-20261128-R2986 at SECOND_READING.jsonl line 1510; FAC-20261128-R2987 at SECOND_READING.jsonl line 1511.

Image locators supplied by the reader: `work/images_20261128/p238_band1.png`; `work/images_20261128/p238_band2.png`; `work/images_20261128/p238_band3.png`.

- Rows 2063, 2064, 2076: **amended**. 2026-11-28 04:37:34 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

These intermediate inline conversions placed prose domain/degree qualifiers inside math mode with added spacing. Their repairs 2660, 2661 and 2675 restore the qualifiers to prose and match the scan.

Exact event references: FAC-20261128-R2063 at SECOND_READING.jsonl line 1512; FAC-20261128-R2064 at SECOND_READING.jsonl line 1513; FAC-20261128-R2076 at SECOND_READING.jsonl line 1514.

Image locators supplied by the reader: `work/images_20261128/p238_band1.png`; `work/images_20261128/p238_band2.png`; `work/images_20261128/p238_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-238 END -->

### Printed page 239

- Scan: PDF page 44, scan idx 43; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1531-1559; `sources/french-corrected/fac_body.tex`, lines 1531-1559.
- English comparison: components/044_II_3_46_affine_cohomology_coherent_sheaf.tex lines 45–79 and 045_II_3_47_affine_open_coverings.tex lines 1–52 (through the opening of Theorem 5).
- Visual reading: Full 400-dpi image and all three overlapping enlarged bands read. General-case extension by zero, Corollaries 1–2, Proposition 8, Theorem 4 and opening Theorem 5 compared sentence by sentence. Restored Gothic A/B/C in Corollary 2 and matching English F/A/B/C. The refinement covering is Gothic B, retained. Checked all three i∈I signs, every q>0, n≥0, tuple subscript and alpha superscript. Standalone no. 47 heading and continuation after the displayed cohomology equality agree with print.
- Existing corrected-French entries: No original-misprint entry. FAC-FR-T0025 confirmed at all three membership signs in Proposition 8 and Theorems 4–5.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'English/reading': 19}
- Completed: 2026-11-18 13:42:29 UTC.

<!-- FAC-CONTINUATION-PAGE-239 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1531-1559: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1531-1559: current printed-page marker block.
- `sources/english/components/044_II_3_46_affine_cohomology_coherent_sheaf.tex`, lines 1-54: whole-component context; header locates printed pages 238-239.
- `sources/english/components/045_II_3_47_affine_open_coverings.tex`, lines 1-83: whole-component context; header locates printed pages 239-240.

Reader page accounts (wording retained):

- 2026-11-28 04:38:05 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 43.

Verified the ambient-space reduction, both affine corollaries, Proposition 8 and Theorem 4 plus the opening of Theorem 5. French layers coincide; all three layers and all prior rows agree after the existing qualifier repairs. Enlarged the Gothic covering letter, multiple indices, sigma map and double-bar inequality. No new source change.

Explicitly listed reviewed rows: 901, 902, 903, 904, 905, 906, 907, 908, 909, 910, 911, 912, 913, 914, 915, 916, 917, 918, 919, 920, 921, 2079, 2080, 2081, 2082, 2083, 2683, 2684, 2685, 2686, 2687, 2688, 2689, 2690, 2691, 2692, 2693, 2694, 2695, 2696, 2699.

Latest row-verdict counts: amended 2; confirmed 39.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 901, 902, 903, 904, 905, 906, 907, 908, 909, 910, 911, 912, 913, 914, 915, 916, 917, 918, 919, 920, 921, 2080, 2082, 2083, 2683, 2684, 2685, 2686, 2687, 2688, 2689, 2690, 2691, 2692, 2693, 2694, 2695, 2696, 2699: **confirmed**. 2026-11-28 04:38:05 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers compared with all bands and 3x cover/map details. The French layers coincide. Gothic B is visible in this particular family of coverings; the primed ambient U and F, alpha superscripts, tuple indices ending in p and q, short arrows, formula comma and double-bar greater-or-equal sign are all confirmed. English paragraphs preserve the meaning, qualifiers, references and formulas. The preamble inequality alias supplies the double-bar glyph. No new source difference.

Exact event references: FAC-20261128-R901 at SECOND_READING.jsonl line 1515; FAC-20261128-R902 at SECOND_READING.jsonl line 1516; FAC-20261128-R903 at SECOND_READING.jsonl line 1517; FAC-20261128-R904 at SECOND_READING.jsonl line 1518; FAC-20261128-R905 at SECOND_READING.jsonl line 1519; FAC-20261128-R906 at SECOND_READING.jsonl line 1520; FAC-20261128-R907 at SECOND_READING.jsonl line 1521; FAC-20261128-R908 at SECOND_READING.jsonl line 1522; FAC-20261128-R909 at SECOND_READING.jsonl line 1523; FAC-20261128-R910 at SECOND_READING.jsonl line 1524; FAC-20261128-R911 at SECOND_READING.jsonl line 1525; FAC-20261128-R912 at SECOND_READING.jsonl line 1526; FAC-20261128-R913 at SECOND_READING.jsonl line 1527; FAC-20261128-R914 at SECOND_READING.jsonl line 1528; FAC-20261128-R915 at SECOND_READING.jsonl line 1529; FAC-20261128-R916 at SECOND_READING.jsonl line 1530; FAC-20261128-R917 at SECOND_READING.jsonl line 1531; FAC-20261128-R918 at SECOND_READING.jsonl line 1532; FAC-20261128-R919 at SECOND_READING.jsonl line 1533; FAC-20261128-R920 at SECOND_READING.jsonl line 1534; FAC-20261128-R921 at SECOND_READING.jsonl line 1535; FAC-20261128-R2080 at SECOND_READING.jsonl line 1536; FAC-20261128-R2082 at SECOND_READING.jsonl line 1537; FAC-20261128-R2083 at SECOND_READING.jsonl line 1538; FAC-20261128-R2683 at SECOND_READING.jsonl line 1539; FAC-20261128-R2684 at SECOND_READING.jsonl line 1540; FAC-20261128-R2685 at SECOND_READING.jsonl line 1541; FAC-20261128-R2686 at SECOND_READING.jsonl line 1542; FAC-20261128-R2687 at SECOND_READING.jsonl line 1543; FAC-20261128-R2688 at SECOND_READING.jsonl line 1544; FAC-20261128-R2689 at SECOND_READING.jsonl line 1545; FAC-20261128-R2690 at SECOND_READING.jsonl line 1546; FAC-20261128-R2691 at SECOND_READING.jsonl line 1547; FAC-20261128-R2692 at SECOND_READING.jsonl line 1548; FAC-20261128-R2693 at SECOND_READING.jsonl line 1549; FAC-20261128-R2694 at SECOND_READING.jsonl line 1550; FAC-20261128-R2695 at SECOND_READING.jsonl line 1551; FAC-20261128-R2696 at SECOND_READING.jsonl line 1552; FAC-20261128-R2699 at SECOND_READING.jsonl line 1553.

Image locators supplied by the reader: `work/images_20261128/p239_band1.png`; `work/images_20261128/p239_band2.png`; `work/images_20261128/p239_band3.png`.

- Rows 2079, 2081: **amended**. 2026-11-28 04:38:05 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Their inline placement was correct, but the intermediate added parentheses/math-mode degree prose do not match the printed qualifier. Rows 2683 and 2684 repair them and are confirmed by the first band.

Exact event references: FAC-20261128-R2079 at SECOND_READING.jsonl line 1554; FAC-20261128-R2081 at SECOND_READING.jsonl line 1555.

Image locators supplied by the reader: `work/images_20261128/p239_band1.png`; `work/images_20261128/p239_band2.png`; `work/images_20261128/p239_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-239 END -->

### Printed page 240

- Scan: PDF page 45, scan idx 44; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1560-1596; `sources/french-corrected/fac_body.tex`, lines 1560-1596.
- English comparison: components/045_II_3_47_affine_open_coverings.tex lines 53–83; 046_II_4_48_sheaf_associated_to_module.tex lines 1–61.
- Visual reading: Full 400-dpi image and all enlarged bands read. Theorem 5 continuation, its two corollaries, section heading, coordinate algebra and character description, construction of A(M), and Proposition 1 through the localization reduction compared. Restored Gothic A/B/C; retained round O, M primes, q+1 and H_0^q. Centered section heading and aligned its English finite-type terminology with the supplied glossary. The no.48 heading already runs into its paragraph, and the tensor display continues into est exacte without a paragraph break.
- Existing corrected-French entries: FAC-FR-T0026 confirmed: x∈V and f∈A; no original-misprint entry.
- New changes: {'as-printed/reading': 7, 'corrected/reading': 7, 'English/reading': 20, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/translation': 1}
- Completed: 2026-11-18 13:43:11 UTC.

<!-- FAC-CONTINUATION-PAGE-240 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1560-1596: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1560-1596: current printed-page marker block.
- `sources/english/components/045_II_3_47_affine_open_coverings.tex`, lines 1-83: whole-component context; header locates printed pages 239-240.
- `sources/english/components/046_II_4_48_sheaf_associated_to_module.tex`, lines 1-101: whole-component context; header locates printed pages 240-241.

Reader page accounts (wording retained):

- 2026-11-28 04:38:50 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 44.

Compared the conclusion of Theorem 5 and its corollaries, section 4 heading, coordinate-ring construction and associated-sheaf functor. Both French layers coincide. Confirmed all prior verdicts, zero subscripts, tensor indices, primes and displayed/inline placement with enlarged details. English meaning and formulas agree; no new source change.

Explicitly listed reviewed rows: 922, 923, 924, 925, 926, 927, 928, 929, 930, 931, 932, 933, 934, 935, 936, 937, 938, 939, 940, 941, 942, 943, 944, 945, 946, 947, 948, 949, 950, 951, 952, 953, 954, 955, 956, 957, 958, 2084, 2085, 2697, 2698, 2700, 2701, 2702, 2703, 2704, 2705, 2706.

Latest row-verdict counts: confirmed 48.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 922, 923, 924, 925, 926, 927, 928, 929, 930, 931, 932, 933, 934, 935, 936, 937, 938, 939, 940, 941, 942, 943, 944, 945, 946, 947, 948, 949, 950, 951, 952, 953, 954, 955, 956, 957, 958, 2084, 2085, 2697, 2698, 2700, 2701, 2702, 2703, 2704, 2705, 2706: **confirmed**. 2026-11-28 04:38:50 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers and every earlier row compared with complete bands and enlarged H-zero, tensor morphism and stalk sequence. French layers coincide. Confirmed the subscript zero and degree q, double-bar inequality, primes/double primes, Gothic A/B/C and calligraphic O, tensor base A and short arrows. The functor is named A(M) in prose without an assignment-arrow formula; the morphism on pure tensors is 1 tensor phi and unchanged. The centered French section heading and absent terminal punctuation after the exact sequence match the image. Modules of finite type preserves the same finite generating map and module by identity.

Exact event references: FAC-20261128-R922 at SECOND_READING.jsonl line 1556; FAC-20261128-R923 at SECOND_READING.jsonl line 1557; FAC-20261128-R924 at SECOND_READING.jsonl line 1558; FAC-20261128-R925 at SECOND_READING.jsonl line 1559; FAC-20261128-R926 at SECOND_READING.jsonl line 1560; FAC-20261128-R927 at SECOND_READING.jsonl line 1561; FAC-20261128-R928 at SECOND_READING.jsonl line 1562; FAC-20261128-R929 at SECOND_READING.jsonl line 1563; FAC-20261128-R930 at SECOND_READING.jsonl line 1564; FAC-20261128-R931 at SECOND_READING.jsonl line 1565; FAC-20261128-R932 at SECOND_READING.jsonl line 1566; FAC-20261128-R933 at SECOND_READING.jsonl line 1567; FAC-20261128-R934 at SECOND_READING.jsonl line 1568; FAC-20261128-R935 at SECOND_READING.jsonl line 1569; FAC-20261128-R936 at SECOND_READING.jsonl line 1570; FAC-20261128-R937 at SECOND_READING.jsonl line 1571; FAC-20261128-R938 at SECOND_READING.jsonl line 1572; FAC-20261128-R939 at SECOND_READING.jsonl line 1573; FAC-20261128-R940 at SECOND_READING.jsonl line 1574; FAC-20261128-R941 at SECOND_READING.jsonl line 1575; FAC-20261128-R942 at SECOND_READING.jsonl line 1576; FAC-20261128-R943 at SECOND_READING.jsonl line 1577; FAC-20261128-R944 at SECOND_READING.jsonl line 1578; FAC-20261128-R945 at SECOND_READING.jsonl line 1579; FAC-20261128-R946 at SECOND_READING.jsonl line 1580; FAC-20261128-R947 at SECOND_READING.jsonl line 1581; FAC-20261128-R948 at SECOND_READING.jsonl line 1582; FAC-20261128-R949 at SECOND_READING.jsonl line 1583; FAC-20261128-R950 at SECOND_READING.jsonl line 1584; FAC-20261128-R951 at SECOND_READING.jsonl line 1585; FAC-20261128-R952 at SECOND_READING.jsonl line 1586; FAC-20261128-R953 at SECOND_READING.jsonl line 1587; FAC-20261128-R954 at SECOND_READING.jsonl line 1588; FAC-20261128-R955 at SECOND_READING.jsonl line 1589; FAC-20261128-R956 at SECOND_READING.jsonl line 1590; FAC-20261128-R957 at SECOND_READING.jsonl line 1591; FAC-20261128-R958 at SECOND_READING.jsonl line 1592; FAC-20261128-R2084 at SECOND_READING.jsonl line 1593; FAC-20261128-R2085 at SECOND_READING.jsonl line 1594; FAC-20261128-R2697 at SECOND_READING.jsonl line 1595; FAC-20261128-R2698 at SECOND_READING.jsonl line 1596; FAC-20261128-R2700 at SECOND_READING.jsonl line 1597; FAC-20261128-R2701 at SECOND_READING.jsonl line 1598; FAC-20261128-R2702 at SECOND_READING.jsonl line 1599; FAC-20261128-R2703 at SECOND_READING.jsonl line 1600; FAC-20261128-R2704 at SECOND_READING.jsonl line 1601; FAC-20261128-R2705 at SECOND_READING.jsonl line 1602; FAC-20261128-R2706 at SECOND_READING.jsonl line 1603.

Image locators supplied by the reader: `work/images_20261128/p240_band1.png`; `work/images_20261128/p240_band2.png`; `work/images_20261128/p240_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-240 END -->

### Printed page 241

- Scan: PDF page 46, scan idx 45; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1597-1639; `sources/french-corrected/fac_body.tex`, lines 1597-1639.
- English comparison: components/046_II_4_48_sheaf_associated_to_module.tex lines 63–113 and 047_II_4_49_module_associated_to_sheaf.tex lines 1–56.
- Visual reading: Full image and three enlarged bands read, including all fraction primes, tensor subscripts, signs and formula continuations. Gothic A/F/G/H restored with the plain-F exception adjudicated explicitly. The stray running header in body source is now a comment. Module-of-finite-type terminology aligned with the glossary; explicit in M restored in the annihilator phrase. Run-in no.49 heading retained.
- Existing corrected-French entries: No prior C-entry. FAC-FR-T0027 rejected as a transcription repair: scan clearly has plain italic F in the coherence clause. Diplomatic restored; corrected Gothic F justified as AUD-M241-F.
- New changes: {'as-printed/reading': 15, 'corrected/reading': 14, 'corrected/misprint of the original': 1, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 25, 'English/translation': 6}
- Completed: 2026-11-18 13:44:24 UTC.

<!-- FAC-CONTINUATION-PAGE-241 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1597-1637: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1597-1637: current printed-page marker block.
- `sources/english/components/046_II_4_48_sheaf_associated_to_module.tex`, lines 1-101: whole-component context; header locates printed pages 240-241.
- `sources/english/components/047_II_4_49_module_associated_to_sheaf.tex`, lines 1-90: whole-component context; header locates printed pages 241-242.

Reader page accounts (wording retained):

- 2026-11-28 04:39:28 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 45.

Confirmed the original plain-F font slip and its corrected sheaf identity, the localization lemma, associated-sheaf propositions and start of the canonical correspondence. Enlarged primes and tensor maps. Applied the revised lowercase noetherian term in English; all other earlier rows confirmed.

Explicitly listed reviewed rows: 959, 960, 961, 962, 963, 964, 965, 966, 967, 968, 969, 970, 971, 972, 973, 974, 975, 976, 977, 978, 979, 980, 981, 982, 983, 984, 985, 986, 987, 988, 989, 990, 991, 992, 993, 994, 995, 996, 997, 998, 999, 1000, 1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021, 2086, 2087, 2088, 2089, 2090, 2091, 2092, 2093, 2707, 2708, 2709, 2710, 2711, 2712, 2713, 2714, 2715, 2988.

Latest row-verdict counts: confirmed 81.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 959, 960, 961, 962, 963, 964, 965, 966, 967, 968, 969, 970, 971, 972, 973, 974, 975, 976, 977, 978, 979, 980, 981, 982, 983, 984, 985, 986, 987, 988, 989, 990, 991, 992, 993, 994, 995, 996, 997, 998, 999, 1000, 1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021, 2086, 2087, 2088, 2089, 2090, 2091, 2092, 2093, 2707, 2708, 2709, 2710, 2711, 2712, 2713, 2714, 2715, 2988: **confirmed**. 2026-11-28 04:39:28 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All rows and layers compared with all page bands plus 3x fraction, plain-F and alpha details. The plain italic F in the final coherence clause is visible; it denotes the same preceding sheaf by its identity stalks and global-section quotient A^p to Gamma(F), so corrected Gothic F is justified. Confirmed double primes on fractions/modules, tensor subscripts, ordinary arrows including the element map, exact displays, and alpha(m)(x)=1 tensor m. The historical running head is a running head, not an author-body heading. Finite-type wording names identical modules and finite generating maps. Revised noetherian capitalization applied explicitly.

Exact event references: FAC-20261128-R959 at SECOND_READING.jsonl line 1604; FAC-20261128-R960 at SECOND_READING.jsonl line 1605; FAC-20261128-R961 at SECOND_READING.jsonl line 1606; FAC-20261128-R962 at SECOND_READING.jsonl line 1607; FAC-20261128-R963 at SECOND_READING.jsonl line 1608; FAC-20261128-R964 at SECOND_READING.jsonl line 1609; FAC-20261128-R965 at SECOND_READING.jsonl line 1610; FAC-20261128-R966 at SECOND_READING.jsonl line 1611; FAC-20261128-R967 at SECOND_READING.jsonl line 1612; FAC-20261128-R968 at SECOND_READING.jsonl line 1613; FAC-20261128-R969 at SECOND_READING.jsonl line 1614; FAC-20261128-R970 at SECOND_READING.jsonl line 1615; FAC-20261128-R971 at SECOND_READING.jsonl line 1616; FAC-20261128-R972 at SECOND_READING.jsonl line 1617; FAC-20261128-R973 at SECOND_READING.jsonl line 1618; FAC-20261128-R974 at SECOND_READING.jsonl line 1619; FAC-20261128-R975 at SECOND_READING.jsonl line 1620; FAC-20261128-R976 at SECOND_READING.jsonl line 1621; FAC-20261128-R977 at SECOND_READING.jsonl line 1622; FAC-20261128-R978 at SECOND_READING.jsonl line 1623; FAC-20261128-R979 at SECOND_READING.jsonl line 1624; FAC-20261128-R980 at SECOND_READING.jsonl line 1625; FAC-20261128-R981 at SECOND_READING.jsonl line 1626; FAC-20261128-R982 at SECOND_READING.jsonl line 1627; FAC-20261128-R983 at SECOND_READING.jsonl line 1628; FAC-20261128-R984 at SECOND_READING.jsonl line 1629; FAC-20261128-R985 at SECOND_READING.jsonl line 1630; FAC-20261128-R986 at SECOND_READING.jsonl line 1631; FAC-20261128-R987 at SECOND_READING.jsonl line 1632; FAC-20261128-R988 at SECOND_READING.jsonl line 1633; FAC-20261128-R989 at SECOND_READING.jsonl line 1634; FAC-20261128-R990 at SECOND_READING.jsonl line 1635; FAC-20261128-R991 at SECOND_READING.jsonl line 1636; FAC-20261128-R992 at SECOND_READING.jsonl line 1637; FAC-20261128-R993 at SECOND_READING.jsonl line 1638; FAC-20261128-R994 at SECOND_READING.jsonl line 1639; FAC-20261128-R995 at SECOND_READING.jsonl line 1640; FAC-20261128-R996 at SECOND_READING.jsonl line 1641; FAC-20261128-R997 at SECOND_READING.jsonl line 1642; FAC-20261128-R998 at SECOND_READING.jsonl line 1643; FAC-20261128-R999 at SECOND_READING.jsonl line 1644; FAC-20261128-R1000 at SECOND_READING.jsonl line 1645; FAC-20261128-R1001 at SECOND_READING.jsonl line 1646; FAC-20261128-R1002 at SECOND_READING.jsonl line 1647; FAC-20261128-R1003 at SECOND_READING.jsonl line 1648; FAC-20261128-R1004 at SECOND_READING.jsonl line 1649; FAC-20261128-R1005 at SECOND_READING.jsonl line 1650; FAC-20261128-R1006 at SECOND_READING.jsonl line 1651; FAC-20261128-R1007 at SECOND_READING.jsonl line 1652; FAC-20261128-R1008 at SECOND_READING.jsonl line 1653; FAC-20261128-R1009 at SECOND_READING.jsonl line 1654; FAC-20261128-R1010 at SECOND_READING.jsonl line 1655; FAC-20261128-R1011 at SECOND_READING.jsonl line 1656; FAC-20261128-R1012 at SECOND_READING.jsonl line 1657; FAC-20261128-R1013 at SECOND_READING.jsonl line 1658; FAC-20261128-R1014 at SECOND_READING.jsonl line 1659; FAC-20261128-R1015 at SECOND_READING.jsonl line 1660; FAC-20261128-R1016 at SECOND_READING.jsonl line 1661; FAC-20261128-R1017 at SECOND_READING.jsonl line 1662; FAC-20261128-R1018 at SECOND_READING.jsonl line 1663; FAC-20261128-R1019 at SECOND_READING.jsonl line 1664; FAC-20261128-R1020 at SECOND_READING.jsonl line 1665; FAC-20261128-R1021 at SECOND_READING.jsonl line 1666; FAC-20261128-R2086 at SECOND_READING.jsonl line 1667; FAC-20261128-R2087 at SECOND_READING.jsonl line 1668; FAC-20261128-R2088 at SECOND_READING.jsonl line 1669; FAC-20261128-R2089 at SECOND_READING.jsonl line 1670; FAC-20261128-R2090 at SECOND_READING.jsonl line 1671; FAC-20261128-R2091 at SECOND_READING.jsonl line 1672; FAC-20261128-R2092 at SECOND_READING.jsonl line 1673; FAC-20261128-R2093 at SECOND_READING.jsonl line 1674; FAC-20261128-R2707 at SECOND_READING.jsonl line 1675; FAC-20261128-R2708 at SECOND_READING.jsonl line 1676; FAC-20261128-R2709 at SECOND_READING.jsonl line 1677; FAC-20261128-R2710 at SECOND_READING.jsonl line 1678; FAC-20261128-R2711 at SECOND_READING.jsonl line 1679; FAC-20261128-R2712 at SECOND_READING.jsonl line 1680; FAC-20261128-R2713 at SECOND_READING.jsonl line 1681; FAC-20261128-R2714 at SECOND_READING.jsonl line 1682; FAC-20261128-R2715 at SECOND_READING.jsonl line 1683; FAC-20261128-R2988 at SECOND_READING.jsonl line 1684.

Image locators supplied by the reader: `work/images_20261128/p241_band1.png`; `work/images_20261128/p241_band2.png`; `work/images_20261128/p241_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-038: diplomatic lines 1629-1629; corrected lines 1629-1629; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", "\\mathfrak{"], ["", "}"]]
```

<!-- FAC-CONTINUATION-PAGE-241 END -->

### Printed page 242

- Scan: PDF page 47, scan idx 46; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1638-1696; `sources/french-corrected/fac_body.tex`, lines 1638-1696.
- English comparison: components/047_II_4_49_module_associated_to_sheaf.tex lines 57–113; 048_II_4_50_projective_modules_vector_fiber_spaces.tex lines 1–55.
- Visual reading: Full image and all enlarged bands read. Checked the 8-node/10-arrow diagram including the fourth alpha arrow at zero, all L^0/L^1 exponents, beta_x, tensor bases, projective-dimension subscript placement and 6.1-prime reference. Restored Gothic A/F and the corresponding English formula. Joined the page-boundary sentence and moved the exact running-head author name into a comment. Matched module-of-finite-type and bundle terminology. The three corollary clauses and connectedness assumption are retained.
- Existing corrected-French entries: No prior correction or transcription-repair entry.
- New changes: {'as-printed/reading': 17, 'corrected/reading': 17, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 25, 'English/translation': 5}
- Completed: 2026-11-18 13:45:35 UTC.

<!-- FAC-CONTINUATION-PAGE-242 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1638-1696: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1638-1696: current printed-page marker block.
- `sources/english/components/047_II_4_49_module_associated_to_sheaf.tex`, lines 1-90: whole-component context; header locates printed pages 241-242.
- `sources/english/components/048_II_4_50_projective_modules_vector_fiber_spaces.tex`, lines 1-70: whole-component context; header locates printed pages 242-243.

Reader page accounts (wording retained):

- 2026-11-28 04:41:40 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 46.

All earlier rows confirmed. Enlarged diagram, beta tensor map and printed Sup dim placement; French layers coincide. Projective-module corollary read in all layers, with revised direct-factor and neighborhood terms checked by explicit identical data.

Explicitly listed reviewed rows: 1022, 1023, 1024, 1025, 1026, 1027, 1028, 1029, 1030, 1031, 1032, 1033, 1034, 1035, 1036, 1037, 1038, 1039, 1040, 1041, 1042, 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1051, 1052, 1053, 1054, 1055, 1056, 1057, 1058, 1059, 1060, 1061, 1062, 1063, 1064, 1065, 1066, 1067, 1068, 1069, 1070, 1071, 1072, 1073, 1074, 1075, 1076, 1077, 1078, 1079, 1080, 1081, 1082, 1083, 1084, 1085, 1086, 1087, 1896, 1897, 2094, 2095, 2096, 2097, 2098, 2099, 2716, 2717, 2718, 2719, 2720, 2721, 2722.

Latest row-verdict counts: confirmed 81.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1022, 1023, 1024, 1025, 1026, 1027, 1028, 1029, 1030, 1031, 1032, 1033, 1034, 1035, 1036, 1037, 1038, 1039, 1040, 1041, 1042, 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1051, 1052, 1053, 1054, 1055, 1056, 1057, 1058, 1059, 1060, 1061, 1062, 1063, 1064, 1065, 1066, 1067, 1068, 1069, 1070, 1071, 1072, 1073, 1074, 1075, 1076, 1077, 1078, 1079, 1080, 1081, 1082, 1083, 1084, 1085, 1086, 1087, 1896, 1897, 2094, 2095, 2096, 2097, 2098, 2099, 2716, 2717, 2718, 2719, 2720, 2721, 2722: **confirmed**. 2026-11-28 04:41:40 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers read against every band; diagram, dimension formula and beta enlarged threefold. The diagram has four alpha-labelled downward arrows, including zero to zero. Tensor subscripts and beta maps agree. Printed Sup dim has x in V attached to dim and is retained without redistribution. Direct-factor terminology denotes the same splitting: l maps to (p(l),l-i(p(l))), inverse (m,n) maps to i(m)+n. Neighborhood names the identical open sets and restrictions. Finite-type modules and bundles retain identical generating maps, total spaces, charts and transition maps. Running head remains outside the body.

Exact event references: FAC-20261128-R1022 at SECOND_READING.jsonl line 1685; FAC-20261128-R1023 at SECOND_READING.jsonl line 1686; FAC-20261128-R1024 at SECOND_READING.jsonl line 1687; FAC-20261128-R1025 at SECOND_READING.jsonl line 1688; FAC-20261128-R1026 at SECOND_READING.jsonl line 1689; FAC-20261128-R1027 at SECOND_READING.jsonl line 1690; FAC-20261128-R1028 at SECOND_READING.jsonl line 1691; FAC-20261128-R1029 at SECOND_READING.jsonl line 1692; FAC-20261128-R1030 at SECOND_READING.jsonl line 1693; FAC-20261128-R1031 at SECOND_READING.jsonl line 1694; FAC-20261128-R1032 at SECOND_READING.jsonl line 1695; FAC-20261128-R1033 at SECOND_READING.jsonl line 1696; FAC-20261128-R1034 at SECOND_READING.jsonl line 1697; FAC-20261128-R1035 at SECOND_READING.jsonl line 1698; FAC-20261128-R1036 at SECOND_READING.jsonl line 1699; FAC-20261128-R1037 at SECOND_READING.jsonl line 1700; FAC-20261128-R1038 at SECOND_READING.jsonl line 1701; FAC-20261128-R1039 at SECOND_READING.jsonl line 1702; FAC-20261128-R1040 at SECOND_READING.jsonl line 1703; FAC-20261128-R1041 at SECOND_READING.jsonl line 1704; FAC-20261128-R1042 at SECOND_READING.jsonl line 1705; FAC-20261128-R1043 at SECOND_READING.jsonl line 1706; FAC-20261128-R1044 at SECOND_READING.jsonl line 1707; FAC-20261128-R1045 at SECOND_READING.jsonl line 1708; FAC-20261128-R1046 at SECOND_READING.jsonl line 1709; FAC-20261128-R1047 at SECOND_READING.jsonl line 1710; FAC-20261128-R1048 at SECOND_READING.jsonl line 1711; FAC-20261128-R1049 at SECOND_READING.jsonl line 1712; FAC-20261128-R1050 at SECOND_READING.jsonl line 1713; FAC-20261128-R1051 at SECOND_READING.jsonl line 1714; FAC-20261128-R1052 at SECOND_READING.jsonl line 1715; FAC-20261128-R1053 at SECOND_READING.jsonl line 1716; FAC-20261128-R1054 at SECOND_READING.jsonl line 1717; FAC-20261128-R1055 at SECOND_READING.jsonl line 1718; FAC-20261128-R1056 at SECOND_READING.jsonl line 1719; FAC-20261128-R1057 at SECOND_READING.jsonl line 1720; FAC-20261128-R1058 at SECOND_READING.jsonl line 1721; FAC-20261128-R1059 at SECOND_READING.jsonl line 1722; FAC-20261128-R1060 at SECOND_READING.jsonl line 1723; FAC-20261128-R1061 at SECOND_READING.jsonl line 1724; FAC-20261128-R1062 at SECOND_READING.jsonl line 1725; FAC-20261128-R1063 at SECOND_READING.jsonl line 1726; FAC-20261128-R1064 at SECOND_READING.jsonl line 1727; FAC-20261128-R1065 at SECOND_READING.jsonl line 1728; FAC-20261128-R1066 at SECOND_READING.jsonl line 1729; FAC-20261128-R1067 at SECOND_READING.jsonl line 1730; FAC-20261128-R1068 at SECOND_READING.jsonl line 1731; FAC-20261128-R1069 at SECOND_READING.jsonl line 1732; FAC-20261128-R1070 at SECOND_READING.jsonl line 1733; FAC-20261128-R1071 at SECOND_READING.jsonl line 1734; FAC-20261128-R1072 at SECOND_READING.jsonl line 1735; FAC-20261128-R1073 at SECOND_READING.jsonl line 1736; FAC-20261128-R1074 at SECOND_READING.jsonl line 1737; FAC-20261128-R1075 at SECOND_READING.jsonl line 1738; FAC-20261128-R1076 at SECOND_READING.jsonl line 1739; FAC-20261128-R1077 at SECOND_READING.jsonl line 1740; FAC-20261128-R1078 at SECOND_READING.jsonl line 1741; FAC-20261128-R1079 at SECOND_READING.jsonl line 1742; FAC-20261128-R1080 at SECOND_READING.jsonl line 1743; FAC-20261128-R1081 at SECOND_READING.jsonl line 1744; FAC-20261128-R1082 at SECOND_READING.jsonl line 1745; FAC-20261128-R1083 at SECOND_READING.jsonl line 1746; FAC-20261128-R1084 at SECOND_READING.jsonl line 1747; FAC-20261128-R1085 at SECOND_READING.jsonl line 1748; FAC-20261128-R1086 at SECOND_READING.jsonl line 1749; FAC-20261128-R1087 at SECOND_READING.jsonl line 1750; FAC-20261128-R1896 at SECOND_READING.jsonl line 1751; FAC-20261128-R1897 at SECOND_READING.jsonl line 1752; FAC-20261128-R2094 at SECOND_READING.jsonl line 1753; FAC-20261128-R2095 at SECOND_READING.jsonl line 1754; FAC-20261128-R2096 at SECOND_READING.jsonl line 1755; FAC-20261128-R2097 at SECOND_READING.jsonl line 1756; FAC-20261128-R2098 at SECOND_READING.jsonl line 1757; FAC-20261128-R2099 at SECOND_READING.jsonl line 1758; FAC-20261128-R2716 at SECOND_READING.jsonl line 1759; FAC-20261128-R2717 at SECOND_READING.jsonl line 1760; FAC-20261128-R2718 at SECOND_READING.jsonl line 1761; FAC-20261128-R2719 at SECOND_READING.jsonl line 1762; FAC-20261128-R2720 at SECOND_READING.jsonl line 1763; FAC-20261128-R2721 at SECOND_READING.jsonl line 1764; FAC-20261128-R2722 at SECOND_READING.jsonl line 1765.

Image locators supplied by the reader: `work/images_20261128/p242_band1.png`; `work/images_20261128/p242_band2.png`; `work/images_20261128/p242_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-242 END -->

### Printed page 243

- Scan: PDF page 48, scan idx 47; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1697-1731; `sources/french-corrected/fac_body.tex`, lines 1697-1731.
- English comparison: components/048_II_4_50_projective_modules_vector_fiber_spaces.tex lines 57–70 and 049_III_1_51_projective_space_notation.tex lines 1–75 (through homogeneous polynomials).
- Visual reading: Full image and all enlarged bands read. Restored Gothic S, centered chapter and section titles, and the two indented paragraphs after the scalar-action and coordinate displays. Verified bold P_r(K), r+1, all t_j/t_i indices, invariant-ring superscript zero, phi restriction directions, and the O_{x,X} comma. English bundle/finite-type terminology corrected without changing the historical open-question statement.
- Existing corrected-French entries: FAC-FR-C0030 confirmed: printed coincide without diaeresis, corrected coïncide. FAC-FR-T0028 confirmed: l’espace projectif is clearly printed.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'as-printed/structure': 4, 'corrected/structure': 4, 'English/reading': 1, 'English/translation': 5}
- Completed: 2026-11-18 13:46:24 UTC.

<!-- FAC-CONTINUATION-PAGE-243 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1697-1731: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1697-1731: current printed-page marker block.
- `sources/english/components/048_II_4_50_projective_modules_vector_fiber_spaces.tex`, lines 1-70: whole-component context; header locates printed pages 242-243.
- `sources/english/components/049_III_1_51_projective_space_notation.tex`, lines 1-93: whole-component context; header locates printed pages 243-244.

Reader page accounts (wording retained):

- 2026-11-28 04:42:13 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 47.

Confirmed original coincide/coïncide accent correction and every prior row; no new source changes. Coordinate quotient, restriction maps and diagram-related punctuation enlarged. Historical question retained in text; later development reserved for notes.

Explicitly listed reviewed rows: 1088, 1089, 1090, 1091, 1092, 1093, 1094, 1095, 1096, 1097, 1098, 1099, 1100, 1101, 1102, 1103, 1898, 2100, 2101, 2102, 2103, 2723, 2724, 2725, 2726, 2727, 2728, 2729, 2730, 2731, 2732.

Latest row-verdict counts: confirmed 31.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1088, 1089, 1090, 1091, 1092, 1093, 1094, 1095, 1096, 1097, 1098, 1099, 1100, 1101, 1102, 1103, 1898, 2100, 2101, 2102, 2103, 2723, 2724, 2725, 2726, 2727, 2728, 2729, 2730, 2731, 2732: **confirmed**. 2026-11-28 04:42:13 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Every band read against French and English; threefold crops show the missing first-i diaeresis in printed coincide, the exact V-over-U restriction subscripts and centered coordinate ellipses. Confirmed the minus sign removing the origin, short ordinary assignment and map arrows, inline section/restriction formulas, and centered French headings. English bundle and finite-type wording preserves the same total spaces, section functor E to Gamma(S(E)), generating maps and inverse gluing from A(M); neighborhood preserves the identical germ equivalence relation. The historical open question is translated as printed, for separate later-work notes.

Exact event references: FAC-20261128-R1088 at SECOND_READING.jsonl line 1766; FAC-20261128-R1089 at SECOND_READING.jsonl line 1767; FAC-20261128-R1090 at SECOND_READING.jsonl line 1768; FAC-20261128-R1091 at SECOND_READING.jsonl line 1769; FAC-20261128-R1092 at SECOND_READING.jsonl line 1770; FAC-20261128-R1093 at SECOND_READING.jsonl line 1771; FAC-20261128-R1094 at SECOND_READING.jsonl line 1772; FAC-20261128-R1095 at SECOND_READING.jsonl line 1773; FAC-20261128-R1096 at SECOND_READING.jsonl line 1774; FAC-20261128-R1097 at SECOND_READING.jsonl line 1775; FAC-20261128-R1098 at SECOND_READING.jsonl line 1776; FAC-20261128-R1099 at SECOND_READING.jsonl line 1777; FAC-20261128-R1100 at SECOND_READING.jsonl line 1778; FAC-20261128-R1101 at SECOND_READING.jsonl line 1779; FAC-20261128-R1102 at SECOND_READING.jsonl line 1780; FAC-20261128-R1103 at SECOND_READING.jsonl line 1781; FAC-20261128-R1898 at SECOND_READING.jsonl line 1782; FAC-20261128-R2100 at SECOND_READING.jsonl line 1783; FAC-20261128-R2101 at SECOND_READING.jsonl line 1784; FAC-20261128-R2102 at SECOND_READING.jsonl line 1785; FAC-20261128-R2103 at SECOND_READING.jsonl line 1786; FAC-20261128-R2723 at SECOND_READING.jsonl line 1787; FAC-20261128-R2724 at SECOND_READING.jsonl line 1788; FAC-20261128-R2725 at SECOND_READING.jsonl line 1789; FAC-20261128-R2726 at SECOND_READING.jsonl line 1790; FAC-20261128-R2727 at SECOND_READING.jsonl line 1791; FAC-20261128-R2728 at SECOND_READING.jsonl line 1792; FAC-20261128-R2729 at SECOND_READING.jsonl line 1793; FAC-20261128-R2730 at SECOND_READING.jsonl line 1794; FAC-20261128-R2731 at SECOND_READING.jsonl line 1795; FAC-20261128-R2732 at SECOND_READING.jsonl line 1796.

Image locators supplied by the reader: `work/images_20261128/p243_band1.png`; `work/images_20261128/p243_band2.png`; `work/images_20261128/p243_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-039: diplomatic lines 1731-1731; corrected lines 1731-1731; original C IDs: FAC-FR-C0030.
  Association: exact region bytes on the same printed page.

```json
[["i", "ï"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0030: confirmed. - Existing corrected-French entries: FAC-FR-C0030 confirmed: printed coincide without diaeresis, corrected coïncide. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 4360.

<!-- FAC-CONTINUATION-PAGE-243 END -->

### Printed page 244

- Scan: PDF page 49, scan idx 48; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1732-1763; `sources/french-corrected/fac_body.tex`, lines 1732-1763.
- English comparison: components/049_III_1_51_projective_space_notation.tex lines 75–99 (continuation of the same-degree condition); 050_III_1_52_cohomology_projective_subvarieties.tex lines 1–71.
- Visual reading: Full 400-dpi image and all enlarged bands read. Both French layers agree with the print on this page; no French edits. English F letters restored to Gothic. Verified Q(y), inverse-image exponent −1, VA_I/VA_II, the closed-diagonal chart condition, cohomology degrees n≥0/n>r/n>dim W, support condition, positive degrees, k+1 and k=−1, and the W-prime ending. Run-in no.52 heading and all theorem/corollary italics agree.
- Existing corrected-French entries: No existing correction or transcription-repair entry.
- New changes: {'English/reading': 8}
- Completed: 2026-11-18 13:47:04 UTC.

<!-- FAC-CONTINUATION-PAGE-244 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1732-1763: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1732-1763: current printed-page marker block.
- `sources/english/components/049_III_1_51_projective_space_notation.tex`, lines 1-93: whole-component context; header locates printed pages 243-244.
- `sources/english/components/050_III_1_52_cohomology_projective_subvarieties.tex`, lines 1-113: whole-component context; header locates printed pages 244-245.

Reader page accounts (wording retained):

- 2026-11-28 04:42:36 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 48.

French layers coincide. Confirmed projective-space construction and support-dimension vanishing text against the scan, including enlarged indices. Three intermediate inline-formula rows are amended by their already-recorded prose-qualifier repairs. No new source changes.

Explicitly listed reviewed rows: 1104, 1105, 1106, 1107, 1108, 1109, 1110, 1111, 2104, 2733, 2734, 2735, 2736, 2737, 2738, 2739, 2105, 2106, 2107.

Latest row-verdict counts: amended 3; confirmed 16.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1104, 1105, 1106, 1107, 1108, 1109, 1110, 1111, 2104, 2733, 2734, 2735, 2736, 2737, 2738, 2739: **confirmed**. 2026-11-28 04:42:36 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers compared with every band; comparison map and lemma coordinates enlarged twice. Confirmed Gothic sheaf/cover letters, ordinary O and bold P, inline comparison and vanishing formulas, minus complement, centered coordinate ellipses, degree exponents, and all cross-references. The two French page texts coincide.

Exact event references: FAC-20261128-R1104 at SECOND_READING.jsonl line 1797; FAC-20261128-R1105 at SECOND_READING.jsonl line 1798; FAC-20261128-R1106 at SECOND_READING.jsonl line 1799; FAC-20261128-R1107 at SECOND_READING.jsonl line 1800; FAC-20261128-R1108 at SECOND_READING.jsonl line 1801; FAC-20261128-R1109 at SECOND_READING.jsonl line 1802; FAC-20261128-R1110 at SECOND_READING.jsonl line 1803; FAC-20261128-R1111 at SECOND_READING.jsonl line 1804; FAC-20261128-R2104 at SECOND_READING.jsonl line 1805; FAC-20261128-R2733 at SECOND_READING.jsonl line 1806; FAC-20261128-R2734 at SECOND_READING.jsonl line 1807; FAC-20261128-R2735 at SECOND_READING.jsonl line 1808; FAC-20261128-R2736 at SECOND_READING.jsonl line 1809; FAC-20261128-R2737 at SECOND_READING.jsonl line 1810; FAC-20261128-R2738 at SECOND_READING.jsonl line 1811; FAC-20261128-R2739 at SECOND_READING.jsonl line 1812.

Image locators supplied by the reader: `work/images_20261128/p244_band1.png`; `work/images_20261128/p244_band2.png`; `work/images_20261128/p244_band3.png`.

- Rows 2105, 2106, 2107: **amended**. 2026-11-28 04:42:36 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The move to inline formulas is supported by the scan, but these intermediate rows retain prose for inside math with qquad. Later rows 2735–2737 correctly put each degree qualifier in prose; those final readings are visually confirmed.

Exact event references: FAC-20261128-R2105 at SECOND_READING.jsonl line 1813; FAC-20261128-R2106 at SECOND_READING.jsonl line 1814; FAC-20261128-R2107 at SECOND_READING.jsonl line 1815.

Image locators supplied by the reader: `work/images_20261128/p244_band1.png`; `work/images_20261128/p244_band2.png`; `work/images_20261128/p244_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-244 END -->

### Printed page 245

- Scan: PDF page 50, scan idx 49; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1764-1779; `sources/french-corrected/fac_body.tex`, lines 1764-1779.
- English comparison: components/050_III_1_52_cohomology_projective_subvarieties.tex lines 72–138 (after the logged removal); 051_III_1_53_cohomology_irreducible_algebraic_curves.tex lines 1–34.
- Visual reading: Full image and all enlarged bands read. French layers agree with the print without edits. Verified W-prime, k+1/k+2, N−1, monomial indices and exponents, all union/difference signs, C-prime-n, the finite-cover construction and the nonmembership sign x∉F_i. English F restored to Gothic; an added proof-closing clause absent from the author text was removed. The empty-F case of Lemma 3 is recorded for proof notes.
- Existing corrected-French entries: No existing correction or transcription-repair entry.
- New changes: {'English/reading': 8, 'English/translation': 1}
- Completed: 2026-11-18 13:48:17 UTC.

<!-- FAC-CONTINUATION-PAGE-245 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1764-1779: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1764-1779: current printed-page marker block.
- `sources/english/components/050_III_1_52_cohomology_projective_subvarieties.tex`, lines 1-113: whole-component context; header locates printed pages 244-245.
- `sources/english/components/051_III_1_53_cohomology_irreducible_algebraic_curves.tex`, lines 1-65: whole-component context; header locates printed pages 245-246.

Reader page accounts (wording retained):

- 2026-11-28 04:43:11 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 49.

French layers coincide. Confirmed the Veronese and support-dimension proof text and the curve-cover definitions. Restored omitted d’autre part in English. Enlarged all small exponents/prime and the finite union. Empty finite-set edge in the cover argument reserved for a proof note; no silent insertion in the edition.

Explicitly listed reviewed rows: 1112, 1113, 1114, 1115, 1116, 1117, 1118, 1119, 1120, 2109, 2110, 2111, 2113, 2114, 2740, 2741, 2742, 2743, 2744, 2745, 2746, 2747, 2748, 2749, 2989, 2108, 2112, 2115.

Latest row-verdict counts: amended 3; confirmed 25.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1112, 1113, 1114, 1115, 1116, 1117, 1118, 1119, 1120, 2109, 2110, 2111, 2113, 2114, 2740, 2741, 2742, 2743, 2744, 2745, 2746, 2747, 2748, 2749, 2989: **confirmed**. 2026-11-28 04:43:11 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All bands and all three layers read; monomial exponents, Veronese target N-1, alternating-cochain prime and n, finite union and added transition enlarged threefold. Gothic B is clearly printed here. Confirmed centered dots, inline formulas and ordinary-height union with right-hand index. The extra final clause removed by 1120 has no printed counterpart. Restored the omitted d’autre part connective. French layers coincide.

Exact event references: FAC-20261128-R1112 at SECOND_READING.jsonl line 1816; FAC-20261128-R1113 at SECOND_READING.jsonl line 1817; FAC-20261128-R1114 at SECOND_READING.jsonl line 1818; FAC-20261128-R1115 at SECOND_READING.jsonl line 1819; FAC-20261128-R1116 at SECOND_READING.jsonl line 1820; FAC-20261128-R1117 at SECOND_READING.jsonl line 1821; FAC-20261128-R1118 at SECOND_READING.jsonl line 1822; FAC-20261128-R1119 at SECOND_READING.jsonl line 1823; FAC-20261128-R1120 at SECOND_READING.jsonl line 1824; FAC-20261128-R2109 at SECOND_READING.jsonl line 1825; FAC-20261128-R2110 at SECOND_READING.jsonl line 1826; FAC-20261128-R2111 at SECOND_READING.jsonl line 1827; FAC-20261128-R2113 at SECOND_READING.jsonl line 1828; FAC-20261128-R2114 at SECOND_READING.jsonl line 1829; FAC-20261128-R2740 at SECOND_READING.jsonl line 1830; FAC-20261128-R2741 at SECOND_READING.jsonl line 1831; FAC-20261128-R2742 at SECOND_READING.jsonl line 1832; FAC-20261128-R2743 at SECOND_READING.jsonl line 1833; FAC-20261128-R2744 at SECOND_READING.jsonl line 1834; FAC-20261128-R2745 at SECOND_READING.jsonl line 1835; FAC-20261128-R2746 at SECOND_READING.jsonl line 1836; FAC-20261128-R2747 at SECOND_READING.jsonl line 1837; FAC-20261128-R2748 at SECOND_READING.jsonl line 1838; FAC-20261128-R2749 at SECOND_READING.jsonl line 1839; FAC-20261128-R2989 at SECOND_READING.jsonl line 1840.

Image locators supplied by the reader: `work/images_20261128/p245_band1.png`; `work/images_20261128/p245_band2.png`; `work/images_20261128/p245_band3.png`.

- Rows 2108, 2112, 2115: **amended**. 2026-11-28 04:43:11 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan supports inline placement but not the intermediate qquad prose/condition or oversized union. Final rows 2741, 2745 and 2749 restore the printed running conditions and ordinary-height union; confirmed from enlarged images.

Exact event references: FAC-20261128-R2108 at SECOND_READING.jsonl line 1841; FAC-20261128-R2112 at SECOND_READING.jsonl line 1842; FAC-20261128-R2115 at SECOND_READING.jsonl line 1843.

Image locators supplied by the reader: `work/images_20261128/p245_band1.png`; `work/images_20261128/p245_band2.png`; `work/images_20261128/p245_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-245 END -->

### Printed page 246

- Scan: PDF page 51, scan idx 50; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1780-1815; `sources/french-corrected/fac_body.tex`, lines 1780-1815.
- English comparison: sources/english/components/051_III_1_53_cohomology_irreducible_algebraic_curves.tex lines 36–73 and sources/english/components/052_III_2_54_operation_F_n.tex lines 1–94 through “unique”; compared paragraph by paragraph with corrected French.
- Visual reading: Full 400-dpi page and all three overlapping bands inspected; Gothic F and B, the distinct-point subscripts, C-primes, n≥2 versus dimensions≥1, θ cocycle, twist exponents, round O, bold Z, A_U^n and all domains checked. Centered section title restored; English Gothic F restored. Author historical remark retained.
- Existing corrected-French entries: FAC-FR-C0031 confirmed: printed élement, corrected élément. FAC-FR-C0032 confirmed: printed f_j conflicts with the displayed i-domain; corrected f_i follows the explicit gluing map recorded in CHECK_EVENTS.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 22}
- Completed: 2026-11-18 13:51:42 UTC.

<!-- FAC-CONTINUATION-PAGE-246 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1780-1813: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1780-1813: current printed-page marker block.
- `sources/english/components/051_III_1_53_cohomology_irreducible_algebraic_curves.tex`, lines 1-65: whole-component context; header locates printed pages 245-246.
- `sources/english/components/052_III_2_54_operation_F_n.tex`, lines 1-98: whole-component context; header locates printed pages 246-247.

Reader page accounts (wording retained):

- 2026-11-28 04:43:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 50.

Confirmed original élement/élément and f_j/f_i slips; the corrected index is checked by explicit multiplication and inverse, recorded as a targeted proof event. Confirmed all small primes, exponents, isomorphism glyphs and low product dots. Restored omitted authorial il est clair que in English.

Explicitly listed reviewed rows: 1121, 1122, 1123, 1124, 1125, 1126, 1127, 1128, 1129, 1130, 1131, 1132, 1133, 1134, 1135, 1136, 1137, 1138, 1139, 1140, 1141, 1142, 1143, 1144, 1901, 2116, 2119, 2121, 2122, 2123, 2125, 2127, 2128, 2750, 2751, 2752, 2753, 2754, 2755, 2756, 2757, 2758, 2990, 2117, 2118, 2120, 2124, 2126.

Latest row-verdict counts: amended 5; confirmed 43.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1121, 1122, 1123, 1124, 1125, 1126, 1127, 1128, 1129, 1130, 1131, 1132, 1133, 1134, 1135, 1136, 1137, 1138, 1139, 1140, 1141, 1142, 1143, 1144, 1901, 2116, 2119, 2121, 2122, 2123, 2125, 2127, 2128, 2750, 2751, 2752, 2753, 2754, 2755, 2756, 2757, 2758, 2990: **confirmed**. 2026-11-28 04:43:45 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Every band and all layers read with enlarged element spelling, f-index, canonical isomorphisms and intersection details. Print has élement without the second accent and f_j next to the U_i domain. Corrected élément restores spelling; corrected f_i has the specified U_i domain and maps to g_i=t_i^n f_i, inverse g/t_i^n, with g_i=g_j by the printed transition equation. Confirmed approximate isomorphism glyphs, primes, tensor-free definitions and low multiplication dots. Restored omitted il est clair que.

Exact event references: FAC-20261128-R1121 at SECOND_READING.jsonl line 1844; FAC-20261128-R1122 at SECOND_READING.jsonl line 1845; FAC-20261128-R1123 at SECOND_READING.jsonl line 1846; FAC-20261128-R1124 at SECOND_READING.jsonl line 1847; FAC-20261128-R1125 at SECOND_READING.jsonl line 1848; FAC-20261128-R1126 at SECOND_READING.jsonl line 1849; FAC-20261128-R1127 at SECOND_READING.jsonl line 1850; FAC-20261128-R1128 at SECOND_READING.jsonl line 1851; FAC-20261128-R1129 at SECOND_READING.jsonl line 1852; FAC-20261128-R1130 at SECOND_READING.jsonl line 1853; FAC-20261128-R1131 at SECOND_READING.jsonl line 1854; FAC-20261128-R1132 at SECOND_READING.jsonl line 1855; FAC-20261128-R1133 at SECOND_READING.jsonl line 1856; FAC-20261128-R1134 at SECOND_READING.jsonl line 1857; FAC-20261128-R1135 at SECOND_READING.jsonl line 1858; FAC-20261128-R1136 at SECOND_READING.jsonl line 1859; FAC-20261128-R1137 at SECOND_READING.jsonl line 1860; FAC-20261128-R1138 at SECOND_READING.jsonl line 1861; FAC-20261128-R1139 at SECOND_READING.jsonl line 1862; FAC-20261128-R1140 at SECOND_READING.jsonl line 1863; FAC-20261128-R1141 at SECOND_READING.jsonl line 1864; FAC-20261128-R1142 at SECOND_READING.jsonl line 1865; FAC-20261128-R1143 at SECOND_READING.jsonl line 1866; FAC-20261128-R1144 at SECOND_READING.jsonl line 1867; FAC-20261128-R1901 at SECOND_READING.jsonl line 1868; FAC-20261128-R2116 at SECOND_READING.jsonl line 1869; FAC-20261128-R2119 at SECOND_READING.jsonl line 1870; FAC-20261128-R2121 at SECOND_READING.jsonl line 1871; FAC-20261128-R2122 at SECOND_READING.jsonl line 1872; FAC-20261128-R2123 at SECOND_READING.jsonl line 1873; FAC-20261128-R2125 at SECOND_READING.jsonl line 1874; FAC-20261128-R2127 at SECOND_READING.jsonl line 1875; FAC-20261128-R2128 at SECOND_READING.jsonl line 1876; FAC-20261128-R2750 at SECOND_READING.jsonl line 1877; FAC-20261128-R2751 at SECOND_READING.jsonl line 1878; FAC-20261128-R2752 at SECOND_READING.jsonl line 1879; FAC-20261128-R2753 at SECOND_READING.jsonl line 1880; FAC-20261128-R2754 at SECOND_READING.jsonl line 1881; FAC-20261128-R2755 at SECOND_READING.jsonl line 1882; FAC-20261128-R2756 at SECOND_READING.jsonl line 1883; FAC-20261128-R2757 at SECOND_READING.jsonl line 1884; FAC-20261128-R2758 at SECOND_READING.jsonl line 1885; FAC-20261128-R2990 at SECOND_READING.jsonl line 1886.

Image locators supplied by the reader: `work/images_20261128/p246_band1.png`; `work/images_20261128/p246_band2.png`; `work/images_20261128/p246_band3.png`.

- Rows 2117, 2118, 2120, 2124, 2126: **amended**. 2026-11-28 04:43:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Intermediate inline changes retain added arrow syntax or qquad/prose within math. The scan supports the final readings 2752–2754,2757–2758: named theta source and target in prose, separated canonical isomorphisms, and running degree/overlap conditions.

Exact event references: FAC-20261128-R2117 at SECOND_READING.jsonl line 1887; FAC-20261128-R2118 at SECOND_READING.jsonl line 1888; FAC-20261128-R2120 at SECOND_READING.jsonl line 1889; FAC-20261128-R2124 at SECOND_READING.jsonl line 1890; FAC-20261128-R2126 at SECOND_READING.jsonl line 1891.

Image locators supplied by the reader: `work/images_20261128/p246_band1.png`; `work/images_20261128/p246_band2.png`; `work/images_20261128/p246_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-040: diplomatic lines 1809-1809; corrected lines 1809-1809; original C IDs: FAC-FR-C0031.
  Association: exact region bytes on the same printed page.

```json
[["e", "é"]]
```

- FR-DIFF-041: diplomatic lines 1813-1813; corrected lines 1813-1813; original C IDs: FAC-FR-C0032.
  Association: exact region bytes on the same printed page.

```json
[["j", "i"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0031: confirmed. - Existing corrected-French entries: FAC-FR-C0031 confirmed: printed élement, corrected élément. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 4597.

- FAC-FR-C0032: confirmed. FAC-FR-C0032 confirmed: printed f_j conflicts with the displayed i-domain; corrected f_i follows the explicit gluing map recorded in CHECK_EVENTS. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 4597.

<!-- FAC-CONTINUATION-PAGE-246 END -->

### Printed page 247

- Scan: PDF page 52, scan idx 51; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1814-1844; `sources/french-corrected/fac_body.tex`, lines 1814-1844.
- English comparison: sources/english/components/052_III_2_54_operation_F_n.tex lines 94–121 and sources/english/components/053_III_2_55_sections_of_F_n.tex lines 1–60; only the printed portion of the last sentence.
- Visual reading: Full page and three enlarged bands compared line by line. Removed a transcribed running title from the body while preserving its wording as a comment; rejoined the p246–247 sentence. Heading 55 restored run-in. Round O, Gothic F, tensor subscript, Q^n, primes on s and σ, θ indices and all numbered references verified. English Gothic F restored; remaining meaning and formulas agree.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2, 'English/reading': 25}
- Completed: 2026-11-18 13:52:25 UTC.

<!-- FAC-CONTINUATION-PAGE-247 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1814-1842: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1814-1842: current printed-page marker block.
- `sources/english/components/052_III_2_54_operation_F_n.tex`, lines 1-98: whole-component context; header locates printed pages 246-247.
- `sources/english/components/053_III_2_55_sections_of_F_n.tex`, lines 1-110: whole-component context; header locates printed pages 247-248.

Reader page accounts (wording retained):

- 2026-11-28 04:44:14 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 51.

French layers coincide. Confirmed tensor-product identification, denominator-extension lemma and global-generation theorem text. Repaired the extra English opening paragraph break and the capital following a semicolon; every earlier row confirmed.

Explicitly listed reviewed rows: 1145, 1146, 1147, 1148, 1149, 1150, 1151, 1152, 1153, 1154, 1155, 1156, 1157, 1158, 1159, 1160, 1161, 1162, 1163, 1164, 1165, 1166, 1167, 1168, 1169, 1170, 1171, 1172, 1173, 2129, 2130, 2137, 2759, 2760, 2761, 2762, 2991, 2992.

Latest row-verdict counts: confirmed 38.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1145, 1146, 1147, 1148, 1149, 1150, 1151, 1152, 1153, 1154, 1155, 1156, 1157, 1158, 1159, 1160, 1161, 1162, 1163, 1164, 1165, 1166, 1167, 1168, 1169, 1170, 1171, 1172, 1173, 2129, 2130, 2137, 2759, 2760, 2761, 2762, 2991, 2992: **confirmed**. 2026-11-28 04:44:14 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers read against all bands and enlarged tensor and section-index details. Confirmed running-head exclusion, ordinary element arrow, tensor O subscript, low compatibility dot, semicolon, primes and alpha exponents. The French layers coincide. English paragraph opening is brought into agreement with the printed heading, and lowercase continuation repairs grammar after the already-restored semicolon.

Exact event references: FAC-20261128-R1145 at SECOND_READING.jsonl line 1892; FAC-20261128-R1146 at SECOND_READING.jsonl line 1893; FAC-20261128-R1147 at SECOND_READING.jsonl line 1894; FAC-20261128-R1148 at SECOND_READING.jsonl line 1895; FAC-20261128-R1149 at SECOND_READING.jsonl line 1896; FAC-20261128-R1150 at SECOND_READING.jsonl line 1897; FAC-20261128-R1151 at SECOND_READING.jsonl line 1898; FAC-20261128-R1152 at SECOND_READING.jsonl line 1899; FAC-20261128-R1153 at SECOND_READING.jsonl line 1900; FAC-20261128-R1154 at SECOND_READING.jsonl line 1901; FAC-20261128-R1155 at SECOND_READING.jsonl line 1902; FAC-20261128-R1156 at SECOND_READING.jsonl line 1903; FAC-20261128-R1157 at SECOND_READING.jsonl line 1904; FAC-20261128-R1158 at SECOND_READING.jsonl line 1905; FAC-20261128-R1159 at SECOND_READING.jsonl line 1906; FAC-20261128-R1160 at SECOND_READING.jsonl line 1907; FAC-20261128-R1161 at SECOND_READING.jsonl line 1908; FAC-20261128-R1162 at SECOND_READING.jsonl line 1909; FAC-20261128-R1163 at SECOND_READING.jsonl line 1910; FAC-20261128-R1164 at SECOND_READING.jsonl line 1911; FAC-20261128-R1165 at SECOND_READING.jsonl line 1912; FAC-20261128-R1166 at SECOND_READING.jsonl line 1913; FAC-20261128-R1167 at SECOND_READING.jsonl line 1914; FAC-20261128-R1168 at SECOND_READING.jsonl line 1915; FAC-20261128-R1169 at SECOND_READING.jsonl line 1916; FAC-20261128-R1170 at SECOND_READING.jsonl line 1917; FAC-20261128-R1171 at SECOND_READING.jsonl line 1918; FAC-20261128-R1172 at SECOND_READING.jsonl line 1919; FAC-20261128-R1173 at SECOND_READING.jsonl line 1920; FAC-20261128-R2129 at SECOND_READING.jsonl line 1921; FAC-20261128-R2130 at SECOND_READING.jsonl line 1922; FAC-20261128-R2137 at SECOND_READING.jsonl line 1923; FAC-20261128-R2759 at SECOND_READING.jsonl line 1924; FAC-20261128-R2760 at SECOND_READING.jsonl line 1925; FAC-20261128-R2761 at SECOND_READING.jsonl line 1926; FAC-20261128-R2762 at SECOND_READING.jsonl line 1927; FAC-20261128-R2991 at SECOND_READING.jsonl line 1928; FAC-20261128-R2992 at SECOND_READING.jsonl line 1929.

Image locators supplied by the reader: `work/images_20261128/p247_band1.png`; `work/images_20261128/p247_band2.png`; `work/images_20261128/p247_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-247 END -->

### Printed page 248

- Scan: PDF page 53, scan idx 52; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1843-1872; `sources/french-corrected/fac_body.tex`, lines 1843-1872.
- English comparison: sources/english/components/053_III_2_55_sections_of_F_n.tex lines 61–127 and sources/english/components/054_III_2_56_graded_modules.tex lines 1–48.
- Visual reading: Full page and all enlarged bands inspected. Every p,q,n exponent, i,j,k index, prime and sign in the clearing-denominator argument checked. Author running name preserved as a source comment, boundary paragraph rejoined, heading 56 made run-in, bold Z and side-positioned displayed Σ index restored. English F alphabet corrected; graded-module definitions and degree shift checked against the corrected French.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/structure': 2, 'as-printed/reading': 4, 'corrected/structure': 2, 'corrected/reading': 4, 'English/reading': 11}
- Completed: 2026-11-18 13:53:09 UTC.

<!-- FAC-CONTINUATION-PAGE-248 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1843-1871: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1843-1871: current printed-page marker block.
- `sources/english/components/053_III_2_55_sections_of_F_n.tex`, lines 1-110: whole-component context; header locates printed pages 247-248.
- `sources/english/components/054_III_2_56_graded_modules.tex`, lines 1-78: whole-component context; header locates printed pages 248-249.

Reader page accounts (wording retained):

- 2026-11-28 04:44:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 52.

French layers coincide. Confirmed local extension and gluing exponents plus graded-module shift notation, with enlarged indices and sums. Repaired the extra English paragraph break after no.56; intermediate overlap rows amended by the recorded final forms.

Explicitly listed reviewed rows: 1174, 1175, 1176, 1177, 1178, 1179, 1180, 1181, 1182, 1183, 1184, 1185, 1186, 1187, 1188, 1189, 1190, 1191, 1192, 1193, 1194, 1195, 1196, 1902, 2132, 2133, 2135, 2136, 2138, 2139, 2140, 2141, 2142, 2143, 2144, 2145, 2148, 2149, 2763, 2764, 2765, 2766, 2767, 2768, 2770, 2771, 2774, 2993, 2131, 2134.

Latest row-verdict counts: amended 2; confirmed 48.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1174, 1175, 1176, 1177, 1178, 1179, 1180, 1181, 1182, 1183, 1184, 1185, 1186, 1187, 1188, 1189, 1190, 1191, 1192, 1193, 1194, 1195, 1196, 1902, 2132, 2133, 2135, 2136, 2138, 2139, 2140, 2141, 2142, 2143, 2144, 2145, 2148, 2149, 2763, 2764, 2765, 2766, 2767, 2768, 2770, 2771, 2774, 2993: **confirmed**. 2026-11-28 04:44:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers compared with complete bands and enlarged gluing, grading and complete shift details. Confirmed p/q/n exponents, primes, low product dots and absent outer dot in the annihilation identity, unparenthesized complement, approx glyphs, bold Z, full-size sums with right-hand bounds and n+p shifted index. Running head is excluded from body. French layers coincide. English no.56 paragraph seam now matches the print.

Exact event references: FAC-20261128-R1174 at SECOND_READING.jsonl line 1930; FAC-20261128-R1175 at SECOND_READING.jsonl line 1931; FAC-20261128-R1176 at SECOND_READING.jsonl line 1932; FAC-20261128-R1177 at SECOND_READING.jsonl line 1933; FAC-20261128-R1178 at SECOND_READING.jsonl line 1934; FAC-20261128-R1179 at SECOND_READING.jsonl line 1935; FAC-20261128-R1180 at SECOND_READING.jsonl line 1936; FAC-20261128-R1181 at SECOND_READING.jsonl line 1937; FAC-20261128-R1182 at SECOND_READING.jsonl line 1938; FAC-20261128-R1183 at SECOND_READING.jsonl line 1939; FAC-20261128-R1184 at SECOND_READING.jsonl line 1940; FAC-20261128-R1185 at SECOND_READING.jsonl line 1941; FAC-20261128-R1186 at SECOND_READING.jsonl line 1942; FAC-20261128-R1187 at SECOND_READING.jsonl line 1943; FAC-20261128-R1188 at SECOND_READING.jsonl line 1944; FAC-20261128-R1189 at SECOND_READING.jsonl line 1945; FAC-20261128-R1190 at SECOND_READING.jsonl line 1946; FAC-20261128-R1191 at SECOND_READING.jsonl line 1947; FAC-20261128-R1192 at SECOND_READING.jsonl line 1948; FAC-20261128-R1193 at SECOND_READING.jsonl line 1949; FAC-20261128-R1194 at SECOND_READING.jsonl line 1950; FAC-20261128-R1195 at SECOND_READING.jsonl line 1951; FAC-20261128-R1196 at SECOND_READING.jsonl line 1952; FAC-20261128-R1902 at SECOND_READING.jsonl line 1953; FAC-20261128-R2132 at SECOND_READING.jsonl line 1954; FAC-20261128-R2133 at SECOND_READING.jsonl line 1955; FAC-20261128-R2135 at SECOND_READING.jsonl line 1956; FAC-20261128-R2136 at SECOND_READING.jsonl line 1957; FAC-20261128-R2138 at SECOND_READING.jsonl line 1958; FAC-20261128-R2139 at SECOND_READING.jsonl line 1959; FAC-20261128-R2140 at SECOND_READING.jsonl line 1960; FAC-20261128-R2141 at SECOND_READING.jsonl line 1961; FAC-20261128-R2142 at SECOND_READING.jsonl line 1962; FAC-20261128-R2143 at SECOND_READING.jsonl line 1963; FAC-20261128-R2144 at SECOND_READING.jsonl line 1964; FAC-20261128-R2145 at SECOND_READING.jsonl line 1965; FAC-20261128-R2148 at SECOND_READING.jsonl line 1966; FAC-20261128-R2149 at SECOND_READING.jsonl line 1967; FAC-20261128-R2763 at SECOND_READING.jsonl line 1968; FAC-20261128-R2764 at SECOND_READING.jsonl line 1969; FAC-20261128-R2765 at SECOND_READING.jsonl line 1970; FAC-20261128-R2766 at SECOND_READING.jsonl line 1971; FAC-20261128-R2767 at SECOND_READING.jsonl line 1972; FAC-20261128-R2768 at SECOND_READING.jsonl line 1973; FAC-20261128-R2770 at SECOND_READING.jsonl line 1974; FAC-20261128-R2771 at SECOND_READING.jsonl line 1975; FAC-20261128-R2774 at SECOND_READING.jsonl line 1976; FAC-20261128-R2993 at SECOND_READING.jsonl line 1977.

Image locators supplied by the reader: `work/images_20261128/p248_band1.png`; `work/images_20261128/p248_band2.png`; `work/images_20261128/p248_band3.png`.

- Rows 2131, 2134: **amended**. 2026-11-28 04:44:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Inline placement is correct, but intermediate versions retained overlap prose inside math and oversized parentheses. Final 2764–2765 restore running overlap qualifiers and ordinary parentheses, visually confirmed in the enlargement.

Exact event references: FAC-20261128-R2131 at SECOND_READING.jsonl line 1978; FAC-20261128-R2134 at SECOND_READING.jsonl line 1979.

Image locators supplied by the reader: `work/images_20261128/p248_band1.png`; `work/images_20261128/p248_band2.png`; `work/images_20261128/p248_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-248 END -->

### Printed page 249

- Scan: PDF page 54, scan idx 53; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1872-1912; `sources/french-corrected/fac_body.tex`, lines 1872-1912.
- English comparison: sources/english/components/054_III_2_56_graded_modules.tex lines 49–89 and sources/english/components/055_III_2_57_sheaf_associated_to_graded_module.tex lines 1–52.
- Visual reading: Full page and all bands read; two singleton clauses additionally saved as evidence. Gothic class C and functor A restored; heading 57 run-in, side limit index and paragraph indentation restored. T0029/T0030 membership signs confirmed; T0031 platform footer omission confirmed. English module-of-finite-type terminology brought to the supplied glossary; all fractions, degrees, transition directions and primes checked.
- Existing corrected-French entries: FAC-FR-C0033 split verdict: first U=X→U={x} confirmed; second U=x→U={x} withdrawn as unsupported expansion of an explicit singleton abbreviation. English follows the retained second formula.
- New changes: {'as-printed/reading': 4, 'corrected/reading': 4, 'English/reading': 12, 'as-printed/structure': 3, 'corrected/structure': 3, 'corrected/misprint of the original': 1, 'English/translation': 5}
- Completed: 2026-11-18 13:54:26 UTC.

<!-- FAC-CONTINUATION-PAGE-249 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1872-1911: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1872-1911: current printed-page marker block.
- `sources/english/components/054_III_2_56_graded_modules.tex`, lines 1-78: whole-component context; header locates printed pages 248-249.
- `sources/english/components/055_III_2_57_sheaf_associated_to_graded_module.tex`, lines 1-77: whole-component context; header locates printed pages 249-250.

Reader page accounts (wording retained):

- 2026-11-28 04:49:21 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 53.

Confirmed C0033 by the P1 example and the explicit fraction-to-germ map. Five English resp. recurrences, one extra heading paragraph break and two capitalized semicolon continuations repaired. All earlier page rows verified against bands and enlarged details.

Explicitly listed reviewed rows: 1197, 1198, 1199, 1200, 1201, 1202, 1203, 1204, 1205, 1206, 1207, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1216, 1217, 1218, 1219, 1220, 1221, 1222, 1223, 1224, 1225, 1226, 1227, 1228, 2146, 2147, 2150, 2151, 2152, 2153, 2154, 2155, 2769, 2772, 2773, 2775, 2776, 2994, 2995, 2996, 2997.

Latest row-verdict counts: confirmed 49.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1197, 1198, 1199, 1200, 1201, 1202, 1203, 1204, 1205, 1206, 1207, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1216, 1217, 1218, 1219, 1220, 1221, 1222, 1223, 1224, 1225, 1226, 1227, 1228, 2146, 2147, 2150, 2151, 2152, 2153, 2154, 2155, 2769, 2772, 2773, 2775, 2776, 2994, 2995, 2996, 2997: **confirmed**. 2026-11-28 04:49:21 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Compared all three layers with the complete page bands and enlarged singleton, fraction, resp. and limit details. Confirmed Gothic C/A, ordinary short arrows, full-size sum with side bound, low dots, two operations in one display, semicolon continuations and lim with a side index. The U=X misprint is retained diplomatically and corrected to U={x}; later printed U=x is an explicit abbreviation and is retained in both readings. Finite-type terminology preserves the identical finite generating families. Five resp. abbreviations, no.57 paragraph seam and two lowercase continuations are now restored.

Exact event references: FAC-20261128-R1197 at SECOND_READING.jsonl line 1980; FAC-20261128-R1198 at SECOND_READING.jsonl line 1981; FAC-20261128-R1199 at SECOND_READING.jsonl line 1982; FAC-20261128-R1200 at SECOND_READING.jsonl line 1983; FAC-20261128-R1201 at SECOND_READING.jsonl line 1984; FAC-20261128-R1202 at SECOND_READING.jsonl line 1985; FAC-20261128-R1203 at SECOND_READING.jsonl line 1986; FAC-20261128-R1204 at SECOND_READING.jsonl line 1987; FAC-20261128-R1205 at SECOND_READING.jsonl line 1988; FAC-20261128-R1206 at SECOND_READING.jsonl line 1989; FAC-20261128-R1207 at SECOND_READING.jsonl line 1990; FAC-20261128-R1208 at SECOND_READING.jsonl line 1991; FAC-20261128-R1209 at SECOND_READING.jsonl line 1992; FAC-20261128-R1210 at SECOND_READING.jsonl line 1993; FAC-20261128-R1211 at SECOND_READING.jsonl line 1994; FAC-20261128-R1212 at SECOND_READING.jsonl line 1995; FAC-20261128-R1213 at SECOND_READING.jsonl line 1996; FAC-20261128-R1214 at SECOND_READING.jsonl line 1997; FAC-20261128-R1215 at SECOND_READING.jsonl line 1998; FAC-20261128-R1216 at SECOND_READING.jsonl line 1999; FAC-20261128-R1217 at SECOND_READING.jsonl line 2000; FAC-20261128-R1218 at SECOND_READING.jsonl line 2001; FAC-20261128-R1219 at SECOND_READING.jsonl line 2002; FAC-20261128-R1220 at SECOND_READING.jsonl line 2003; FAC-20261128-R1221 at SECOND_READING.jsonl line 2004; FAC-20261128-R1222 at SECOND_READING.jsonl line 2005; FAC-20261128-R1223 at SECOND_READING.jsonl line 2006; FAC-20261128-R1224 at SECOND_READING.jsonl line 2007; FAC-20261128-R1225 at SECOND_READING.jsonl line 2008; FAC-20261128-R1226 at SECOND_READING.jsonl line 2009; FAC-20261128-R1227 at SECOND_READING.jsonl line 2010; FAC-20261128-R1228 at SECOND_READING.jsonl line 2011; FAC-20261128-R2146 at SECOND_READING.jsonl line 2012; FAC-20261128-R2147 at SECOND_READING.jsonl line 2013; FAC-20261128-R2150 at SECOND_READING.jsonl line 2014; FAC-20261128-R2151 at SECOND_READING.jsonl line 2015; FAC-20261128-R2152 at SECOND_READING.jsonl line 2016; FAC-20261128-R2153 at SECOND_READING.jsonl line 2017; FAC-20261128-R2154 at SECOND_READING.jsonl line 2018; FAC-20261128-R2155 at SECOND_READING.jsonl line 2019; FAC-20261128-R2769 at SECOND_READING.jsonl line 2020; FAC-20261128-R2772 at SECOND_READING.jsonl line 2021; FAC-20261128-R2773 at SECOND_READING.jsonl line 2022; FAC-20261128-R2775 at SECOND_READING.jsonl line 2023; FAC-20261128-R2776 at SECOND_READING.jsonl line 2024; FAC-20261128-R2994 at SECOND_READING.jsonl line 2025; FAC-20261128-R2995 at SECOND_READING.jsonl line 2026; FAC-20261128-R2996 at SECOND_READING.jsonl line 2027; FAC-20261128-R2997 at SECOND_READING.jsonl line 2028.

Image locators supplied by the reader: `work/images_20261128/p249_band1.png`; `work/images_20261128/p249_band2.png`; `work/images_20261128/p249_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-042: diplomatic lines 1882-1882; corrected lines 1882-1882; original C IDs: FAC-FR-C0033.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["X", "\\{x\\}"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0033: split. - Existing corrected-French entries: FAC-FR-C0033 split verdict: first U=X→U={x} confirmed; second U=x→U={x} withdrawn as unsupported expansion of an explicit singleton abbreviation. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 4898.

<!-- FAC-CONTINUATION-PAGE-249 END -->

### Printed page 250

- Scan: PDF page 55, scan idx 54; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1911-1949; `sources/french-corrected/fac_body.tex`, lines 1911-1949.
- English comparison: sources/english/components/055_III_2_57_sheaf_associated_to_graded_module.tex lines 53–80 and sources/english/components/056_III_2_58_first_properties_functor_A.tex lines 1–81.
- Visual reading: Full page and enlarged bands checked. Restored Gothic A,F,C; round O retained. T0032 membership signs and T0033 omission of the platform footer confirmed. Rejoined the opening display continuation. English emphasis on not restored, added no.54 words removed with the link retained. Negative twists require a representative choice, recorded separately with explicit η_i and inverse; no forced typographical emendation.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 12, 'corrected/reading': 12, 'English/reading': 26, 'English/translation': 1, 'as-printed/structure': 1, 'corrected/structure': 1}
- Completed: 2026-11-18 13:55:21 UTC.

<!-- FAC-CONTINUATION-PAGE-250 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1912-1947: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1912-1947: current printed-page marker block.
- `sources/english/components/055_III_2_57_sheaf_associated_to_graded_module.tex`, lines 1-77: whole-component context; header locates printed pages 249-250.
- `sources/english/components/056_III_2_58_first_properties_functor_A.tex`, lines 1-119: whole-component context; header locates printed pages 250-251.

Reader page accounts (wording retained):

- 2026-11-28 04:50:25 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 54.

French layers coincide. All current alphabet, short-arrow, inline-display and paragraph repairs confirmed. Rechecked the negative-twist representative choice and both inverse maps for the notes; no further source change.

Explicitly listed reviewed rows: 1229, 1230, 1231, 1232, 1233, 1234, 1235, 1236, 1237, 1238, 1239, 1240, 1241, 1242, 1243, 1244, 1245, 1246, 1247, 1248, 1249, 1250, 1251, 1252, 1253, 1254, 1255, 1256, 1257, 1258, 1259, 1260, 1261, 1262, 1263, 1264, 1265, 1266, 1267, 1268, 1269, 1270, 1271, 1272, 1273, 1274, 1275, 1276, 1277, 1278, 1279, 1280, 1281, 2156, 2157, 2158, 2159, 2160, 2161, 2162, 2163, 2777, 2778, 2779, 2780, 2781, 2782, 2783, 2784, 2785, 2789.

Latest row-verdict counts: confirmed 71.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1229, 1230, 1231, 1232, 1233, 1234, 1235, 1236, 1237, 1238, 1239, 1240, 1241, 1242, 1243, 1244, 1245, 1246, 1247, 1248, 1249, 1250, 1251, 1252, 1253, 1254, 1255, 1256, 1257, 1258, 1259, 1260, 1261, 1262, 1263, 1264, 1265, 1266, 1267, 1268, 1269, 1270, 1271, 1272, 1273, 1274, 1275, 1276, 1277, 1278, 1279, 1280, 1281, 2156, 2157, 2158, 2159, 2160, 2161, 2162, 2163, 2777, 2778, 2779, 2780, 2781, 2782, 2783, 2784, 2785, 2789: **confirmed**. 2026-11-28 04:50:24 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers read against the complete bands and enlarged short labelled arrows, eta formula, transition inverse and degree condition. Confirmed Gothic A/F/C and script O, all primes and subscripts, inline exact sequences and preimage, slash fraction, and uninterrupted page and proof paragraphs. The added no.54 prose is correctly removed while the link remains. French layers coincide. Negative twists require the representative choice recorded in the targeted proof event; the printed formula itself is retained.

Exact event references: FAC-20261128-R1229 at SECOND_READING.jsonl line 2029; FAC-20261128-R1230 at SECOND_READING.jsonl line 2030; FAC-20261128-R1231 at SECOND_READING.jsonl line 2031; FAC-20261128-R1232 at SECOND_READING.jsonl line 2032; FAC-20261128-R1233 at SECOND_READING.jsonl line 2033; FAC-20261128-R1234 at SECOND_READING.jsonl line 2034; FAC-20261128-R1235 at SECOND_READING.jsonl line 2035; FAC-20261128-R1236 at SECOND_READING.jsonl line 2036; FAC-20261128-R1237 at SECOND_READING.jsonl line 2037; FAC-20261128-R1238 at SECOND_READING.jsonl line 2038; FAC-20261128-R1239 at SECOND_READING.jsonl line 2039; FAC-20261128-R1240 at SECOND_READING.jsonl line 2040; FAC-20261128-R1241 at SECOND_READING.jsonl line 2041; FAC-20261128-R1242 at SECOND_READING.jsonl line 2042; FAC-20261128-R1243 at SECOND_READING.jsonl line 2043; FAC-20261128-R1244 at SECOND_READING.jsonl line 2044; FAC-20261128-R1245 at SECOND_READING.jsonl line 2045; FAC-20261128-R1246 at SECOND_READING.jsonl line 2046; FAC-20261128-R1247 at SECOND_READING.jsonl line 2047; FAC-20261128-R1248 at SECOND_READING.jsonl line 2048; FAC-20261128-R1249 at SECOND_READING.jsonl line 2049; FAC-20261128-R1250 at SECOND_READING.jsonl line 2050; FAC-20261128-R1251 at SECOND_READING.jsonl line 2051; FAC-20261128-R1252 at SECOND_READING.jsonl line 2052; FAC-20261128-R1253 at SECOND_READING.jsonl line 2053; FAC-20261128-R1254 at SECOND_READING.jsonl line 2054; FAC-20261128-R1255 at SECOND_READING.jsonl line 2055; FAC-20261128-R1256 at SECOND_READING.jsonl line 2056; FAC-20261128-R1257 at SECOND_READING.jsonl line 2057; FAC-20261128-R1258 at SECOND_READING.jsonl line 2058; FAC-20261128-R1259 at SECOND_READING.jsonl line 2059; FAC-20261128-R1260 at SECOND_READING.jsonl line 2060; FAC-20261128-R1261 at SECOND_READING.jsonl line 2061; FAC-20261128-R1262 at SECOND_READING.jsonl line 2062; FAC-20261128-R1263 at SECOND_READING.jsonl line 2063; FAC-20261128-R1264 at SECOND_READING.jsonl line 2064; FAC-20261128-R1265 at SECOND_READING.jsonl line 2065; FAC-20261128-R1266 at SECOND_READING.jsonl line 2066; FAC-20261128-R1267 at SECOND_READING.jsonl line 2067; FAC-20261128-R1268 at SECOND_READING.jsonl line 2068; FAC-20261128-R1269 at SECOND_READING.jsonl line 2069; FAC-20261128-R1270 at SECOND_READING.jsonl line 2070; FAC-20261128-R1271 at SECOND_READING.jsonl line 2071; FAC-20261128-R1272 at SECOND_READING.jsonl line 2072; FAC-20261128-R1273 at SECOND_READING.jsonl line 2073; FAC-20261128-R1274 at SECOND_READING.jsonl line 2074; FAC-20261128-R1275 at SECOND_READING.jsonl line 2075; FAC-20261128-R1276 at SECOND_READING.jsonl line 2076; FAC-20261128-R1277 at SECOND_READING.jsonl line 2077; FAC-20261128-R1278 at SECOND_READING.jsonl line 2078; FAC-20261128-R1279 at SECOND_READING.jsonl line 2079; FAC-20261128-R1280 at SECOND_READING.jsonl line 2080; FAC-20261128-R1281 at SECOND_READING.jsonl line 2081; FAC-20261128-R2156 at SECOND_READING.jsonl line 2082; FAC-20261128-R2157 at SECOND_READING.jsonl line 2083; FAC-20261128-R2158 at SECOND_READING.jsonl line 2084; FAC-20261128-R2159 at SECOND_READING.jsonl line 2085; FAC-20261128-R2160 at SECOND_READING.jsonl line 2086; FAC-20261128-R2161 at SECOND_READING.jsonl line 2087; FAC-20261128-R2162 at SECOND_READING.jsonl line 2088; FAC-20261128-R2163 at SECOND_READING.jsonl line 2089; FAC-20261128-R2777 at SECOND_READING.jsonl line 2090; FAC-20261128-R2778 at SECOND_READING.jsonl line 2091; FAC-20261128-R2779 at SECOND_READING.jsonl line 2092; FAC-20261128-R2780 at SECOND_READING.jsonl line 2093; FAC-20261128-R2781 at SECOND_READING.jsonl line 2094; FAC-20261128-R2782 at SECOND_READING.jsonl line 2095; FAC-20261128-R2783 at SECOND_READING.jsonl line 2096; FAC-20261128-R2784 at SECOND_READING.jsonl line 2097; FAC-20261128-R2785 at SECOND_READING.jsonl line 2098; FAC-20261128-R2789 at SECOND_READING.jsonl line 2099.

Image locators supplied by the reader: `work/images_20261128/p250_band1.png`; `work/images_20261128/p250_band2.png`; `work/images_20261128/p250_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-250 END -->

### Printed page 251

- Scan: PDF page 56, scan idx 55; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1947-1977; `sources/french-corrected/fac_body.tex`, lines 1947-1977.
- English comparison: sources/english/components/056_III_2_58_first_properties_functor_A.tex lines 82–133 and sources/english/components/057_III_2_59_graded_module_associated_to_algebraic_sheaf.tex lines 1–52.
- Visual reading: Full page and all three bands inspected. Corrected transcription cohérentes→cohérents in both French layers, confirmed Gothic A,C and existing F, all graded superscripts, kernel/cokernel predicates, Γ indices, tensor ordering and α/β directions. Rejoined opening paragraph, restored run-in 59 and paragraph after Γ display. English finite-type terminology and fonts corrected.
- Existing corrected-French entries: FAC-FR-C0034 confirmed: scan has où; the alternative “empty or reduced to {0}” requires conjunction ou.
- New changes: {'as-printed/reading': 7, 'corrected/reading': 7, 'English/reading': 25, 'as-printed/structure': 3, 'corrected/structure': 3, 'English/translation': 4}
- Completed: 2026-11-18 13:56:17 UTC.

<!-- FAC-CONTINUATION-PAGE-251 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1948-1978: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1948-1978: current printed-page marker block.
- `sources/english/components/056_III_2_58_first_properties_functor_A.tex`, lines 1-119: whole-component context; header locates printed pages 250-251.
- `sources/english/components/057_III_2_59_graded_module_associated_to_algebraic_sheaf.tex`, lines 1-111: whole-component context; header locates printed pages 251-252.

Reader page accounts (wording retained):

- 2026-11-28 04:51:04 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 55.

Confirmed C0034 où→ou and the printed masculine cohérents. Restored two English resp. tokens, one cf., the inline no.59 opening and the paragraph after the graded-section definition. All earlier page rows confirmed.

Explicitly listed reviewed rows: 1282, 1283, 1284, 1285, 1286, 1287, 1288, 1289, 1290, 1291, 1292, 1293, 1294, 1295, 1296, 1297, 1298, 1299, 1300, 1301, 1302, 1303, 1304, 1305, 1306, 1307, 1308, 1309, 1310, 1311, 1312, 1313, 1314, 1315, 1316, 1317, 1318, 1319, 1320, 1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1330, 2164, 2165, 2166, 2167, 2168, 2169, 2170, 2171, 2786, 2787, 2788, 2998, 2999, 3000, 3001.

Latest row-verdict counts: confirmed 64.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1282, 1283, 1284, 1285, 1286, 1287, 1288, 1289, 1290, 1291, 1292, 1293, 1294, 1295, 1296, 1297, 1298, 1299, 1300, 1301, 1302, 1303, 1304, 1305, 1306, 1307, 1308, 1309, 1310, 1311, 1312, 1313, 1314, 1315, 1316, 1317, 1318, 1319, 1320, 1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1330, 2164, 2165, 2166, 2167, 2168, 2169, 2170, 2171, 2786, 2787, 2788, 2998, 2999, 3000, 3001: **confirmed**. 2026-11-28 04:51:03 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Compared all layers with complete bands and enlarged accent, resp., cf. and module-action details. Confirmed printed masculine coherents, Gothic a/C/A/F and script O, superscript 0/1 and r+1, short arrows, low product dots, side bound on sum and both comparison homomorphisms. C0034 is justified: printed où has a grave accent, but the sentence joins the alternatives empty and reduced to {0}, requiring ou. Finite-type terminology preserves identical finite generating families. Restored two resp. and one cf. token, the no.59 inline heading and the paragraph after its defining display.

Exact event references: FAC-20261128-R1282 at SECOND_READING.jsonl line 2100; FAC-20261128-R1283 at SECOND_READING.jsonl line 2101; FAC-20261128-R1284 at SECOND_READING.jsonl line 2102; FAC-20261128-R1285 at SECOND_READING.jsonl line 2103; FAC-20261128-R1286 at SECOND_READING.jsonl line 2104; FAC-20261128-R1287 at SECOND_READING.jsonl line 2105; FAC-20261128-R1288 at SECOND_READING.jsonl line 2106; FAC-20261128-R1289 at SECOND_READING.jsonl line 2107; FAC-20261128-R1290 at SECOND_READING.jsonl line 2108; FAC-20261128-R1291 at SECOND_READING.jsonl line 2109; FAC-20261128-R1292 at SECOND_READING.jsonl line 2110; FAC-20261128-R1293 at SECOND_READING.jsonl line 2111; FAC-20261128-R1294 at SECOND_READING.jsonl line 2112; FAC-20261128-R1295 at SECOND_READING.jsonl line 2113; FAC-20261128-R1296 at SECOND_READING.jsonl line 2114; FAC-20261128-R1297 at SECOND_READING.jsonl line 2115; FAC-20261128-R1298 at SECOND_READING.jsonl line 2116; FAC-20261128-R1299 at SECOND_READING.jsonl line 2117; FAC-20261128-R1300 at SECOND_READING.jsonl line 2118; FAC-20261128-R1301 at SECOND_READING.jsonl line 2119; FAC-20261128-R1302 at SECOND_READING.jsonl line 2120; FAC-20261128-R1303 at SECOND_READING.jsonl line 2121; FAC-20261128-R1304 at SECOND_READING.jsonl line 2122; FAC-20261128-R1305 at SECOND_READING.jsonl line 2123; FAC-20261128-R1306 at SECOND_READING.jsonl line 2124; FAC-20261128-R1307 at SECOND_READING.jsonl line 2125; FAC-20261128-R1308 at SECOND_READING.jsonl line 2126; FAC-20261128-R1309 at SECOND_READING.jsonl line 2127; FAC-20261128-R1310 at SECOND_READING.jsonl line 2128; FAC-20261128-R1311 at SECOND_READING.jsonl line 2129; FAC-20261128-R1312 at SECOND_READING.jsonl line 2130; FAC-20261128-R1313 at SECOND_READING.jsonl line 2131; FAC-20261128-R1314 at SECOND_READING.jsonl line 2132; FAC-20261128-R1315 at SECOND_READING.jsonl line 2133; FAC-20261128-R1316 at SECOND_READING.jsonl line 2134; FAC-20261128-R1317 at SECOND_READING.jsonl line 2135; FAC-20261128-R1318 at SECOND_READING.jsonl line 2136; FAC-20261128-R1319 at SECOND_READING.jsonl line 2137; FAC-20261128-R1320 at SECOND_READING.jsonl line 2138; FAC-20261128-R1321 at SECOND_READING.jsonl line 2139; FAC-20261128-R1322 at SECOND_READING.jsonl line 2140; FAC-20261128-R1323 at SECOND_READING.jsonl line 2141; FAC-20261128-R1324 at SECOND_READING.jsonl line 2142; FAC-20261128-R1325 at SECOND_READING.jsonl line 2143; FAC-20261128-R1326 at SECOND_READING.jsonl line 2144; FAC-20261128-R1327 at SECOND_READING.jsonl line 2145; FAC-20261128-R1328 at SECOND_READING.jsonl line 2146; FAC-20261128-R1329 at SECOND_READING.jsonl line 2147; FAC-20261128-R1330 at SECOND_READING.jsonl line 2148; FAC-20261128-R2164 at SECOND_READING.jsonl line 2149; FAC-20261128-R2165 at SECOND_READING.jsonl line 2150; FAC-20261128-R2166 at SECOND_READING.jsonl line 2151; FAC-20261128-R2167 at SECOND_READING.jsonl line 2152; FAC-20261128-R2168 at SECOND_READING.jsonl line 2153; FAC-20261128-R2169 at SECOND_READING.jsonl line 2154; FAC-20261128-R2170 at SECOND_READING.jsonl line 2155; FAC-20261128-R2171 at SECOND_READING.jsonl line 2156; FAC-20261128-R2786 at SECOND_READING.jsonl line 2157; FAC-20261128-R2787 at SECOND_READING.jsonl line 2158; FAC-20261128-R2788 at SECOND_READING.jsonl line 2159; FAC-20261128-R2998 at SECOND_READING.jsonl line 2160; FAC-20261128-R2999 at SECOND_READING.jsonl line 2161; FAC-20261128-R3000 at SECOND_READING.jsonl line 2162; FAC-20261128-R3001 at SECOND_READING.jsonl line 2163.

Image locators supplied by the reader: `work/images_20261128/p251_band1.png`; `work/images_20261128/p251_band2.png`; `work/images_20261128/p251_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-043: diplomatic lines 1951-1951; corrected lines 1951-1951; original C IDs: FAC-FR-C0034.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["ù", "u"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0034: confirmed. - Existing corrected-French entries: FAC-FR-C0034 confirmed: scan has où; the alternative “empty or reduced to {0}” requires conjunction ou. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 5131.

<!-- FAC-CONTINUATION-PAGE-251 END -->

### Printed page 252

- Scan: PDF page 57, scan idx 56; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 1978-2012; `sources/french-corrected/fac_body.tex`, lines 1978-2012.
- English comparison: `sources/english/components/057_III_2_59_graded_module_associated_to_algebraic_sheaf.tex`, lines 54–125; `sources/english/components/058_III_2_60_coherent_algebraic_sheaves.tex`, lines 1–47.
- Visual reading: Full 400-dpi image and all three enlarged bands: checked alpha and beta, every degree and denominator, both triangle identities, the forecast to no. 65, Proposition 9 and Theorem 2. Gothic A and C restored; script L and round O retained after separate alphabet inspection. Restored the run-in heading and consistent module-of-finite-type terminology. The r=0 parenthesis is mathematically correct, as the Laurent-module computation in CHECK_EVENTS shows.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/reading': 10, 'corrected/reading': 10, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/reading': 31, 'English/translation': 1}
- Completed: 2026-11-18 13:59:37 UTC.

<!-- FAC-CONTINUATION-PAGE-252 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 1979-2012: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 1979-2012: current printed-page marker block.
- `sources/english/components/057_III_2_59_graded_module_associated_to_algebraic_sheaf.tex`, lines 1-111: whole-component context; header locates printed pages 251-252.
- `sources/english/components/058_III_2_60_coherent_algebraic_sheaves.tex`, lines 1-81: whole-component context; header locates printed pages 252-253.

Reader page accounts (wording retained):

- 2026-11-28 04:51:55 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 56.

French layers coincide. Confirmed the beta formula, both inline composites and the script-L presentation. Restored cf. and the inline no.60 opening. Rechecked both identity composites and the r=0 Laurent-module example for notes.

Explicitly listed reviewed rows: 1331, 1332, 1333, 1334, 1335, 1336, 1337, 1338, 1339, 1340, 1341, 1342, 1343, 1344, 1345, 1346, 1347, 1348, 1349, 1350, 1351, 1352, 1353, 1354, 1355, 1356, 1357, 1358, 1359, 1360, 1361, 1362, 1363, 1364, 1365, 1366, 1367, 1368, 1369, 1370, 1371, 1372, 1373, 1374, 1375, 1376, 1377, 1378, 1379, 1380, 1381, 1382, 1383, 1384, 2172, 2173, 2174, 2175, 2790, 2791, 2792, 2793, 2794, 2795, 3002, 3003.

Latest row-verdict counts: confirmed 66.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1331, 1332, 1333, 1334, 1335, 1336, 1337, 1338, 1339, 1340, 1341, 1342, 1343, 1344, 1345, 1346, 1347, 1348, 1349, 1350, 1351, 1352, 1353, 1354, 1355, 1356, 1357, 1358, 1359, 1360, 1361, 1362, 1363, 1364, 1365, 1366, 1367, 1368, 1369, 1370, 1371, 1372, 1373, 1374, 1375, 1376, 1377, 1378, 1379, 1380, 1381, 1382, 1383, 1384, 2172, 2173, 2174, 2175, 2790, 2791, 2792, 2793, 2794, 2795, 3002, 3003: **confirmed**. 2026-11-28 04:51:55 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete page and all three layers compared, including enlarged cf., beta_x formula, composite maps and script-L presentation. Confirmed Gothic A/F/C, script L/O, short arrows, phi superscript label, degree signs and indices, inline composites and final proof equality. French layers coincide. Standard cf. restored and extra paragraph after no.60 heading removed. Finite-type terminology retains identical finite generating data.

Exact event references: FAC-20261128-R1331 at SECOND_READING.jsonl line 2164; FAC-20261128-R1332 at SECOND_READING.jsonl line 2165; FAC-20261128-R1333 at SECOND_READING.jsonl line 2166; FAC-20261128-R1334 at SECOND_READING.jsonl line 2167; FAC-20261128-R1335 at SECOND_READING.jsonl line 2168; FAC-20261128-R1336 at SECOND_READING.jsonl line 2169; FAC-20261128-R1337 at SECOND_READING.jsonl line 2170; FAC-20261128-R1338 at SECOND_READING.jsonl line 2171; FAC-20261128-R1339 at SECOND_READING.jsonl line 2172; FAC-20261128-R1340 at SECOND_READING.jsonl line 2173; FAC-20261128-R1341 at SECOND_READING.jsonl line 2174; FAC-20261128-R1342 at SECOND_READING.jsonl line 2175; FAC-20261128-R1343 at SECOND_READING.jsonl line 2176; FAC-20261128-R1344 at SECOND_READING.jsonl line 2177; FAC-20261128-R1345 at SECOND_READING.jsonl line 2178; FAC-20261128-R1346 at SECOND_READING.jsonl line 2179; FAC-20261128-R1347 at SECOND_READING.jsonl line 2180; FAC-20261128-R1348 at SECOND_READING.jsonl line 2181; FAC-20261128-R1349 at SECOND_READING.jsonl line 2182; FAC-20261128-R1350 at SECOND_READING.jsonl line 2183; FAC-20261128-R1351 at SECOND_READING.jsonl line 2184; FAC-20261128-R1352 at SECOND_READING.jsonl line 2185; FAC-20261128-R1353 at SECOND_READING.jsonl line 2186; FAC-20261128-R1354 at SECOND_READING.jsonl line 2187; FAC-20261128-R1355 at SECOND_READING.jsonl line 2188; FAC-20261128-R1356 at SECOND_READING.jsonl line 2189; FAC-20261128-R1357 at SECOND_READING.jsonl line 2190; FAC-20261128-R1358 at SECOND_READING.jsonl line 2191; FAC-20261128-R1359 at SECOND_READING.jsonl line 2192; FAC-20261128-R1360 at SECOND_READING.jsonl line 2193; FAC-20261128-R1361 at SECOND_READING.jsonl line 2194; FAC-20261128-R1362 at SECOND_READING.jsonl line 2195; FAC-20261128-R1363 at SECOND_READING.jsonl line 2196; FAC-20261128-R1364 at SECOND_READING.jsonl line 2197; FAC-20261128-R1365 at SECOND_READING.jsonl line 2198; FAC-20261128-R1366 at SECOND_READING.jsonl line 2199; FAC-20261128-R1367 at SECOND_READING.jsonl line 2200; FAC-20261128-R1368 at SECOND_READING.jsonl line 2201; FAC-20261128-R1369 at SECOND_READING.jsonl line 2202; FAC-20261128-R1370 at SECOND_READING.jsonl line 2203; FAC-20261128-R1371 at SECOND_READING.jsonl line 2204; FAC-20261128-R1372 at SECOND_READING.jsonl line 2205; FAC-20261128-R1373 at SECOND_READING.jsonl line 2206; FAC-20261128-R1374 at SECOND_READING.jsonl line 2207; FAC-20261128-R1375 at SECOND_READING.jsonl line 2208; FAC-20261128-R1376 at SECOND_READING.jsonl line 2209; FAC-20261128-R1377 at SECOND_READING.jsonl line 2210; FAC-20261128-R1378 at SECOND_READING.jsonl line 2211; FAC-20261128-R1379 at SECOND_READING.jsonl line 2212; FAC-20261128-R1380 at SECOND_READING.jsonl line 2213; FAC-20261128-R1381 at SECOND_READING.jsonl line 2214; FAC-20261128-R1382 at SECOND_READING.jsonl line 2215; FAC-20261128-R1383 at SECOND_READING.jsonl line 2216; FAC-20261128-R1384 at SECOND_READING.jsonl line 2217; FAC-20261128-R2172 at SECOND_READING.jsonl line 2218; FAC-20261128-R2173 at SECOND_READING.jsonl line 2219; FAC-20261128-R2174 at SECOND_READING.jsonl line 2220; FAC-20261128-R2175 at SECOND_READING.jsonl line 2221; FAC-20261128-R2790 at SECOND_READING.jsonl line 2222; FAC-20261128-R2791 at SECOND_READING.jsonl line 2223; FAC-20261128-R2792 at SECOND_READING.jsonl line 2224; FAC-20261128-R2793 at SECOND_READING.jsonl line 2225; FAC-20261128-R2794 at SECOND_READING.jsonl line 2226; FAC-20261128-R2795 at SECOND_READING.jsonl line 2227; FAC-20261128-R3002 at SECOND_READING.jsonl line 2228; FAC-20261128-R3003 at SECOND_READING.jsonl line 2229.

Image locators supplied by the reader: `work/images_20261128/p252_band1.png`; `work/images_20261128/p252_band2.png`; `work/images_20261128/p252_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-252 END -->

### Printed page 253

- Scan: PDF page 58, scan idx 57; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2012-2079; `sources/french-corrected/fac_body.tex`, lines 2012-2079.
- English comparison: `sources/english/components/058_III_2_60_coherent_algebraic_sheaves.tex`, lines 48–88; `sources/english/components/059_III_3_61_complexes_Ck_and_C.tex`, lines 1–65.
- Visual reading: Full page and three enlarged bands, plus retained diagram and terminal-index crops. Checked eight diagram nodes, six horizontal arrows and exactly two downward beta arrows; restored Gothic A/F while retaining the printed italic L in the diplomatic upper row. Restored centered section heading, two genuine paragraphs, display side limits and the boundary continuation. Read all alternating indices, hats, signs and degrees; the English matches the corrected coefficient.
- Existing corrected-French entries: C0035 confirmed: italic upper-row L is the same sheaf as script L through the displayed beta evaluation maps. C0036 confirmed: printed terminal i_i corrected to i_q by the exterior-coefficient formula. T0034 membership repairs confirmed.
- New changes: {'as-printed/reading': 10, 'corrected/reading': 10, 'as-printed/structure': 4, 'corrected/structure': 4, 'as-printed/typesetting': 2, 'corrected/typesetting': 2, 'English/reading': 10}
- Completed: 2026-11-18 14:00:27 UTC.

<!-- FAC-CONTINUATION-PAGE-253 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2013-2079: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2013-2079: current printed-page marker block.
- `sources/english/components/058_III_2_60_coherent_algebraic_sheaves.tex`, lines 1-81: whole-component context; header locates printed pages 252-253.
- `sources/english/components/059_III_3_61_complexes_Ck_and_C.tex`, lines 1-125: whole-component context; header locates printed pages 253-254.

Reader page accounts (wording retained):

- 2026-11-28 04:52:43 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 57.

Confirmed C0035 and C0036 with explicit beta/cokernel and coefficient-extraction maps. Verified the complete diagram and small formula signs. Restored the missing English paragraph after the coboundary display.

Explicitly listed reviewed rows: 1385, 1386, 1387, 1388, 1389, 1390, 1391, 1392, 1393, 1394, 1395, 1396, 1397, 1398, 1399, 1400, 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411, 1412, 1413, 1414, 1415, 1416, 1417, 1418, 1419, 1420, 1421, 1422, 1423, 1424, 1425, 1426, 2176, 2177, 2178, 2179, 2180, 2181, 2796, 2797, 2798, 2799, 2800, 2801, 2802, 2803, 2804, 2805, 3004.

Latest row-verdict counts: confirmed 59.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1385, 1386, 1387, 1388, 1389, 1390, 1391, 1392, 1393, 1394, 1395, 1396, 1397, 1398, 1399, 1400, 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411, 1412, 1413, 1414, 1415, 1416, 1417, 1418, 1419, 1420, 1421, 1422, 1423, 1424, 1425, 1426, 2176, 2177, 2178, 2179, 2180, 2181, 2796, 2797, 2798, 2799, 2800, 2801, 2802, 2803, 2804, 2805, 3004: **confirmed**. 2026-11-28 04:52:43 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers read against full bands and enlarged diagram, coboundary, omega and sum details. Diagram has eight nodes, six horizontal arrows and exactly two downward beta arrows labelled at left. C0035 is confirmed: two plain top-row L symbols refer to the same script-L sheaves in the preceding presentation and in beta. C0036 is confirmed: the printed terminal i_i is replaced by i_q, the final bound index and differential-basis index. All other alphabets, side bounds, centered dots, short hat, product dot, arrow lengths, punctuation and paragraph repairs agree with the scan. Restored the missing English paragraph after the coboundary.

Exact event references: FAC-20261128-R1385 at SECOND_READING.jsonl line 2230; FAC-20261128-R1386 at SECOND_READING.jsonl line 2231; FAC-20261128-R1387 at SECOND_READING.jsonl line 2232; FAC-20261128-R1388 at SECOND_READING.jsonl line 2233; FAC-20261128-R1389 at SECOND_READING.jsonl line 2234; FAC-20261128-R1390 at SECOND_READING.jsonl line 2235; FAC-20261128-R1391 at SECOND_READING.jsonl line 2236; FAC-20261128-R1392 at SECOND_READING.jsonl line 2237; FAC-20261128-R1393 at SECOND_READING.jsonl line 2238; FAC-20261128-R1394 at SECOND_READING.jsonl line 2239; FAC-20261128-R1395 at SECOND_READING.jsonl line 2240; FAC-20261128-R1396 at SECOND_READING.jsonl line 2241; FAC-20261128-R1397 at SECOND_READING.jsonl line 2242; FAC-20261128-R1398 at SECOND_READING.jsonl line 2243; FAC-20261128-R1399 at SECOND_READING.jsonl line 2244; FAC-20261128-R1400 at SECOND_READING.jsonl line 2245; FAC-20261128-R1401 at SECOND_READING.jsonl line 2246; FAC-20261128-R1402 at SECOND_READING.jsonl line 2247; FAC-20261128-R1403 at SECOND_READING.jsonl line 2248; FAC-20261128-R1404 at SECOND_READING.jsonl line 2249; FAC-20261128-R1405 at SECOND_READING.jsonl line 2250; FAC-20261128-R1406 at SECOND_READING.jsonl line 2251; FAC-20261128-R1407 at SECOND_READING.jsonl line 2252; FAC-20261128-R1408 at SECOND_READING.jsonl line 2253; FAC-20261128-R1409 at SECOND_READING.jsonl line 2254; FAC-20261128-R1410 at SECOND_READING.jsonl line 2255; FAC-20261128-R1411 at SECOND_READING.jsonl line 2256; FAC-20261128-R1412 at SECOND_READING.jsonl line 2257; FAC-20261128-R1413 at SECOND_READING.jsonl line 2258; FAC-20261128-R1414 at SECOND_READING.jsonl line 2259; FAC-20261128-R1415 at SECOND_READING.jsonl line 2260; FAC-20261128-R1416 at SECOND_READING.jsonl line 2261; FAC-20261128-R1417 at SECOND_READING.jsonl line 2262; FAC-20261128-R1418 at SECOND_READING.jsonl line 2263; FAC-20261128-R1419 at SECOND_READING.jsonl line 2264; FAC-20261128-R1420 at SECOND_READING.jsonl line 2265; FAC-20261128-R1421 at SECOND_READING.jsonl line 2266; FAC-20261128-R1422 at SECOND_READING.jsonl line 2267; FAC-20261128-R1423 at SECOND_READING.jsonl line 2268; FAC-20261128-R1424 at SECOND_READING.jsonl line 2269; FAC-20261128-R1425 at SECOND_READING.jsonl line 2270; FAC-20261128-R1426 at SECOND_READING.jsonl line 2271; FAC-20261128-R2176 at SECOND_READING.jsonl line 2272; FAC-20261128-R2177 at SECOND_READING.jsonl line 2273; FAC-20261128-R2178 at SECOND_READING.jsonl line 2274; FAC-20261128-R2179 at SECOND_READING.jsonl line 2275; FAC-20261128-R2180 at SECOND_READING.jsonl line 2276; FAC-20261128-R2181 at SECOND_READING.jsonl line 2277; FAC-20261128-R2796 at SECOND_READING.jsonl line 2278; FAC-20261128-R2797 at SECOND_READING.jsonl line 2279; FAC-20261128-R2798 at SECOND_READING.jsonl line 2280; FAC-20261128-R2799 at SECOND_READING.jsonl line 2281; FAC-20261128-R2800 at SECOND_READING.jsonl line 2282; FAC-20261128-R2801 at SECOND_READING.jsonl line 2283; FAC-20261128-R2802 at SECOND_READING.jsonl line 2284; FAC-20261128-R2803 at SECOND_READING.jsonl line 2285; FAC-20261128-R2804 at SECOND_READING.jsonl line 2286; FAC-20261128-R2805 at SECOND_READING.jsonl line 2287; FAC-20261128-R3004 at SECOND_READING.jsonl line 2288.

Image locators supplied by the reader: `work/images_20261128/p253_band1.png`; `work/images_20261128/p253_band2.png`; `work/images_20261128/p253_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-044: diplomatic lines 2029-2029; corrected lines 2029-2029; original C IDs: FAC-FR-C0035.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "\\mathcal{"], ["", "}"], ["", "\\mathcal{"], ["", "}"]]
```

- FR-DIFF-045: diplomatic lines 2073-2073; corrected lines 2073-2073; original C IDs: FAC-FR-C0036.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["i", "q"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0035: confirmed. - Existing corrected-French entries: C0035 confirmed: italic upper-row L is the same sheaf as script L through the displayed beta evaluation maps. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 5375.

- FAC-FR-C0036: confirmed. C0036 confirmed: printed terminal i_i corrected to i_q by the exterior-coefficient formula. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 5375.

<!-- FAC-CONTINUATION-PAGE-253 END -->

### Printed page 254

- Scan: PDF page 59, scan idx 58; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2079-2123; `sources/french-corrected/fac_body.tex`, lines 2079-2123.
- English comparison: `sources/english/components/059_III_3_61_complexes_Ck_and_C.tex`, lines 66–123; `sources/english/components/060_III_3_62_computation_Hk_for_modules.tex`, lines 1–40.
- Visual reading: Full 400-dpi image and all enlarged bands. Checked transition indices h,k,l, degrees, all three cohomology arrows and primes, the alpha cocycle, generated and colon submodules, the four membership signs and homogeneous qualifications. Restored two indented paragraphs, the boundary continuation and the printed side limit. English inductive-limit terminology aligned with the glossary.
- Existing corrected-French entries: No original corrections. T0035 membership repairs confirmed.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'English/translation': 2}
- Completed: 2026-11-18 14:01:16 UTC.

<!-- FAC-CONTINUATION-PAGE-254 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2080-2124: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2080-2124: current printed-page marker block.
- `sources/english/components/059_III_3_61_complexes_Ck_and_C.tex`, lines 1-125: whole-component context; header locates printed pages 253-254.
- `sources/english/components/060_III_3_62_computation_Hk_for_modules.tex`, lines 1-149: whole-component context; header locates printed pages 254-256.

Reader page accounts (wording retained):

- 2026-11-28 04:53:19 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 58.

French layers coincide. Reversed two older inductive-limit choices under the supplied standard and restored the paragraph after the rho formula. All formula signs and remaining earlier rows confirmed.

Explicitly listed reviewed rows: 1427, 1428, 1429, 1430, 1431, 1432, 1433, 1434, 2182, 2183, 2184, 2185, 2806, 2807, 2808, 2809, 2810, 2811, 2812, 2813, 2814, 2815, 3005, 3006, 1435, 1436.

Latest row-verdict counts: amended 2; confirmed 24.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1427, 1428, 1429, 1430, 1431, 1432, 1433, 1434, 2182, 2183, 2184, 2185, 2806, 2807, 2808, 2809, 2810, 2811, 2812, 2813, 2814, 2815, 3005, 3006: **confirmed**. 2026-11-28 04:53:19 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers compared with full page and enlarged rho, limit, alpha and sum details. Confirmed h/k/l placement, h-k exponent, primes, short arrows, centered ellipses, final sequence without a period, side-positioned limit bound, and full-size inline sum. French layers coincide. The two direct-limit terms follow the newer standard via the identity quotient map; the paragraph after rho is restored.

Exact event references: FAC-20261128-R1427 at SECOND_READING.jsonl line 2289; FAC-20261128-R1428 at SECOND_READING.jsonl line 2290; FAC-20261128-R1429 at SECOND_READING.jsonl line 2291; FAC-20261128-R1430 at SECOND_READING.jsonl line 2292; FAC-20261128-R1431 at SECOND_READING.jsonl line 2293; FAC-20261128-R1432 at SECOND_READING.jsonl line 2294; FAC-20261128-R1433 at SECOND_READING.jsonl line 2295; FAC-20261128-R1434 at SECOND_READING.jsonl line 2296; FAC-20261128-R2182 at SECOND_READING.jsonl line 2297; FAC-20261128-R2183 at SECOND_READING.jsonl line 2298; FAC-20261128-R2184 at SECOND_READING.jsonl line 2299; FAC-20261128-R2185 at SECOND_READING.jsonl line 2300; FAC-20261128-R2806 at SECOND_READING.jsonl line 2301; FAC-20261128-R2807 at SECOND_READING.jsonl line 2302; FAC-20261128-R2808 at SECOND_READING.jsonl line 2303; FAC-20261128-R2809 at SECOND_READING.jsonl line 2304; FAC-20261128-R2810 at SECOND_READING.jsonl line 2305; FAC-20261128-R2811 at SECOND_READING.jsonl line 2306; FAC-20261128-R2812 at SECOND_READING.jsonl line 2307; FAC-20261128-R2813 at SECOND_READING.jsonl line 2308; FAC-20261128-R2814 at SECOND_READING.jsonl line 2309; FAC-20261128-R2815 at SECOND_READING.jsonl line 2310; FAC-20261128-R3005 at SECOND_READING.jsonl line 2311; FAC-20261128-R3006 at SECOND_READING.jsonl line 2312.

Image locators supplied by the reader: `work/images_20261128/p254_band1.png`; `work/images_20261128/p254_band2.png`; `work/images_20261128/p254_band3.png`.

- Rows 1435, 1436: **amended**. 2026-11-28 04:53:19 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The older glossary required inductive limit, but supplied STANDARDS_20261119b takes precedence and prescribes direct limit. Row 3005 records the reversal with the identity map of the same quotient construction.

Exact event references: FAC-20261128-R1435 at SECOND_READING.jsonl line 2313; FAC-20261128-R1436 at SECOND_READING.jsonl line 2314.

Image locators supplied by the reader: `work/images_20261128/p254_band1.png`; `work/images_20261128/p254_band2.png`; `work/images_20261128/p254_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-254 END -->

### Printed page 255

- Scan: PDF page 60, scan idx 59; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2124-2183; `sources/french-corrected/fac_body.tex`, lines 2124-2183.
- English comparison: `sources/english/components/060_III_3_62_computation_Hk_for_modules.tex`, lines 42–152 (through the r ≥ 1 clause of Corollary 3).
- Visual reading: Full image and all enlarged bands, including every index in the colon equality, exponents alpha/beta, sum bounds and transition map. Retained printed slash notation. Restored side limits and two indented paragraphs. Found AUD-M255-R0: the top-degree quotient/basis and Corollary 1 omit the r ≥ 1 restriction; the exact r=0 complex gives a counterexample. Corrected French and English now state the justified range; the diplomatic layer retains all printed assertions. Corollary 2 remains true, and its missing r=0 argument is recorded separately.
- Existing corrected-French entries: None on this page.
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2, 'as-printed/typesetting': 2, 'corrected/typesetting': 2, 'corrected/misprint of the original': 4, 'English/translation': 4}
- Completed: 2026-11-18 14:02:40 UTC.

<!-- FAC-CONTINUATION-PAGE-255 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2125-2184: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2125-2184: current printed-page marker block.
- `sources/english/components/060_III_3_62_computation_Hk_for_modules.tex`, lines 1-149: whole-component context; header locates printed pages 254-256.

Reader page accounts (wording retained):

- 2026-11-28 04:54:31 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 59.

Confirmed four corrected-French r>=1 restrictions and their English counterparts by the explicit r=0 counterexample and last-differential calculation. All scan signs confirmed. Restored one missing English paragraph boundary.

Explicitly listed reviewed rows: 1437, 1438, 1439, 1440, 1441, 1442, 1443, 1444, 1445, 1446, 1447, 1448, 1449, 1450, 1451, 1452, 2186, 2187, 2188, 2189, 2190, 2191, 2816, 2817, 2818, 2819, 2820, 2821, 2822, 2823, 2824, 3007.

Latest row-verdict counts: confirmed 32.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1437, 1438, 1439, 1440, 1441, 1442, 1443, 1444, 1445, 1446, 1447, 1448, 1449, 1450, 1451, 1452, 2186, 2187, 2188, 2189, 2190, 2191, 2816, 2817, 2818, 2819, 2820, 2821, 2822, 2823, 2824, 3007: **confirmed**. 2026-11-28 04:54:31 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers compared with the complete bands and enlarged Proposition 2(c), quotient, Corollary 1 and monomial-transition details. Confirmed side-positioned bounds, centered ellipses, colon ideal, all alpha/beta indices and h/k exponents, slash quotient/product notation and short arrows. The r>=1 restrictions in the corrected and English layers are mathematically justified by the rechecked r=0 counterexample and the explicit last-differential image. Corollary 2 itself remains valid for r=0 via its scalar-coordinate basis map, supplied in notes. Restored the missing English paragraph after the beta conditions.

Exact event references: FAC-20261128-R1437 at SECOND_READING.jsonl line 2315; FAC-20261128-R1438 at SECOND_READING.jsonl line 2316; FAC-20261128-R1439 at SECOND_READING.jsonl line 2317; FAC-20261128-R1440 at SECOND_READING.jsonl line 2318; FAC-20261128-R1441 at SECOND_READING.jsonl line 2319; FAC-20261128-R1442 at SECOND_READING.jsonl line 2320; FAC-20261128-R1443 at SECOND_READING.jsonl line 2321; FAC-20261128-R1444 at SECOND_READING.jsonl line 2322; FAC-20261128-R1445 at SECOND_READING.jsonl line 2323; FAC-20261128-R1446 at SECOND_READING.jsonl line 2324; FAC-20261128-R1447 at SECOND_READING.jsonl line 2325; FAC-20261128-R1448 at SECOND_READING.jsonl line 2326; FAC-20261128-R1449 at SECOND_READING.jsonl line 2327; FAC-20261128-R1450 at SECOND_READING.jsonl line 2328; FAC-20261128-R1451 at SECOND_READING.jsonl line 2329; FAC-20261128-R1452 at SECOND_READING.jsonl line 2330; FAC-20261128-R2186 at SECOND_READING.jsonl line 2331; FAC-20261128-R2187 at SECOND_READING.jsonl line 2332; FAC-20261128-R2188 at SECOND_READING.jsonl line 2333; FAC-20261128-R2189 at SECOND_READING.jsonl line 2334; FAC-20261128-R2190 at SECOND_READING.jsonl line 2335; FAC-20261128-R2191 at SECOND_READING.jsonl line 2336; FAC-20261128-R2816 at SECOND_READING.jsonl line 2337; FAC-20261128-R2817 at SECOND_READING.jsonl line 2338; FAC-20261128-R2818 at SECOND_READING.jsonl line 2339; FAC-20261128-R2819 at SECOND_READING.jsonl line 2340; FAC-20261128-R2820 at SECOND_READING.jsonl line 2341; FAC-20261128-R2821 at SECOND_READING.jsonl line 2342; FAC-20261128-R2822 at SECOND_READING.jsonl line 2343; FAC-20261128-R2823 at SECOND_READING.jsonl line 2344; FAC-20261128-R2824 at SECOND_READING.jsonl line 2345; FAC-20261128-R3007 at SECOND_READING.jsonl line 2346.

Image locators supplied by the reader: `work/images_20261128/p255_band1.png`; `work/images_20261128/p255_band2.png`; `work/images_20261128/p255_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-046: diplomatic lines 2150-2150; corrected lines 2150-2150; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", " \\textit{Pour $r \\geqq 1$,}"]]
```

- FR-DIFF-047: diplomatic lines 2152-2152; corrected lines 2152-2152; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", "$r \\geqq 1$ et "]]
```

- FR-DIFF-048: diplomatic lines 2167-2167; corrected lines 2167-2167; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", " $r \\geqq 1$ et"]]
```

- FR-DIFF-049: diplomatic lines 2178-2178; corrected lines 2178-2178; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", " \\geqq 1"]]
```

<!-- FAC-CONTINUATION-PAGE-255 END -->

### Printed page 256

- Scan: PDF page 61, scan idx 60; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2184-2254; `sources/french-corrected/fac_body.tex`, lines 2184-2254.
- English comparison: `sources/english/components/060_III_3_62_computation_Hk_for_modules.tex`, lines 152–162 (from the n ≥ 0 clause); `sources/english/components/061_III_3_63_general_properties_Hq_M.tex`, lines 1–91.
- Visual reading: Full page and three enlarged bands: checked the two binomial expressions, all bounds, both ten-node thirteen-arrow ladders, primes, zero superscripts and left-side alpha labels. Restored full-size inline binomials, one paragraph and label positions; the boundary continuation was already correct. Added the necessary r ≥ 1 restriction to the top-dimension clause in corrected French/English, with the exact scalar-coordinate isomorphism for r=0 recorded separately.
- Existing corrected-French entries: C0037 confirmed: printed L_n lacks the 0 required by the degree-n sequence of L^0 and its alpha target.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'as-printed/typesetting': 3, 'corrected/typesetting': 3, 'corrected/misprint of the original': 1, 'English/translation': 1}
- Completed: 2026-11-18 14:04:14 UTC.

Process note at p256: a boundary-join assertion found no inserted break because this marker already continued the paragraph correctly. The queued render and source packet for p257 ran before p256 completion; no p257 scan image was viewed. Completed the remaining p256 edits and record before any p257 image inspection. Subsequent command batches use fail-fast execution.

<!-- FAC-CONTINUATION-PAGE-256 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2185-2252: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2185-2252: current printed-page marker block.
- `sources/english/components/060_III_3_62_computation_Hk_for_modules.tex`, lines 1-149: whole-component context; header locates printed pages 254-256.
- `sources/english/components/061_III_3_63_general_properties_Hq_M.tex`, lines 1-96: whole-component context; header locates printed pages 256-257.

Reader page accounts (wording retained):

- 2026-11-28 04:57:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 60.

Confirmed original corrections C0037 and AUD-M256-R0, all ladder arrows and labels, large inline binomials and printed binômial. Restored English cf. and one paragraph boundary.

Explicitly listed reviewed rows: 1453, 1454, 1455, 1456, 1457, 1458, 1459, 1460, 1461, 1462, 2192, 2193, 2194, 2825, 2826, 2827, 3008, 3009.

Latest row-verdict counts: confirmed 18.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1453, 1454, 1455, 1456, 1457, 1458, 1459, 1460, 1461, 1462, 2192, 2193, 2194, 2825, 2826, 2827, 3008, 3009: **confirmed**. 2026-11-28 04:57:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete 400-dpi page bands and enlarged binomial, cf. reference and both ladders read against all layers. Full inline binomial size, printed binômial, Sup, all indices/exponents, arrows and left alpha labels confirmed. First and second ladders each have ten nodes and thirteen arrows. C0037 L_n^0 is justified by the short exact sequence N to L^0 to M and alpha of that same graded module; the scan omits superscript 0 only at that node. The r>=1 restriction on the top-cohomology dimension is confirmed by the explicit degree-zero calculation recorded below. The English cf. and short-exact-sequence paragraph are restored; expansion of i.e. is retained as existing English style.

Exact event references: FAC-20261128-R1453 at SECOND_READING.jsonl line 2347; FAC-20261128-R1454 at SECOND_READING.jsonl line 2348; FAC-20261128-R1455 at SECOND_READING.jsonl line 2349; FAC-20261128-R1456 at SECOND_READING.jsonl line 2350; FAC-20261128-R1457 at SECOND_READING.jsonl line 2351; FAC-20261128-R1458 at SECOND_READING.jsonl line 2352; FAC-20261128-R1459 at SECOND_READING.jsonl line 2353; FAC-20261128-R1460 at SECOND_READING.jsonl line 2354; FAC-20261128-R1461 at SECOND_READING.jsonl line 2355; FAC-20261128-R1462 at SECOND_READING.jsonl line 2356; FAC-20261128-R2192 at SECOND_READING.jsonl line 2357; FAC-20261128-R2193 at SECOND_READING.jsonl line 2358; FAC-20261128-R2194 at SECOND_READING.jsonl line 2359; FAC-20261128-R2825 at SECOND_READING.jsonl line 2360; FAC-20261128-R2826 at SECOND_READING.jsonl line 2361; FAC-20261128-R2827 at SECOND_READING.jsonl line 2362; FAC-20261128-R3008 at SECOND_READING.jsonl line 2363; FAC-20261128-R3009 at SECOND_READING.jsonl line 2364.

Image locators supplied by the reader: `work/images_20261128/p256_band1.png`; `work/images_20261128/p256_band2.png`; `work/images_20261128/p256_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-050: diplomatic lines 2186-2186; corrected lines 2186-2186; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", ", pour $r \\geqq 1$,"]]
```

- FR-DIFF-051: diplomatic lines 2239-2239; corrected lines 2239-2239; original C IDs: FAC-FR-C0037.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "^0"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0037: confirmed. - Existing corrected-French entries: C0037 confirmed: printed L_n lacks the 0 required by the degree-n sequence of L^0 and its alpha target. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 5666.

<!-- FAC-CONTINUATION-PAGE-256 END -->

### Printed page 257

- Scan: PDF page 62, scan idx 61; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2252-2294; `sources/french-corrected/fac_body.tex`, lines 2252-2294.
- English comparison: `sources/english/components/061_III_3_63_general_properties_Hq_M.tex`, lines 92–95 after deletion; `sources/english/components/062_III_3_64_comparison_cohomology_groups.tex`, lines 1–97 through the points-of clause.
- Visual reading: Full 400-dpi image and all enlarged bands: all iota/rho indices, homogeneous products, exactness references and eight nodes/ten arrows checked. Restored Gothic A/C, run-in heading and boundary continuation, preserved the running title in a comment, removed an English editorial addition, and aligned inductive-limit terminology.
- Existing corrected-French entries: No original corrections on this page. T0036 allons and the three p257 membership signs confirmed; its remaining membership sign is on p258.
- New changes: {'as-printed/reading': 11, 'corrected/reading': 11, 'as-printed/structure': 3, 'corrected/structure': 3, 'English/translation': 2, 'English/reading': 19}
- Completed: 2026-11-18 14:05:17 UTC.

<!-- FAC-CONTINUATION-PAGE-257 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2253-2293: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2253-2293: current printed-page marker block.
- `sources/english/components/061_III_3_63_general_properties_Hq_M.tex`, lines 1-96: whole-component context; header locates printed pages 256-257.
- `sources/english/components/062_III_3_64_comparison_cohomology_groups.tex`, lines 1-127: whole-component context; header locates printed pages 257-258.

Reader page accounts (wording retained):

- 2026-11-28 04:58:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 61.

All scan typography and comparison-map signs confirmed. Standard direct limit restores the earlier English term; removed extra heading paragraph and lower-cased the continuation after a diagram semicolon.

Explicitly listed reviewed rows: 1463, 1464, 1465, 1466, 1467, 1468, 1469, 1470, 1471, 1472, 1473, 1474, 1475, 1476, 1477, 1478, 1479, 1480, 1481, 1482, 1483, 1484, 1485, 1486, 1487, 1488, 1489, 1490, 1491, 1492, 1493, 1494, 1495, 1496, 1497, 1498, 1499, 1500, 1501, 1502, 1503, 1504, 1505, 1506, 1507, 1508, 1509, 1510, 2195, 2196, 2197, 2828, 2829, 2830, 2831, 2832, 2833, 3010, 3011, 3012, 1511.

Latest row-verdict counts: amended 1; confirmed 60.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1463, 1464, 1465, 1466, 1467, 1468, 1469, 1470, 1471, 1472, 1473, 1474, 1475, 1476, 1477, 1478, 1479, 1480, 1481, 1482, 1483, 1484, 1485, 1486, 1487, 1488, 1489, 1490, 1491, 1492, 1493, 1494, 1495, 1496, 1497, 1498, 1499, 1500, 1501, 1502, 1503, 1504, 1505, 1506, 1507, 1508, 1509, 1510, 2195, 2196, 2197, 2828, 2829, 2830, 2831, 2832, 2833, 3010, 3011, 3012: **confirmed**. 2026-11-28 04:58:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three complete image bands and enlarged heading, homogeneous fraction, iota relation and full ladder compared with French and English. Confirmed Gothic A/C/U, membership signs, all q/k/h and terminal indices, centered tuple dots, short inline arrows, the run-in heading, suppressed running head and continuous opening sentence. Ladder has eight nodes, ten arrows and three left iota labels; fourth downward arrow unlabelled. Removed editorial explanation remains outside author text. English direct limit follows the binding standard with identity of the underlying directed-system quotient.

Exact event references: FAC-20261128-R1463 at SECOND_READING.jsonl line 2365; FAC-20261128-R1464 at SECOND_READING.jsonl line 2366; FAC-20261128-R1465 at SECOND_READING.jsonl line 2367; FAC-20261128-R1466 at SECOND_READING.jsonl line 2368; FAC-20261128-R1467 at SECOND_READING.jsonl line 2369; FAC-20261128-R1468 at SECOND_READING.jsonl line 2370; FAC-20261128-R1469 at SECOND_READING.jsonl line 2371; FAC-20261128-R1470 at SECOND_READING.jsonl line 2372; FAC-20261128-R1471 at SECOND_READING.jsonl line 2373; FAC-20261128-R1472 at SECOND_READING.jsonl line 2374; FAC-20261128-R1473 at SECOND_READING.jsonl line 2375; FAC-20261128-R1474 at SECOND_READING.jsonl line 2376; FAC-20261128-R1475 at SECOND_READING.jsonl line 2377; FAC-20261128-R1476 at SECOND_READING.jsonl line 2378; FAC-20261128-R1477 at SECOND_READING.jsonl line 2379; FAC-20261128-R1478 at SECOND_READING.jsonl line 2380; FAC-20261128-R1479 at SECOND_READING.jsonl line 2381; FAC-20261128-R1480 at SECOND_READING.jsonl line 2382; FAC-20261128-R1481 at SECOND_READING.jsonl line 2383; FAC-20261128-R1482 at SECOND_READING.jsonl line 2384; FAC-20261128-R1483 at SECOND_READING.jsonl line 2385; FAC-20261128-R1484 at SECOND_READING.jsonl line 2386; FAC-20261128-R1485 at SECOND_READING.jsonl line 2387; FAC-20261128-R1486 at SECOND_READING.jsonl line 2388; FAC-20261128-R1487 at SECOND_READING.jsonl line 2389; FAC-20261128-R1488 at SECOND_READING.jsonl line 2390; FAC-20261128-R1489 at SECOND_READING.jsonl line 2391; FAC-20261128-R1490 at SECOND_READING.jsonl line 2392; FAC-20261128-R1491 at SECOND_READING.jsonl line 2393; FAC-20261128-R1492 at SECOND_READING.jsonl line 2394; FAC-20261128-R1493 at SECOND_READING.jsonl line 2395; FAC-20261128-R1494 at SECOND_READING.jsonl line 2396; FAC-20261128-R1495 at SECOND_READING.jsonl line 2397; FAC-20261128-R1496 at SECOND_READING.jsonl line 2398; FAC-20261128-R1497 at SECOND_READING.jsonl line 2399; FAC-20261128-R1498 at SECOND_READING.jsonl line 2400; FAC-20261128-R1499 at SECOND_READING.jsonl line 2401; FAC-20261128-R1500 at SECOND_READING.jsonl line 2402; FAC-20261128-R1501 at SECOND_READING.jsonl line 2403; FAC-20261128-R1502 at SECOND_READING.jsonl line 2404; FAC-20261128-R1503 at SECOND_READING.jsonl line 2405; FAC-20261128-R1504 at SECOND_READING.jsonl line 2406; FAC-20261128-R1505 at SECOND_READING.jsonl line 2407; FAC-20261128-R1506 at SECOND_READING.jsonl line 2408; FAC-20261128-R1507 at SECOND_READING.jsonl line 2409; FAC-20261128-R1508 at SECOND_READING.jsonl line 2410; FAC-20261128-R1509 at SECOND_READING.jsonl line 2411; FAC-20261128-R1510 at SECOND_READING.jsonl line 2412; FAC-20261128-R2195 at SECOND_READING.jsonl line 2413; FAC-20261128-R2196 at SECOND_READING.jsonl line 2414; FAC-20261128-R2197 at SECOND_READING.jsonl line 2415; FAC-20261128-R2828 at SECOND_READING.jsonl line 2416; FAC-20261128-R2829 at SECOND_READING.jsonl line 2417; FAC-20261128-R2830 at SECOND_READING.jsonl line 2418; FAC-20261128-R2831 at SECOND_READING.jsonl line 2419; FAC-20261128-R2832 at SECOND_READING.jsonl line 2420; FAC-20261128-R2833 at SECOND_READING.jsonl line 2421; FAC-20261128-R3010 at SECOND_READING.jsonl line 2422; FAC-20261128-R3011 at SECOND_READING.jsonl line 2423; FAC-20261128-R3012 at SECOND_READING.jsonl line 2424.

Image locators supplied by the reader: `work/images_20261128/p257_band1.png`; `work/images_20261128/p257_band2.png`; `work/images_20261128/p257_band3.png`.

- Rows 1511: **amended**. 2026-11-28 04:58:06 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The previous glossary choice inductive limit is superseded by the binding standard direct limit; row 3010 records the exact unchanged directed-system datum and identity map.

Exact event references: FAC-20261128-R1511 at SECOND_READING.jsonl line 2425.

Image locators supplied by the reader: `work/images_20261128/p257_band1.png`; `work/images_20261128/p257_band2.png`; `work/images_20261128/p257_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-257 END -->

### Printed page 258

- Scan: PDF page 63, scan idx 62; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2293-2329; `sources/french-corrected/fac_body.tex`, lines 2293-2329.
- English comparison: `sources/english/components/062_III_3_64_comparison_cohomology_groups.tex`, lines 97–136 from K^(r+1); `sources/english/components/063_III_3_65_applications.tex`, lines 1–78.
- Visual reading: Full image and enlarged bands checked every numerator degree, both inverse composites, Proposition 5 alpha identification, Proposition 6 triangle identity and Proposition 7 ranges. Restored Gothic A/C, one paragraph, full-height binomial and the opening continuation. Preserved the author running head as a comment. The same r=0 counterexample requires the top-dimension and attached basis restriction in Proposition 8, entered only in corrected French and English.
- Existing corrected-French entries: No inherited original corrections. The remaining T0036 membership sign f in the alternating cochain complex is confirmed.
- New changes: {'as-printed/reading': 8, 'corrected/reading': 8, 'as-printed/structure': 3, 'corrected/structure': 3, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'English/reading': 25, 'corrected/misprint of the original': 1, 'English/translation': 1}
- Completed: 2026-11-18 14:06:21 UTC.

<!-- FAC-CONTINUATION-PAGE-258 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2294-2330: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2294-2330: current printed-page marker block.
- `sources/english/components/062_III_3_64_comparison_cohomology_groups.tex`, lines 1-127: whole-component context; header locates printed pages 257-258.
- `sources/english/components/063_III_3_65_applications.tex`, lines 1-92: whole-component context; header locates printed pages 258-259.

Reader page accounts (wording retained):

- 2026-11-28 04:58:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 62.

All existing scan corrections confirmed; original Proposition 8 requires r>=1 for its top-degree dimension and basis assertion. Rechecked the explicit inverse to the cochain comparison map. No further source changes.

Explicitly listed reviewed rows: 1512, 1513, 1514, 1515, 1516, 1517, 1518, 1519, 1520, 1521, 1522, 1523, 1524, 1525, 1526, 1527, 1528, 1529, 1530, 1531, 1532, 1533, 1534, 1535, 1536, 1537, 1538, 1539, 1540, 1541, 1542, 1543, 1544, 1545, 1546, 1547, 1548, 1549, 1550, 1551, 1552, 1553, 1554, 1555, 1556, 1557, 1558, 1559, 1560, 1561, 1562, 2198, 2199, 2200, 2201, 2834, 2835, 2836, 2837, 2838.

Latest row-verdict counts: confirmed 60.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1512, 1513, 1514, 1515, 1516, 1517, 1518, 1519, 1520, 1521, 1522, 1523, 1524, 1525, 1526, 1527, 1528, 1529, 1530, 1531, 1532, 1533, 1534, 1535, 1536, 1537, 1538, 1539, 1540, 1541, 1542, 1543, 1544, 1545, 1546, 1547, 1548, 1549, 1550, 1551, 1552, 1553, 1554, 1555, 1556, 1557, 1558, 1559, 1560, 1561, 1562, 2198, 2199, 2200, 2201, 2834, 2835, 2836, 2837, 2838: **confirmed**. 2026-11-28 04:58:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers read against complete 400-dpi bands and enlarged homogeneous fraction, nu, alpha-beta composite and binomial. Confirmed Gothic A/C/F/U versus script O, primed H, short arrows including both labelled inline arrows, slash fraction, all degree/shift indices, running-head omission and paragraph after nu. The r>=1 correction in Proposition 8 agrees with the separate P^0 calculation; author text and English remain otherwise unchanged.

Exact event references: FAC-20261128-R1512 at SECOND_READING.jsonl line 2426; FAC-20261128-R1513 at SECOND_READING.jsonl line 2427; FAC-20261128-R1514 at SECOND_READING.jsonl line 2428; FAC-20261128-R1515 at SECOND_READING.jsonl line 2429; FAC-20261128-R1516 at SECOND_READING.jsonl line 2430; FAC-20261128-R1517 at SECOND_READING.jsonl line 2431; FAC-20261128-R1518 at SECOND_READING.jsonl line 2432; FAC-20261128-R1519 at SECOND_READING.jsonl line 2433; FAC-20261128-R1520 at SECOND_READING.jsonl line 2434; FAC-20261128-R1521 at SECOND_READING.jsonl line 2435; FAC-20261128-R1522 at SECOND_READING.jsonl line 2436; FAC-20261128-R1523 at SECOND_READING.jsonl line 2437; FAC-20261128-R1524 at SECOND_READING.jsonl line 2438; FAC-20261128-R1525 at SECOND_READING.jsonl line 2439; FAC-20261128-R1526 at SECOND_READING.jsonl line 2440; FAC-20261128-R1527 at SECOND_READING.jsonl line 2441; FAC-20261128-R1528 at SECOND_READING.jsonl line 2442; FAC-20261128-R1529 at SECOND_READING.jsonl line 2443; FAC-20261128-R1530 at SECOND_READING.jsonl line 2444; FAC-20261128-R1531 at SECOND_READING.jsonl line 2445; FAC-20261128-R1532 at SECOND_READING.jsonl line 2446; FAC-20261128-R1533 at SECOND_READING.jsonl line 2447; FAC-20261128-R1534 at SECOND_READING.jsonl line 2448; FAC-20261128-R1535 at SECOND_READING.jsonl line 2449; FAC-20261128-R1536 at SECOND_READING.jsonl line 2450; FAC-20261128-R1537 at SECOND_READING.jsonl line 2451; FAC-20261128-R1538 at SECOND_READING.jsonl line 2452; FAC-20261128-R1539 at SECOND_READING.jsonl line 2453; FAC-20261128-R1540 at SECOND_READING.jsonl line 2454; FAC-20261128-R1541 at SECOND_READING.jsonl line 2455; FAC-20261128-R1542 at SECOND_READING.jsonl line 2456; FAC-20261128-R1543 at SECOND_READING.jsonl line 2457; FAC-20261128-R1544 at SECOND_READING.jsonl line 2458; FAC-20261128-R1545 at SECOND_READING.jsonl line 2459; FAC-20261128-R1546 at SECOND_READING.jsonl line 2460; FAC-20261128-R1547 at SECOND_READING.jsonl line 2461; FAC-20261128-R1548 at SECOND_READING.jsonl line 2462; FAC-20261128-R1549 at SECOND_READING.jsonl line 2463; FAC-20261128-R1550 at SECOND_READING.jsonl line 2464; FAC-20261128-R1551 at SECOND_READING.jsonl line 2465; FAC-20261128-R1552 at SECOND_READING.jsonl line 2466; FAC-20261128-R1553 at SECOND_READING.jsonl line 2467; FAC-20261128-R1554 at SECOND_READING.jsonl line 2468; FAC-20261128-R1555 at SECOND_READING.jsonl line 2469; FAC-20261128-R1556 at SECOND_READING.jsonl line 2470; FAC-20261128-R1557 at SECOND_READING.jsonl line 2471; FAC-20261128-R1558 at SECOND_READING.jsonl line 2472; FAC-20261128-R1559 at SECOND_READING.jsonl line 2473; FAC-20261128-R1560 at SECOND_READING.jsonl line 2474; FAC-20261128-R1561 at SECOND_READING.jsonl line 2475; FAC-20261128-R1562 at SECOND_READING.jsonl line 2476; FAC-20261128-R2198 at SECOND_READING.jsonl line 2477; FAC-20261128-R2199 at SECOND_READING.jsonl line 2478; FAC-20261128-R2200 at SECOND_READING.jsonl line 2479; FAC-20261128-R2201 at SECOND_READING.jsonl line 2480; FAC-20261128-R2834 at SECOND_READING.jsonl line 2481; FAC-20261128-R2835 at SECOND_READING.jsonl line 2482; FAC-20261128-R2836 at SECOND_READING.jsonl line 2483; FAC-20261128-R2837 at SECOND_READING.jsonl line 2484; FAC-20261128-R2838 at SECOND_READING.jsonl line 2485.

Image locators supplied by the reader: `work/images_20261128/p258_band1.png`; `work/images_20261128/p258_band2.png`; `work/images_20261128/p258_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-052: diplomatic lines 2330-2330; corrected lines 2330-2330; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", ", pour $r \\geqq 1$,"]]
```

<!-- FAC-CONTINUATION-PAGE-258 END -->

### Printed page 259

- Scan: PDF page 64, scan idx 63; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2330-2367; `sources/french-corrected/fac_body.tex`, lines 2330-2367.
- English comparison: `sources/english/components/063_III_3_65_applications.tex`, lines 79–100; `sources/english/components/064_III_3_66_coherent_sheaves_projective_varieties.tex`, lines 1–76.
- Visual reading: Full image and three enlarged bands read against both French layers and the aligned English. Restored Gothic A, run-in heading 66, one genuine paragraph; the continued Proposition 8 paragraph was already joined. Checked the basis exponents, transition ratio, tensor twist, support extension, both theorem bounds, and negative exponent in the K* action. The historical conjecture is retained as the author wrote it; English principal bundle follows the supplied glossary.
- Existing corrected-French entries: No inherited original correction. All three T0037 membership readings, x in V, lambda in K*, and mu in K, are confirmed.
- New changes: {'as-printed/reading': 1, 'corrected/reading': 1, 'as-printed/structure': 2, 'corrected/structure': 2, 'English/reading': 25, 'English/translation': 1}
- Completed: 2026-11-18 14:10:16 UTC.

<!-- FAC-CONTINUATION-PAGE-259 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2331-2367: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2331-2367: current printed-page marker block.
- `sources/english/components/063_III_3_65_applications.tex`, lines 1-92: whole-component context; header locates printed pages 258-259.
- `sources/english/components/064_III_3_66_coherent_sheaves_projective_varieties.tex`, lines 1-91: whole-component context; header locates printed pages 259-260.

Reader page accounts (wording retained):

- 2026-11-28 04:59:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 63.

All existing readings confirmed. Restored English paragraph and run-in heading boundaries plus author emphasis in the embedding-dependence remark; principal bundle terminology retains identical data.

Explicitly listed reviewed rows: 1563, 1564, 1565, 1566, 1567, 1568, 1569, 1570, 1571, 1572, 1573, 1574, 1575, 1576, 1577, 1578, 1579, 1580, 1581, 1582, 1583, 1584, 1585, 1586, 1587, 1588, 1589, 1590, 1591, 1592, 1593, 1594, 2202, 2203, 2204, 2839, 3013, 3014, 3015.

Latest row-verdict counts: confirmed 39.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1563, 1564, 1565, 1566, 1567, 1568, 1569, 1570, 1571, 1572, 1573, 1574, 1575, 1576, 1577, 1578, 1579, 1580, 1581, 1582, 1583, 1584, 1585, 1586, 1587, 1588, 1589, 1590, 1591, 1592, 1593, 1594, 2202, 2203, 2204, 2839, 3013, 3014, 3015: **confirmed**. 2026-11-28 04:59:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete bands and enlarged basis, transition functions, remark emphasis and action read. Confirmed side-positioned sum bounds i=0/i=r, every beta exponent, slash fractions, Gothic F/A/U, script O, prime placement, x,V stalk index and negative action exponent. Principal bundle names precisely the same P=pi^{-1}(V), projection P to V and K-star action, with identity isomorphism on P and V; no mathematical object changes. Restored English basis paragraph, run-in heading and printed emphasis. The historical conjectural sentence is faithfully transcribed, without endorsement as a new claim.

Exact event references: FAC-20261128-R1563 at SECOND_READING.jsonl line 2486; FAC-20261128-R1564 at SECOND_READING.jsonl line 2487; FAC-20261128-R1565 at SECOND_READING.jsonl line 2488; FAC-20261128-R1566 at SECOND_READING.jsonl line 2489; FAC-20261128-R1567 at SECOND_READING.jsonl line 2490; FAC-20261128-R1568 at SECOND_READING.jsonl line 2491; FAC-20261128-R1569 at SECOND_READING.jsonl line 2492; FAC-20261128-R1570 at SECOND_READING.jsonl line 2493; FAC-20261128-R1571 at SECOND_READING.jsonl line 2494; FAC-20261128-R1572 at SECOND_READING.jsonl line 2495; FAC-20261128-R1573 at SECOND_READING.jsonl line 2496; FAC-20261128-R1574 at SECOND_READING.jsonl line 2497; FAC-20261128-R1575 at SECOND_READING.jsonl line 2498; FAC-20261128-R1576 at SECOND_READING.jsonl line 2499; FAC-20261128-R1577 at SECOND_READING.jsonl line 2500; FAC-20261128-R1578 at SECOND_READING.jsonl line 2501; FAC-20261128-R1579 at SECOND_READING.jsonl line 2502; FAC-20261128-R1580 at SECOND_READING.jsonl line 2503; FAC-20261128-R1581 at SECOND_READING.jsonl line 2504; FAC-20261128-R1582 at SECOND_READING.jsonl line 2505; FAC-20261128-R1583 at SECOND_READING.jsonl line 2506; FAC-20261128-R1584 at SECOND_READING.jsonl line 2507; FAC-20261128-R1585 at SECOND_READING.jsonl line 2508; FAC-20261128-R1586 at SECOND_READING.jsonl line 2509; FAC-20261128-R1587 at SECOND_READING.jsonl line 2510; FAC-20261128-R1588 at SECOND_READING.jsonl line 2511; FAC-20261128-R1589 at SECOND_READING.jsonl line 2512; FAC-20261128-R1590 at SECOND_READING.jsonl line 2513; FAC-20261128-R1591 at SECOND_READING.jsonl line 2514; FAC-20261128-R1592 at SECOND_READING.jsonl line 2515; FAC-20261128-R1593 at SECOND_READING.jsonl line 2516; FAC-20261128-R1594 at SECOND_READING.jsonl line 2517; FAC-20261128-R2202 at SECOND_READING.jsonl line 2518; FAC-20261128-R2203 at SECOND_READING.jsonl line 2519; FAC-20261128-R2204 at SECOND_READING.jsonl line 2520; FAC-20261128-R2839 at SECOND_READING.jsonl line 2521; FAC-20261128-R3013 at SECOND_READING.jsonl line 2522; FAC-20261128-R3014 at SECOND_READING.jsonl line 2523; FAC-20261128-R3015 at SECOND_READING.jsonl line 2524.

Image locators supplied by the reader: `work/images_20261128/p259_band1.png`; `work/images_20261128/p259_band2.png`; `work/images_20261128/p259_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-259 END -->

### Printed page 260

- Scan: PDF page 65, scan idx 64; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2368-2387; `sources/french-corrected/fac_body.tex`, lines 2368-2387.
- English comparison: `sources/english/components/064_III_3_66_coherent_sheaves_projective_varieties.tex`, lines 78–96; `sources/english/components/065_III_3_67_supplement.tex`, lines 1–93 through the final incomplete sentence.
- Visual reading: Full page and all three enlarged bands compared. Restored Gothic A/C/S, bold Z, the full-height inline sum, run-in heading 67, and glossary bundle. Checked all degree shifts, natural signs, factors, subtraction order, and the descent proof. Removed two explanatory additions from the English after separately checking the intermediate inferences.
- Existing corrected-French entries: FAC-FR-C0038 is withdrawn: the printed feminine nulle agrees with une section in the same sentence. The corrected layer returns to nulle. T0038 membership signs on this page are confirmed; its continuation is checked on p261.
- New changes: {'as-printed/reading': 4, 'corrected/reading': 5, 'as-printed/structure': 1, 'corrected/structure': 1, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'English/reading': 12, 'English/translation': 4}
- Completed: 2026-11-18 14:12:04 UTC.

<!-- FAC-CONTINUATION-PAGE-260 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2368-2386: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2368-2386: current printed-page marker block.
- `sources/english/components/064_III_3_66_coherent_sheaves_projective_varieties.tex`, lines 1-91: whole-component context; header locates printed pages 259-260.
- `sources/english/components/065_III_3_67_supplement.tex`, lines 1-95: whole-component context; header locates printed pages 260-261.

Reader page accounts (wording retained):

- 2026-11-28 05:00:48 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 64.

C0038 remains withdrawn: retain printed nulle with antecedent section. All other existing readings and removed English interpolations confirmed. Restored run-in heading no.67 and rechecked the proof’s compressed steps.

Explicitly listed reviewed rows: 1595, 1596, 1597, 1598, 1599, 1600, 1601, 1602, 1603, 1604, 1605, 1606, 1607, 1608, 1609, 1610, 1611, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1619, 1620, 1621, 1622, 1623, 2205, 2206, 2207, 2208, 2209, 2210, 2211, 2212, 2213, 2214, 2840, 2841, 2842, 2843, 3016.

Latest row-verdict counts: confirmed 44.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1595, 1596, 1597, 1598, 1599, 1600, 1601, 1602, 1603, 1604, 1605, 1606, 1607, 1608, 1609, 1610, 1611, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1619, 1620, 1621, 1622, 1623, 2205, 2206, 2207, 2208, 2209, 2210, 2211, 2212, 2213, 2214, 2840, 2841, 2842, 2843, 3016: **confirmed**. 2026-11-28 05:00:48 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete bands and enlarged heading, low dot, nulle context, coïncident and alpha-one/direct-sum details read against every layer. C0038 withdrawal confirmed: nulle is printed and has the explicit antecedent une section, so replacing it with nul is not required. Confirmed Gothic S/A/C/F, bold Z, superscript natural, degree and twist indices, printed low versus centered multiplication dots, inline formula structure and continuity after the preceding action display. The bundle and principal-bundle renderings keep exactly P, its K-star action and the associated quotient P times_{K-star} K, via identity maps on those data. English explanatory expansions removed by rows 1622–1623 remain absent, matching the source. Restored English run-in heading.

Exact event references: FAC-20261128-R1595 at SECOND_READING.jsonl line 2525; FAC-20261128-R1596 at SECOND_READING.jsonl line 2526; FAC-20261128-R1597 at SECOND_READING.jsonl line 2527; FAC-20261128-R1598 at SECOND_READING.jsonl line 2528; FAC-20261128-R1599 at SECOND_READING.jsonl line 2529; FAC-20261128-R1600 at SECOND_READING.jsonl line 2530; FAC-20261128-R1601 at SECOND_READING.jsonl line 2531; FAC-20261128-R1602 at SECOND_READING.jsonl line 2532; FAC-20261128-R1603 at SECOND_READING.jsonl line 2533; FAC-20261128-R1604 at SECOND_READING.jsonl line 2534; FAC-20261128-R1605 at SECOND_READING.jsonl line 2535; FAC-20261128-R1606 at SECOND_READING.jsonl line 2536; FAC-20261128-R1607 at SECOND_READING.jsonl line 2537; FAC-20261128-R1608 at SECOND_READING.jsonl line 2538; FAC-20261128-R1609 at SECOND_READING.jsonl line 2539; FAC-20261128-R1610 at SECOND_READING.jsonl line 2540; FAC-20261128-R1611 at SECOND_READING.jsonl line 2541; FAC-20261128-R1612 at SECOND_READING.jsonl line 2542; FAC-20261128-R1613 at SECOND_READING.jsonl line 2543; FAC-20261128-R1614 at SECOND_READING.jsonl line 2544; FAC-20261128-R1615 at SECOND_READING.jsonl line 2545; FAC-20261128-R1616 at SECOND_READING.jsonl line 2546; FAC-20261128-R1617 at SECOND_READING.jsonl line 2547; FAC-20261128-R1618 at SECOND_READING.jsonl line 2548; FAC-20261128-R1619 at SECOND_READING.jsonl line 2549; FAC-20261128-R1620 at SECOND_READING.jsonl line 2550; FAC-20261128-R1621 at SECOND_READING.jsonl line 2551; FAC-20261128-R1622 at SECOND_READING.jsonl line 2552; FAC-20261128-R1623 at SECOND_READING.jsonl line 2553; FAC-20261128-R2205 at SECOND_READING.jsonl line 2554; FAC-20261128-R2206 at SECOND_READING.jsonl line 2555; FAC-20261128-R2207 at SECOND_READING.jsonl line 2556; FAC-20261128-R2208 at SECOND_READING.jsonl line 2557; FAC-20261128-R2209 at SECOND_READING.jsonl line 2558; FAC-20261128-R2210 at SECOND_READING.jsonl line 2559; FAC-20261128-R2211 at SECOND_READING.jsonl line 2560; FAC-20261128-R2212 at SECOND_READING.jsonl line 2561; FAC-20261128-R2213 at SECOND_READING.jsonl line 2562; FAC-20261128-R2214 at SECOND_READING.jsonl line 2563; FAC-20261128-R2840 at SECOND_READING.jsonl line 2564; FAC-20261128-R2841 at SECOND_READING.jsonl line 2565; FAC-20261128-R2842 at SECOND_READING.jsonl line 2566; FAC-20261128-R2843 at SECOND_READING.jsonl line 2567; FAC-20261128-R3016 at SECOND_READING.jsonl line 2568.

Image locators supplied by the reader: `work/images_20261128/p260_band1.png`; `work/images_20261128/p260_band2.png`; `work/images_20261128/p260_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0038: withdrawn. - Existing corrected-French entries: FAC-FR-C0038 is withdrawn: the printed feminine nulle agrees with une section in the same sentence. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 6078.

<!-- FAC-CONTINUATION-PAGE-260 END -->

### Printed page 261

- Scan: PDF page 66, scan idx 65; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2388-2419; `sources/french-corrected/fac_body.tex`, lines 2388-2419.
- English comparison: `sources/english/components/065_III_3_67_supplement.tex`, lines 95–97; `sources/english/components/066_III_4_68_Ext_functors.tex`, lines 1–88, including the author footnote.
- Visual reading: Read the full page, three enlarged bands, and a dedicated accent crop. The printed coïncide has its diaeresis and is retained. Restored Gothic A, bold integer Z, full-height inline sums, centered section heading, bold heading formula and author footnote placement. Checked resolution direction, cohomological and internal gradings, every shift sign, and the exact-sequence endpoints.
- Existing corrected-French entries: No inherited original correction. T0038 ends with the preceding remark; its continued sentence here has no further membership sign. Both T0039 membership signs in n in Z are confirmed.
- New changes: {'as-printed/reading': 3, 'corrected/reading': 3, 'as-printed/structure': 2, 'corrected/structure': 2, 'as-printed/typesetting': 3, 'corrected/typesetting': 3, 'English/reading': 1}
- Completed: 2026-11-18 14:13:24 UTC.

<!-- FAC-CONTINUATION-PAGE-261 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2387-2416: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2387-2416: current printed-page marker block.
- `sources/english/components/065_III_3_67_supplement.tex`, lines 1-95: whole-component context; header locates printed pages 260-261.
- `sources/english/components/066_III_4_68_Ext_functors.tex`, lines 1-101: whole-component context; header locates printed pages 261-262.

Reader page accounts (wording retained):

- 2026-11-28 05:02:12 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 65.

Confirmed Hom/Ext notation, footnote 5, all shifts and arrow/ellipsis forms. Restored two English paragraph boundaries and checked the identity maps underlying the shift formula.

Explicitly listed reviewed rows: 1624, 1625, 1626, 1627, 1628, 1629, 1630, 1631, 1632, 1633, 1634, 1635, 1636, 1637, 1638, 1639, 1640, 1903, 2215, 2216, 2844, 2845, 2846, 2847, 2848, 2849, 3017, 3018.

Latest row-verdict counts: confirmed 28.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1624, 1625, 1626, 1627, 1628, 1629, 1630, 1631, 1632, 1633, 1634, 1635, 1636, 1637, 1638, 1639, 1640, 1903, 2215, 2216, 2844, 2845, 2846, 2847, 2848, 2849, 3017, 3018: **confirmed**. 2026-11-28 05:02:12 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read complete page bands and enlarged headings, inline sums, differential, shift isomorphisms, footnote and coïncide accent against all layers. Confirmed bold French heading formula, bold Z, full-size side-bounded sums, approx isomorphism signs, negative shifts, degree/subscript order and all short arrows. Footnote 5 is genuine footnote material and its entire text is retained. English heading presentation remains its established typography; restored the two source paragraph boundaries in the property list and after the shift display.

Exact event references: FAC-20261128-R1624 at SECOND_READING.jsonl line 2569; FAC-20261128-R1625 at SECOND_READING.jsonl line 2570; FAC-20261128-R1626 at SECOND_READING.jsonl line 2571; FAC-20261128-R1627 at SECOND_READING.jsonl line 2572; FAC-20261128-R1628 at SECOND_READING.jsonl line 2573; FAC-20261128-R1629 at SECOND_READING.jsonl line 2574; FAC-20261128-R1630 at SECOND_READING.jsonl line 2575; FAC-20261128-R1631 at SECOND_READING.jsonl line 2576; FAC-20261128-R1632 at SECOND_READING.jsonl line 2577; FAC-20261128-R1633 at SECOND_READING.jsonl line 2578; FAC-20261128-R1634 at SECOND_READING.jsonl line 2579; FAC-20261128-R1635 at SECOND_READING.jsonl line 2580; FAC-20261128-R1636 at SECOND_READING.jsonl line 2581; FAC-20261128-R1637 at SECOND_READING.jsonl line 2582; FAC-20261128-R1638 at SECOND_READING.jsonl line 2583; FAC-20261128-R1639 at SECOND_READING.jsonl line 2584; FAC-20261128-R1640 at SECOND_READING.jsonl line 2585; FAC-20261128-R1903 at SECOND_READING.jsonl line 2586; FAC-20261128-R2215 at SECOND_READING.jsonl line 2587; FAC-20261128-R2216 at SECOND_READING.jsonl line 2588; FAC-20261128-R2844 at SECOND_READING.jsonl line 2589; FAC-20261128-R2845 at SECOND_READING.jsonl line 2590; FAC-20261128-R2846 at SECOND_READING.jsonl line 2591; FAC-20261128-R2847 at SECOND_READING.jsonl line 2592; FAC-20261128-R2848 at SECOND_READING.jsonl line 2593; FAC-20261128-R2849 at SECOND_READING.jsonl line 2594; FAC-20261128-R3017 at SECOND_READING.jsonl line 2595; FAC-20261128-R3018 at SECOND_READING.jsonl line 2596.

Image locators supplied by the reader: `work/images_20261128/p261_band1.png`; `work/images_20261128/p261_band2.png`; `work/images_20261128/p261_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-261 END -->

### Printed page 262

- Scan: PDF page 67, scan idx 66; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2418-2474; `sources/french-corrected/fac_body.tex`, lines 2418-2474.
- English comparison: `sources/english/components/066_III_4_68_Ext_functors.tex`, lines 89–104; `sources/english/components/067_III_4_69_interpretation_Hk_via_Ext.tex`, lines 1–90.
- Visual reading: Read full page and three enlarged bands, including all primes in the two long exact sequences, action indices, the limit, degree k(q+1), deletion hat, and augmentation epsilon. Restored the continued opening, bold Z, full-height inline sum and two paragraph starts. The English reproduces the formulas and meaning without a further correction.
- Existing corrected-French entries: No inherited original correction. Seven T0040 membership signs on this page are confirmed; the remaining sign is in the continuation on p263.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'as-printed/reading': 5, 'corrected/reading': 5, 'as-printed/typesetting': 1, 'corrected/typesetting': 1}
- Completed: 2026-11-18 14:14:50 UTC.

<!-- FAC-CONTINUATION-PAGE-262 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2417-2475: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2417-2475: current printed-page marker block.
- `sources/english/components/066_III_4_68_Ext_functors.tex`, lines 1-101: whole-component context; header locates printed pages 261-262.
- `sources/english/components/067_III_4_69_interpretation_Hk_via_Ext.tex`, lines 1-126: whole-component context; header locates printed pages 262-263.

Reader page accounts (wording retained):

- 2026-11-28 05:03:49 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 66.

Confirmed prior notation and display corrections. Newly corrected the printed scalar-action membership subject from a coordinate to the whole cochain in corrected French and English; supplied evaluation/insertion maps and degree calculation. Lower-cased the English continuation after the display semicolon.

Explicitly listed reviewed rows: 1641, 1642, 1643, 1644, 1645, 1646, 1647, 1648, 1649, 1650, 1651, 1652, 1653, 1654, 1655, 1656, 1657, 1658, 2217, 2218, 2219, 2220, 2221, 2222, 2223, 2224, 2227, 2228, 2229, 2230, 2850, 2851, 2852, 2853, 2854, 2855, 2856, 2857, 3019, 3020, 3021.

Latest row-verdict counts: amended 2; confirmed 41.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1641, 1642, 1643, 1644, 1645, 1646, 1647, 1648, 1649, 1650, 1651, 1652, 1653, 1654, 1655, 1656, 1657, 1658, 2217, 2218, 2219, 2220, 2221, 2222, 2223, 2224, 2227, 2230, 2850, 2851, 2852, 2853, 2854, 2855, 2856, 2857, 3019, 3020, 3021: **confirmed**. 2026-11-28 05:03:48 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete bands and enlarged action, limit/sum, differential/augmentation and resolution read against all layers. Confirmed bold Z, side-bounded sums and plain lim, full-size inline sum, exact-sequence prime order, all n/k/q and j indices, short hat, paired display alignment, short ordinary arrows and two longer d/epsilon arrows. New correction AUD-M262-COCHAIN changes only the final membership subject in corrected French and English, with the evaluation/insertion and degree calculations recorded as evidence; diplomatic French retains the exact printed coordinate. Lower-cased the English sentence continuation after the semicolon.

Exact event references: FAC-20261128-R1641 at SECOND_READING.jsonl line 2597; FAC-20261128-R1642 at SECOND_READING.jsonl line 2598; FAC-20261128-R1643 at SECOND_READING.jsonl line 2599; FAC-20261128-R1644 at SECOND_READING.jsonl line 2600; FAC-20261128-R1645 at SECOND_READING.jsonl line 2601; FAC-20261128-R1646 at SECOND_READING.jsonl line 2602; FAC-20261128-R1647 at SECOND_READING.jsonl line 2603; FAC-20261128-R1648 at SECOND_READING.jsonl line 2604; FAC-20261128-R1649 at SECOND_READING.jsonl line 2605; FAC-20261128-R1650 at SECOND_READING.jsonl line 2606; FAC-20261128-R1651 at SECOND_READING.jsonl line 2607; FAC-20261128-R1652 at SECOND_READING.jsonl line 2608; FAC-20261128-R1653 at SECOND_READING.jsonl line 2609; FAC-20261128-R1654 at SECOND_READING.jsonl line 2610; FAC-20261128-R1655 at SECOND_READING.jsonl line 2611; FAC-20261128-R1656 at SECOND_READING.jsonl line 2612; FAC-20261128-R1657 at SECOND_READING.jsonl line 2613; FAC-20261128-R1658 at SECOND_READING.jsonl line 2614; FAC-20261128-R2217 at SECOND_READING.jsonl line 2615; FAC-20261128-R2218 at SECOND_READING.jsonl line 2616; FAC-20261128-R2219 at SECOND_READING.jsonl line 2617; FAC-20261128-R2220 at SECOND_READING.jsonl line 2618; FAC-20261128-R2221 at SECOND_READING.jsonl line 2619; FAC-20261128-R2222 at SECOND_READING.jsonl line 2620; FAC-20261128-R2223 at SECOND_READING.jsonl line 2621; FAC-20261128-R2224 at SECOND_READING.jsonl line 2622; FAC-20261128-R2227 at SECOND_READING.jsonl line 2623; FAC-20261128-R2230 at SECOND_READING.jsonl line 2626; FAC-20261128-R2850 at SECOND_READING.jsonl line 2627; FAC-20261128-R2851 at SECOND_READING.jsonl line 2628; FAC-20261128-R2852 at SECOND_READING.jsonl line 2629; FAC-20261128-R2853 at SECOND_READING.jsonl line 2630; FAC-20261128-R2854 at SECOND_READING.jsonl line 2631; FAC-20261128-R2855 at SECOND_READING.jsonl line 2632; FAC-20261128-R2856 at SECOND_READING.jsonl line 2633; FAC-20261128-R2857 at SECOND_READING.jsonl line 2634; FAC-20261128-R3019 at SECOND_READING.jsonl line 2635; FAC-20261128-R3020 at SECOND_READING.jsonl line 2636; FAC-20261128-R3021 at SECOND_READING.jsonl line 2637.

Image locators supplied by the reader: `work/images_20261128/p262_band1.png`; `work/images_20261128/p262_band2.png`; `work/images_20261128/p262_band3.png`.

- Rows 2228, 2229: **amended**. 2026-11-28 05:29:18 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The alignment reading is confirmed, but the replacement inserted an illegal blank paragraph inside aligned. Build-repair rows 3045/3046 remove that blank line without changing the displayed mathematics.

Exact event references: FAC-20261128-R2228 at SECOND_READING.jsonl line 3169; FAC-20261128-R2229 at SECOND_READING.jsonl line 3170.

Image locators supplied by the reader: `work/images_20261128/p262_band1.png`; `work/images_20261128/p262_band2.png`; `work/images_20261128/p262_band3.png`.

- Rows 3045, 3046: **confirmed**. 2026-11-28 05:29:18 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The build error identifies the internal blank line. Its removal preserves the scanned two-row display, all symbols and punctuation.

Exact event references: FAC-20261128-R3045 at SECOND_READING.jsonl line 3167; FAC-20261128-R3046 at SECOND_READING.jsonl line 3168.

Image locators supplied by the reader: `work/images_20261128/p262_band1.png`; `work/images_20261128/p262_band2.png`; `work/images_20261128/p262_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-053: diplomatic lines 2438-2438; corrected lines 2438-2438; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["langle i_0 \\cdots i_q \\rangle \\", ""]]
```

<!-- FAC-CONTINUATION-PAGE-262 END -->

### Printed page 263

- Scan: PDF page 68, scan idx 67; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2475-2510; `sources/french-corrected/fac_body.tex`, lines 2475-2510.
- English comparison: `sources/english/components/067_III_4_69_interpretation_Hk_via_Ext.tex`, lines 92–127; `sources/english/components/068_III_4_70_definition_functors_Tq.tex`, lines 1–66 through can be.
- Visual reading: Full page, all enlarged bands and the retained Hom_S crop compared. Restored bold Z, one inline summation height, two indented paragraphs and English Gothic F. Checked the Hom/Koszul chain identification and transition map explicitly. A new original mathematical slip is recorded: the graded dual requires Hom_K(M,K); M=S gives a concrete counterexample to the printed Hom_S formula. The diplomatic layer retains Hom_S, while corrected French and English use Hom_K.
- Existing corrected-French entries: No inherited original correction. The final T0040 membership in the opening sum is confirmed, as are all four T0041 memberships in the graded-dual definitions on this page.
- New changes: {'as-printed/reading': 4, 'corrected/reading': 4, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'as-printed/structure': 2, 'corrected/structure': 2, 'corrected/misprint of the original': 1, 'English/reading': 1, 'English/translation': 1}
- Completed: 2026-11-18 14:16:01 UTC.

<!-- FAC-CONTINUATION-PAGE-263 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2476-2511: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2476-2511: current printed-page marker block.
- `sources/english/components/067_III_4_69_interpretation_Hk_via_Ext.tex`, lines 1-126: whole-component context; header locates printed pages 262-263.
- `sources/english/components/068_III_4_70_definition_functors_Tq.tex`, lines 1-93: whole-component context; header locates printed pages 263-264.

Reader page accounts (wording retained):

- 2026-11-28 05:08:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 67.

Confirmed the printed Hom_S and justified its correction to graded Hom_K by restriction/zero-extension and explicit comparison with S-linear Hom. Restored English cf. and author body emphasis. Other prior notation and structure corrections confirmed.

Explicitly listed reviewed rows: 1659, 1660, 1661, 1662, 1663, 1664, 1665, 1666, 1667, 1668, 1669, 1670, 1671, 1672, 1673, 1674, 1675, 2225, 2226, 2231, 2232, 2233, 2234, 2235, 2236, 2237, 2858, 2859, 2860, 2861, 2862, 2863, 3022, 3023, 3024, 3025.

Latest row-verdict counts: confirmed 36.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1659, 1660, 1661, 1662, 1663, 1664, 1665, 1666, 1667, 1668, 1669, 1670, 1671, 1672, 1673, 1674, 1675, 2225, 2226, 2231, 2232, 2233, 2234, 2235, 2236, 2237, 2858, 2859, 2860, 2861, 2862, 2863, 3022, 3023, 3024, 3025: **confirmed**. 2026-11-28 05:08:00 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers compared against the complete 400-dpi bands and enlarged dual, Hom subscript, cf. and italic text. Confirmed bold Z, full-size side-bounded sum, plain limit, word dans/into in transition display, P.m low dot, reversed dual arrows, -n-p grading and q superscripts, and paragraph starts. AUD-M263-DUAL retains printed Hom_S only diplomatically and repairs it to graded Hom_K in corrected French and English. Restriction to M_-n and extension by zero are inverse maps between the defined degree-n dual and graded K-linear Hom; Hom_S maps injectively into this Hom and consists exactly of functionals annihilating S_+M. The coefficient of t0 in M=S lies outside that image. Restored cf. and three English body-emphasis spans.

Exact event references: FAC-20261128-R1659 at SECOND_READING.jsonl line 2638; FAC-20261128-R1660 at SECOND_READING.jsonl line 2639; FAC-20261128-R1661 at SECOND_READING.jsonl line 2640; FAC-20261128-R1662 at SECOND_READING.jsonl line 2641; FAC-20261128-R1663 at SECOND_READING.jsonl line 2642; FAC-20261128-R1664 at SECOND_READING.jsonl line 2643; FAC-20261128-R1665 at SECOND_READING.jsonl line 2644; FAC-20261128-R1666 at SECOND_READING.jsonl line 2645; FAC-20261128-R1667 at SECOND_READING.jsonl line 2646; FAC-20261128-R1668 at SECOND_READING.jsonl line 2647; FAC-20261128-R1669 at SECOND_READING.jsonl line 2648; FAC-20261128-R1670 at SECOND_READING.jsonl line 2649; FAC-20261128-R1671 at SECOND_READING.jsonl line 2650; FAC-20261128-R1672 at SECOND_READING.jsonl line 2651; FAC-20261128-R1673 at SECOND_READING.jsonl line 2652; FAC-20261128-R1674 at SECOND_READING.jsonl line 2653; FAC-20261128-R1675 at SECOND_READING.jsonl line 2654; FAC-20261128-R2225 at SECOND_READING.jsonl line 2655; FAC-20261128-R2226 at SECOND_READING.jsonl line 2656; FAC-20261128-R2231 at SECOND_READING.jsonl line 2657; FAC-20261128-R2232 at SECOND_READING.jsonl line 2658; FAC-20261128-R2233 at SECOND_READING.jsonl line 2659; FAC-20261128-R2234 at SECOND_READING.jsonl line 2660; FAC-20261128-R2235 at SECOND_READING.jsonl line 2661; FAC-20261128-R2236 at SECOND_READING.jsonl line 2662; FAC-20261128-R2237 at SECOND_READING.jsonl line 2663; FAC-20261128-R2858 at SECOND_READING.jsonl line 2664; FAC-20261128-R2859 at SECOND_READING.jsonl line 2665; FAC-20261128-R2860 at SECOND_READING.jsonl line 2666; FAC-20261128-R2861 at SECOND_READING.jsonl line 2667; FAC-20261128-R2862 at SECOND_READING.jsonl line 2668; FAC-20261128-R2863 at SECOND_READING.jsonl line 2669; FAC-20261128-R3022 at SECOND_READING.jsonl line 2670; FAC-20261128-R3023 at SECOND_READING.jsonl line 2671; FAC-20261128-R3024 at SECOND_READING.jsonl line 2672; FAC-20261128-R3025 at SECOND_READING.jsonl line 2673.

Image locators supplied by the reader: `work/images_20261128/p263_band1.png`; `work/images_20261128/p263_band2.png`; `work/images_20261128/p263_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-054: diplomatic lines 2501-2501; corrected lines 2501-2501; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["S", "K"]]
```

<!-- FAC-CONTINUATION-PAGE-263 END -->

### Printed page 264

- Scan: PDF page 69, scan idx 68; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2511-2557; `sources/french-corrected/fac_body.tex`, lines 2511-2557.
- English comparison: `sources/english/components/068_III_4_70_definition_functors_Tq.tex`, lines 66–102 from expressed; `sources/english/components/069_III_4_71_determination_Tr.tex`, lines 1–84 through one generator.
- Visual reading: Compared the full page and three enlarged bands with all three layers. The explicit r>=1 restriction in no.71 is retained. Checked all reversed arrows, starred alpha, Omega shift, cohomology degrees, pairing signs and the two products. Restored three paragraph breaks. Corrected only the original agreement slip base ... formé to formée in corrected French; English already has the corresponding meaning.
- Existing corrected-French entries: No inherited original correction. All three T0042 membership signs in the pairing construction are confirmed. T0041 has no further token in this continued sentence.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'corrected/misprint of the original': 1}
- Completed: 2026-11-18 14:16:52 UTC.

<!-- FAC-CONTINUATION-PAGE-264 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2512-2558: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2512-2558: current printed-page marker block.
- `sources/english/components/068_III_4_70_definition_functors_Tq.tex`, lines 1-93: whole-component context; header locates printed pages 263-264.
- `sources/english/components/069_III_4_71_determination_Tr.tex`, lines 1-157: whole-component context; header locates printed pages 264-265.

Reader page accounts (wording retained):

- 2026-11-28 05:08:40 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 68.

Confirmed the original agreement slip formé/formée and all prior formula/structure changes; repaired an English capital after a semicolon and a missing paragraph boundary.

Explicitly listed reviewed rows: 1676, 1677, 1678, 1679, 1680, 1681, 1682, 2238, 2239, 2240, 2241, 2242, 2243, 2244, 2245, 2246, 2247, 2864, 2865, 2866, 2867, 2868, 2869, 2870, 3026, 3027.

Latest row-verdict counts: confirmed 26.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1676, 1677, 1678, 1679, 1680, 1681, 1682, 2238, 2239, 2240, 2241, 2242, 2243, 2244, 2245, 2246, 2247, 2864, 2865, 2866, 2867, 2868, 2869, 2870, 3026, 3027: **confirmed**. 2026-11-28 05:08:40 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read the entire page in all layers and enlarged formé, basis monomial, shifted arguments, low dots and side-bounded products. Confirmed printed formé and corrected formée agreeing with une base; all -n grading shifts, long-exact order, alpha transpose, inline vs displayed formulas, q>r, r>=1, xi, nu and short arrows match. English lower-case continuation and new paragraph after the products restored. No unsupported French-layer difference.

Exact event references: FAC-20261128-R1676 at SECOND_READING.jsonl line 2674; FAC-20261128-R1677 at SECOND_READING.jsonl line 2675; FAC-20261128-R1678 at SECOND_READING.jsonl line 2676; FAC-20261128-R1679 at SECOND_READING.jsonl line 2677; FAC-20261128-R1680 at SECOND_READING.jsonl line 2678; FAC-20261128-R1681 at SECOND_READING.jsonl line 2679; FAC-20261128-R1682 at SECOND_READING.jsonl line 2680; FAC-20261128-R2238 at SECOND_READING.jsonl line 2681; FAC-20261128-R2239 at SECOND_READING.jsonl line 2682; FAC-20261128-R2240 at SECOND_READING.jsonl line 2683; FAC-20261128-R2241 at SECOND_READING.jsonl line 2684; FAC-20261128-R2242 at SECOND_READING.jsonl line 2685; FAC-20261128-R2243 at SECOND_READING.jsonl line 2686; FAC-20261128-R2244 at SECOND_READING.jsonl line 2687; FAC-20261128-R2245 at SECOND_READING.jsonl line 2688; FAC-20261128-R2246 at SECOND_READING.jsonl line 2689; FAC-20261128-R2247 at SECOND_READING.jsonl line 2690; FAC-20261128-R2864 at SECOND_READING.jsonl line 2691; FAC-20261128-R2865 at SECOND_READING.jsonl line 2692; FAC-20261128-R2866 at SECOND_READING.jsonl line 2693; FAC-20261128-R2867 at SECOND_READING.jsonl line 2694; FAC-20261128-R2868 at SECOND_READING.jsonl line 2695; FAC-20261128-R2869 at SECOND_READING.jsonl line 2696; FAC-20261128-R2870 at SECOND_READING.jsonl line 2697; FAC-20261128-R3026 at SECOND_READING.jsonl line 2698; FAC-20261128-R3027 at SECOND_READING.jsonl line 2699.

Image locators supplied by the reader: `work/images_20261128/p264_band1.png`; `work/images_20261128/p264_band2.png`; `work/images_20261128/p264_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-055: diplomatic lines 2535-2535; corrected lines 2535-2535; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["", "e"]]
```

<!-- FAC-CONTINUATION-PAGE-264 END -->

### Printed page 265

- Scan: PDF page 70, scan idx 69; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2558-2616; `sources/french-corrected/fac_body.tex`, lines 2558-2616.
- English comparison: `sources/english/components/069_III_4_71_determination_Tr.tex`, lines 84–190 from that is; `sources/english/components/070_III_4_72_determination_Tq.tex`, lines 1–25 after removal of the editorial note.
- Visual reading: Compared the full page and enlarged bands with all three layers. Verified every monomial exponent, prime, sum bound and pairing entry, and the eight-node, ten-arrow diagram including all four left-hand nu labels. Restored three full-height inline summations and the paragraph after the diagram. Removed an English editorial footnote while retaining the corrected theorem.
- Existing corrected-French entries: FAC-FR-C0039 confirmed: print says q≠r, while the counterexample M=K proves that r+1 must also be excluded. No inherited transcription repair on this page.
- New changes: {'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/translation': 1}
- Completed: 2026-11-18 14:21:02 UTC.

<!-- FAC-CONTINUATION-PAGE-265 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2559-2617: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2559-2617: current printed-page marker block.
- `sources/english/components/069_III_4_71_determination_Tr.tex`, lines 1-157: whole-component context; header locates printed pages 264-265.
- `sources/english/components/070_III_4_72_determination_Tq.tex`, lines 1-153: whole-component context; header locates printed pages 265-267.

Reader page accounts (wording retained):

- 2026-11-28 05:09:30 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 69.

Confirmed all prior readings and C0039 omitted r+1 exception. Rechecked the top Koszul cokernel for M=K and the monomial dual-basis/kernel comparison in Proposition2. No new source changes.

Explicitly listed reviewed rows: 1683, 1684, 1685, 1686, 1687, 2248, 2249, 2250, 2251, 2252, 2253, 2871, 2872, 2873, 2874, 2875.

Latest row-verdict counts: confirmed 16.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1683, 1684, 1685, 1686, 1687, 2248, 2249, 2250, 2251, 2252, 2253, 2871, 2872, 2873, 2874, 2875: **confirmed**. 2026-11-28 05:09:30 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Entire page and enlarged full-size sums, monomial pairing, diagram, theorem exception and alpha-star sequence compared against all layers. Confirmed k-1, all gamma-prime positions, n-m-r-1, beta_i>0, side sum bounds, slash form, and the eight diagram nodes with six horizontal plus four nu-labelled downward arrows including 0->0. Printed q!=r retained diplomatically; C0039 q!=r,r+1 confirmed by the dual Koszul calculation for M=K. The added editorial English footnote remains removed; its reason is preserved in the audit.

Exact event references: FAC-20261128-R1683 at SECOND_READING.jsonl line 2700; FAC-20261128-R1684 at SECOND_READING.jsonl line 2701; FAC-20261128-R1685 at SECOND_READING.jsonl line 2702; FAC-20261128-R1686 at SECOND_READING.jsonl line 2703; FAC-20261128-R1687 at SECOND_READING.jsonl line 2704; FAC-20261128-R2248 at SECOND_READING.jsonl line 2705; FAC-20261128-R2249 at SECOND_READING.jsonl line 2706; FAC-20261128-R2250 at SECOND_READING.jsonl line 2707; FAC-20261128-R2251 at SECOND_READING.jsonl line 2708; FAC-20261128-R2252 at SECOND_READING.jsonl line 2709; FAC-20261128-R2253 at SECOND_READING.jsonl line 2710; FAC-20261128-R2871 at SECOND_READING.jsonl line 2711; FAC-20261128-R2872 at SECOND_READING.jsonl line 2712; FAC-20261128-R2873 at SECOND_READING.jsonl line 2713; FAC-20261128-R2874 at SECOND_READING.jsonl line 2714; FAC-20261128-R2875 at SECOND_READING.jsonl line 2715.

Image locators supplied by the reader: `work/images_20261128/p265_band1.png`; `work/images_20261128/p265_band2.png`; `work/images_20261128/p265_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-056: diplomatic lines 2612-2612; corrected lines 2612-2612; original C IDs: FAC-FR-C0039.
  Association: exact region bytes on the same printed page.

```json
[["", ",\\ r+1"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0039: confirmed. - Existing corrected-French entries: FAC-FR-C0039 confirmed: print says q≠r, while the counterexample M=K proves that r+1 must also be excluded. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 6542.

<!-- FAC-CONTINUATION-PAGE-265 END -->

### Printed page 266

- Scan: PDF page 71, scan idx 70; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2617-2688; `sources/french-corrected/fac_body.tex`, lines 2617-2688.
- English comparison: `sources/english/components/070_III_4_72_determination_Tq.tex`, lines 27–127 after restoring the repeated E sequence.
- Visual reading: Compared every line of the full page and enlarged bands in all layers. The table already contains all three printed commas. Restored two paragraph breaks. Checked all ten diagram nodes and twelve arrows, including the absent first-column vertical arrow and four left alpha-star labels. Restored the repeated E sequence omitted in English. Checked the connecting morphism by explicit lifts and quotient classes.
- Existing corrected-French entries: No inherited original correction. FAC-FR-T0043 confirmed for all three membership signs x in Ker, y in P-star, and z in T0(N).
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2, 'English/translation': 1}
- Completed: 2026-11-18 14:21:59 UTC.

<!-- FAC-CONTINUATION-PAGE-266 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2618-2689: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2618-2689: current printed-page marker block.
- `sources/english/components/070_III_4_72_determination_Tq.tex`, lines 1-153: whole-component context; header locates printed pages 265-267.

Reader page accounts (wording retained):

- 2026-11-28 05:10:46 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 70.

Confirmed all earlier readings and restored two English paragraph boundaries. Rechecked the connecting map using the explicit cokernel projection; retained the author’s quotient abbreviation.

Explicitly listed reviewed rows: 1688, 1689, 1690, 1691, 1692, 2254, 2255, 2256, 2257, 2876, 2877, 2878, 2879, 2880, 2881, 2882, 2883, 2884, 3028, 3029.

Latest row-verdict counts: confirmed 20.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1688, 1689, 1690, 1691, 1692, 2254, 2255, 2256, 2257, 2876, 2877, 2878, 2879, 2880, 2881, 2882, 2883, 2884, 3028, 3029: **confirmed**. 2026-11-28 05:10:45 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete three-layer comparison with enlarged definitions, twelve-arrow ten-node diagram, connecting-map construction, repeated exact sequence and naturality clause. Confirmed roman Ker/Coker, both exceptional indices, no comma at the end of the first two definition rows, final period, short arrows except labelled d^q, alpha-star downward on columns2–5 only, r-q-1, all stars, and repeated E sequence. Confirmed the existing final definition period and added two missing English paragraph boundaries. The printed d^r(x)=y is retained as quotient notation; the explicit quotient projection and well-definedness are recorded separately.

Exact event references: FAC-20261128-R1688 at SECOND_READING.jsonl line 2716; FAC-20261128-R1689 at SECOND_READING.jsonl line 2717; FAC-20261128-R1690 at SECOND_READING.jsonl line 2718; FAC-20261128-R1691 at SECOND_READING.jsonl line 2719; FAC-20261128-R1692 at SECOND_READING.jsonl line 2720; FAC-20261128-R2254 at SECOND_READING.jsonl line 2721; FAC-20261128-R2255 at SECOND_READING.jsonl line 2722; FAC-20261128-R2256 at SECOND_READING.jsonl line 2723; FAC-20261128-R2257 at SECOND_READING.jsonl line 2724; FAC-20261128-R2876 at SECOND_READING.jsonl line 2725; FAC-20261128-R2877 at SECOND_READING.jsonl line 2726; FAC-20261128-R2878 at SECOND_READING.jsonl line 2727; FAC-20261128-R2879 at SECOND_READING.jsonl line 2728; FAC-20261128-R2880 at SECOND_READING.jsonl line 2729; FAC-20261128-R2881 at SECOND_READING.jsonl line 2730; FAC-20261128-R2882 at SECOND_READING.jsonl line 2731; FAC-20261128-R2883 at SECOND_READING.jsonl line 2732; FAC-20261128-R2884 at SECOND_READING.jsonl line 2733; FAC-20261128-R3028 at SECOND_READING.jsonl line 2734; FAC-20261128-R3029 at SECOND_READING.jsonl line 2735.

Image locators supplied by the reader: `work/images_20261128/p266_band1.png`; `work/images_20261128/p266_band2.png`; `work/images_20261128/p266_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-266 END -->

### Printed page 267

- Scan: PDF page 72, scan idx 71; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2689-2756; `sources/french-corrected/fac_body.tex`, lines 2689-2756.
- English comparison: `sources/english/components/070_III_4_72_determination_Tq.tex`, lines 129–158; `sources/english/components/071_III_5_73_relations_global_local_Ext.tex`, lines 1–91 through In other words.
- Visual reading: Compared the full 400-dpi page and all enlarged bands. Confirmed the existing Gothic A/C, round O, bold P, approximation sign, small indices, fractions and prime denominators. Removed three false paragraph breaks after displays. Restored the omitted English section-5 heading and the glossary term of finite type in four passages. The speck above N in the scan is retained as evidence of a printing artifact, with no mathematical diacritic added.
- Existing corrected-French entries: No inherited original correction or transcription repair is assigned to this page.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'English/translation': 5}
- Completed: 2026-11-18 14:23:05 UTC.

<!-- FAC-CONTINUATION-PAGE-267 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2690-2755: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2690-2755: current printed-page marker block.
- `sources/english/components/070_III_4_72_determination_Tq.tex`, lines 1-153: whole-component context; header locates printed pages 265-267.
- `sources/english/components/071_III_5_73_relations_global_local_Ext.tex`, lines 1-124: whole-component context; header locates printed pages 267-268.

Reader page accounts (wording retained):

- 2026-11-28 05:11:31 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 71.

Confirmed previous repairs and localization formulas; corrected one English sentence-continuation capital after a semicolon. French layers coincide on this page.

Explicitly listed reviewed rows: 1693, 1694, 1695, 1696, 1697, 1698, 1699, 1700, 1701, 1702, 1703, 1904, 2258, 2259, 2260, 2261, 2262, 2885, 2886, 2887, 2888, 2889, 2894, 2895, 2896, 2897, 3030.

Latest row-verdict counts: confirmed 27.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1693, 1694, 1695, 1696, 1697, 1698, 1699, 1700, 1701, 1702, 1703, 1904, 2258, 2259, 2260, 2261, 2262, 2885, 2886, 2887, 2888, 2889, 2894, 2895, 2896, 2897, 3030: **confirmed**. 2026-11-28 05:11:31 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers compared against the entire page and enlarged approximate-isomorphism sign, Gothic class C, fraction law, Hom-stalk formula and resolution. Confirmed the section5 heading, Gothic A and round script O, all Hom/Ext degree and stalk subscripts, phi/P acting on m/Pprime by phi(m)/PPprime, print’s slash association, short arrows, semicolon/comma/full-stop display punctuation and continuing paragraphs. The source speck above N has no repeated accent shape and is not introduced as a diacritic. Finite-type renderings preserve the same finite homogeneous generating surjections. Lower-cased the English continuation after the semicolon.

Exact event references: FAC-20261128-R1693 at SECOND_READING.jsonl line 2736; FAC-20261128-R1694 at SECOND_READING.jsonl line 2737; FAC-20261128-R1695 at SECOND_READING.jsonl line 2738; FAC-20261128-R1696 at SECOND_READING.jsonl line 2739; FAC-20261128-R1697 at SECOND_READING.jsonl line 2740; FAC-20261128-R1698 at SECOND_READING.jsonl line 2741; FAC-20261128-R1699 at SECOND_READING.jsonl line 2742; FAC-20261128-R1700 at SECOND_READING.jsonl line 2743; FAC-20261128-R1701 at SECOND_READING.jsonl line 2744; FAC-20261128-R1702 at SECOND_READING.jsonl line 2745; FAC-20261128-R1703 at SECOND_READING.jsonl line 2746; FAC-20261128-R1904 at SECOND_READING.jsonl line 2747; FAC-20261128-R2258 at SECOND_READING.jsonl line 2748; FAC-20261128-R2259 at SECOND_READING.jsonl line 2749; FAC-20261128-R2260 at SECOND_READING.jsonl line 2750; FAC-20261128-R2261 at SECOND_READING.jsonl line 2751; FAC-20261128-R2262 at SECOND_READING.jsonl line 2752; FAC-20261128-R2885 at SECOND_READING.jsonl line 2753; FAC-20261128-R2886 at SECOND_READING.jsonl line 2754; FAC-20261128-R2887 at SECOND_READING.jsonl line 2755; FAC-20261128-R2888 at SECOND_READING.jsonl line 2756; FAC-20261128-R2889 at SECOND_READING.jsonl line 2757; FAC-20261128-R2894 at SECOND_READING.jsonl line 2758; FAC-20261128-R2895 at SECOND_READING.jsonl line 2759; FAC-20261128-R2896 at SECOND_READING.jsonl line 2760; FAC-20261128-R2897 at SECOND_READING.jsonl line 2761; FAC-20261128-R3030 at SECOND_READING.jsonl line 2762.

Image locators supplied by the reader: `work/images_20261128/p267_band1.png`; `work/images_20261128/p267_band2.png`; `work/images_20261128/p267_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-267 END -->

### Printed page 268

- Scan: PDF page 73, scan idx 72; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2755-2821; `sources/french-corrected/fac_body.tex`, lines 2755-2821.
- English comparison: `sources/english/components/071_III_5_73_relations_global_local_Ext.tex`, lines 91–129 from if; `sources/english/components/072_III_5_74_vanishing_negative_twists.tex`, lines 1–73 after editorial-note removal.
- Visual reading: Compared all three layers against the full page and three enlarged bands. Checked all four short exact sequences and local Ext degrees. Removed a false page-boundary paragraph and three false display-continuation breaks. Restored the finite-type term in five English passages and removed the editorial correction footnote. The original homological-dimension terminology remains.
- Existing corrected-French entries: FAC-FR-C0040 confirmed: the print repeats L_p; every resolution term must be free, as the explicit two-variable residue-field counterexample demonstrates. No inherited transcription repair is assigned.
- New changes: {'as-printed/structure': 4, 'corrected/structure': 4, 'English/translation': 6}
- Completed: 2026-11-18 14:24:08 UTC.

<!-- FAC-CONTINUATION-PAGE-268 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2756-2820: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2756-2820: current printed-page marker block.
- `sources/english/components/071_III_5_73_relations_global_local_Ext.tex`, lines 1-124: whole-component context; header locates printed pages 267-268.
- `sources/english/components/072_III_5_74_vanishing_negative_twists.tex`, lines 1-126: whole-component context; header locates printed pages 268-269.

Reader page accounts (wording retained):

- 2026-11-28 05:12:34 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 72.

Confirmed C0040 with an explicit length-one counterexample and top Koszul Ext calculation, and rechecked the localization chain isomorphism. Corrected one English article; all other earlier changes confirmed.

Explicitly listed reviewed rows: 1704, 1705, 1706, 1707, 1708, 1709, 1710, 1711, 1712, 1713, 1714, 1715, 1716, 1717, 2263, 2264, 2265, 2266, 2890, 2891, 2892, 2893, 2898, 2899, 3031.

Latest row-verdict counts: confirmed 25.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1704, 1705, 1706, 1707, 1708, 1709, 1710, 1711, 1712, 1713, 1714, 1715, 1716, 1717, 2263, 2264, 2265, 2266, 2890, 2891, 2892, 2893, 2898, 2899, 3031: **confirmed**. 2026-11-28 05:12:34 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Full comparison plus enlarged cycles/boundaries sequences, negative twists and grading, local Ext identifications, and each L_p. Confirmed cross-page autrement dit, respectively for full French respectivement, both q+1 boundary indices, all stalk x, short arrows and punctuation, T^q(M)_n vs B^q(M)_-n, Gothic F/A/C, Omega shift -r-1, and Th6.1 prime. C0040 changes only the repeated bound index p to quantified i in corrected French/English. The absent editorial footnote remains removed. Corrected the English article introduced by finite-type word order.

Exact event references: FAC-20261128-R1704 at SECOND_READING.jsonl line 2763; FAC-20261128-R1705 at SECOND_READING.jsonl line 2764; FAC-20261128-R1706 at SECOND_READING.jsonl line 2765; FAC-20261128-R1707 at SECOND_READING.jsonl line 2766; FAC-20261128-R1708 at SECOND_READING.jsonl line 2767; FAC-20261128-R1709 at SECOND_READING.jsonl line 2768; FAC-20261128-R1710 at SECOND_READING.jsonl line 2769; FAC-20261128-R1711 at SECOND_READING.jsonl line 2770; FAC-20261128-R1712 at SECOND_READING.jsonl line 2771; FAC-20261128-R1713 at SECOND_READING.jsonl line 2772; FAC-20261128-R1714 at SECOND_READING.jsonl line 2773; FAC-20261128-R1715 at SECOND_READING.jsonl line 2774; FAC-20261128-R1716 at SECOND_READING.jsonl line 2775; FAC-20261128-R1717 at SECOND_READING.jsonl line 2776; FAC-20261128-R2263 at SECOND_READING.jsonl line 2777; FAC-20261128-R2264 at SECOND_READING.jsonl line 2778; FAC-20261128-R2265 at SECOND_READING.jsonl line 2779; FAC-20261128-R2266 at SECOND_READING.jsonl line 2780; FAC-20261128-R2890 at SECOND_READING.jsonl line 2781; FAC-20261128-R2891 at SECOND_READING.jsonl line 2782; FAC-20261128-R2892 at SECOND_READING.jsonl line 2783; FAC-20261128-R2893 at SECOND_READING.jsonl line 2784; FAC-20261128-R2898 at SECOND_READING.jsonl line 2785; FAC-20261128-R2899 at SECOND_READING.jsonl line 2786; FAC-20261128-R3031 at SECOND_READING.jsonl line 2787.

Image locators supplied by the reader: `work/images_20261128/p268_band1.png`; `work/images_20261128/p268_band2.png`; `work/images_20261128/p268_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-057: diplomatic lines 2820-2820; corrected lines 2820-2820; original C IDs: FAC-FR-C0040.
  Association: exact region bytes on the same printed page.

```json
[["p", "i"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0040: confirmed. - Existing corrected-French entries: FAC-FR-C0040 confirmed: the print repeats L_p; every resolution term must be free, as the explicit two-variable residue-field counterexample demonstrates. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 6770.

<!-- FAC-CONTINUATION-PAGE-268 END -->

### Printed page 269

- Scan: PDF page 74, scan idx 73; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2822-2886; `sources/french-corrected/fac_body.tex`, lines 2822-2886.
- English comparison: `sources/english/components/072_III_5_74_vanishing_negative_twists.tex`, lines 75–132; `sources/english/components/073_III_5_75_nonsingular_varieties.tex`, lines 1–56.
- Visual reading: Compared all three layers against the full page, enlarged bands and dedicated crops for the Ext equality and ideal symbol. The equality sign in Ext(P,L)=0 is visible in the crop; no repair is made. Retained the printed plain italic P in Theorem3 and the existing script ideal symbol. Restored two display continuations, side-positioned sum bounds and the single two-line differential block. Standardized four finite-type terms in English. Retained the printed Koszul signs after checking an explicit chain isomorphism.
- Existing corrected-French entries: No inherited original correction or transcription repair is assigned.
- New changes: {'as-printed/structure': 3, 'corrected/structure': 3, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'English/translation': 4}
- Completed: 2026-11-18 14:25:41 UTC.

<!-- FAC-CONTINUATION-PAGE-269 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2821-2884: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2821-2884: current printed-page marker block.
- `sources/english/components/072_III_5_74_vanishing_negative_twists.tex`, lines 1-126: whole-component context; header locates printed pages 268-269.
- `sources/english/components/073_III_5_75_nonsingular_varieties.tex`, lines 1-77: whole-component context; header locates printed pages 269-270.

Reader page accounts (wording retained):

- 2026-11-28 05:13:35 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 73.

Confirmed Gothic J, indices and sign convention. Amended the earlier gathered-layout verdict to the later aligned display. Repaired two English sentence/paragraph continuations; recorded the explicit sign chain isomorphism.

Explicitly listed reviewed rows: 1718, 1719, 1720, 1721, 1722, 1723, 1726, 1727, 1728, 1729, 1880, 1881, 1884, 1886, 1887, 2267, 2268, 2269, 2270, 2271, 2900, 2901, 2902, 2903, 2904, 2905, 2906, 2936, 2937, 3032, 3033, 1724, 1725.

Latest row-verdict counts: amended 2; confirmed 31.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1718, 1719, 1720, 1721, 1722, 1723, 1726, 1727, 1728, 1729, 1880, 1881, 1884, 1886, 1887, 2267, 2268, 2269, 2270, 2271, 2900, 2901, 2902, 2903, 2904, 2905, 2906, 2936, 2937, 3032, 3033: **confirmed**. 2026-11-28 05:13:35 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Entire page in three layers and enlarged Ext exponents, Gothic J, ideal quotient and two-line differential checked. Confirmed p+1/p+2, strict m>p, 0<=q<p, r-p, plain italic P_r(K) in Theorem3, citations and theorem primes, all colon-ideal bounds, side sum j=1 to j=q, short hat, multiplication dot, equality alignment and explicit d(e_i)=f_i. Retained (-1)^j: with the following separate degree-one rule the complex is explicitly chain-isomorphic to the usual Koszul complex. Restored English page-boundary continuation and lower-case for after the semicolon.

Exact event references: FAC-20261128-R1718 at SECOND_READING.jsonl line 2788; FAC-20261128-R1719 at SECOND_READING.jsonl line 2789; FAC-20261128-R1720 at SECOND_READING.jsonl line 2790; FAC-20261128-R1721 at SECOND_READING.jsonl line 2791; FAC-20261128-R1722 at SECOND_READING.jsonl line 2792; FAC-20261128-R1723 at SECOND_READING.jsonl line 2793; FAC-20261128-R1726 at SECOND_READING.jsonl line 2794; FAC-20261128-R1727 at SECOND_READING.jsonl line 2795; FAC-20261128-R1728 at SECOND_READING.jsonl line 2796; FAC-20261128-R1729 at SECOND_READING.jsonl line 2797; FAC-20261128-R1880 at SECOND_READING.jsonl line 2798; FAC-20261128-R1881 at SECOND_READING.jsonl line 2799; FAC-20261128-R1884 at SECOND_READING.jsonl line 2800; FAC-20261128-R1886 at SECOND_READING.jsonl line 2801; FAC-20261128-R1887 at SECOND_READING.jsonl line 2802; FAC-20261128-R2267 at SECOND_READING.jsonl line 2803; FAC-20261128-R2268 at SECOND_READING.jsonl line 2804; FAC-20261128-R2269 at SECOND_READING.jsonl line 2805; FAC-20261128-R2270 at SECOND_READING.jsonl line 2806; FAC-20261128-R2271 at SECOND_READING.jsonl line 2807; FAC-20261128-R2900 at SECOND_READING.jsonl line 2808; FAC-20261128-R2901 at SECOND_READING.jsonl line 2809; FAC-20261128-R2902 at SECOND_READING.jsonl line 2810; FAC-20261128-R2903 at SECOND_READING.jsonl line 2811; FAC-20261128-R2904 at SECOND_READING.jsonl line 2812; FAC-20261128-R2905 at SECOND_READING.jsonl line 2813; FAC-20261128-R2906 at SECOND_READING.jsonl line 2814; FAC-20261128-R2936 at SECOND_READING.jsonl line 2815; FAC-20261128-R2937 at SECOND_READING.jsonl line 2816; FAC-20261128-R3032 at SECOND_READING.jsonl line 2817; FAC-20261128-R3033 at SECOND_READING.jsonl line 2818.

Image locators supplied by the reader: `work/images_20261128/p269_band1.png`; `work/images_20261128/p269_band2.png`; `work/images_20261128/p269_band3.png`.

- Rows 1724, 1725: **amended**. 2026-11-28 05:13:35 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The printed two differential rows are one display with their equality signs aligned. Later rows2269–2270 correctly replace the earlier gathered environment by aligned; the combined-display decision remains valid and the centering choice is superseded.

Exact event references: FAC-20261128-R1724 at SECOND_READING.jsonl line 2819; FAC-20261128-R1725 at SECOND_READING.jsonl line 2820.

Image locators supplied by the reader: `work/images_20261128/p269_band1.png`; `work/images_20261128/p269_band2.png`; `work/images_20261128/p269_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-269 END -->

### Printed page 270

- Scan: PDF page 75, scan idx 74; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2887-2938; `sources/french-corrected/fac_body.tex`, lines 2887-2938.
- English comparison: `sources/english/components/073_III_5_75_nonsingular_varieties.tex`, lines 58–78; `sources/english/components/074_III_5_76_normal_varieties.tex`, lines 1–70 through integral domain.
- Visual reading: Compared the full page and all enlarged bands in the three layers. Checked the labelled resolution, multiplication arrows, quotient dimensions, bold projective P, and theorem ranges. Restored two display-continuation paragraphs and the finite-type term in two English passages. The long sequence has the same terms and arrows; ordinary line wrapping remains a build-layout matter. The zero-module convention in Lemma2 is flagged for a separate note, without an unsupported textual correction.
- Existing corrected-French entries: No inherited original correction or transcription repair is assigned.
- New changes: {'as-printed/structure': 2, 'corrected/structure': 2, 'English/translation': 2}
- Completed: 2026-11-18 14:26:53 UTC.

<!-- FAC-CONTINUATION-PAGE-270 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2885-2935: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2885-2935: current printed-page marker block.
- `sources/english/components/073_III_5_75_nonsingular_varieties.tex`, lines 1-77: whole-component context; header locates printed pages 269-270.
- `sources/english/components/074_III_5_76_normal_varieties.tex`, lines 1-110: whole-component context; header locates printed pages 270-271.

Reader page accounts (wording retained):

- 2026-11-28 05:16:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 74.

Confirmed all inherited readings and the two-line Ext sequence. Restored English authorial emphasis and lower-case continuation after the semicolon. Corrected the stale French comments describing the retained display. Zero-module dimension conventions reserved for notes, without altering this text.

Explicitly listed reviewed rows: 1730, 1731, 1732, 1733, 1734, 1735, 1882, 1883, 1885, 1888, 1889, 2272, 2273, 2274, 2275, 2276, 2277, 2907, 2908, 2909, 2910, 3034, 3035, 3036, 3037.

Latest row-verdict counts: confirmed 25.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1730, 1731, 1732, 1733, 1734, 1735, 1882, 1883, 1885, 1888, 1889, 2272, 2273, 2274, 2275, 2276, 2277, 2907, 2908, 2909, 2910, 3034, 3035, 3036, 3037: **confirmed**. 2026-11-28 05:16:53 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three layers compared, with enlarged resolution subscripts and arrows, lci emphasis, short inline alpha arrow, all Ext degrees and the right-hand second line, and cokernel semicolon. Confirmed Gothic J, low f.m, all q+1/p+1/p+2 exponents, the full proposition5.1 prime, and dim M/fM without added parentheses at the final occurrence. Repaired English authorial emphasis and sentence continuation; synchronized the obsolete nonprinting French layout comments.

Exact event references: FAC-20261128-R1730 at SECOND_READING.jsonl line 2821; FAC-20261128-R1731 at SECOND_READING.jsonl line 2822; FAC-20261128-R1732 at SECOND_READING.jsonl line 2823; FAC-20261128-R1733 at SECOND_READING.jsonl line 2824; FAC-20261128-R1734 at SECOND_READING.jsonl line 2825; FAC-20261128-R1735 at SECOND_READING.jsonl line 2826; FAC-20261128-R1882 at SECOND_READING.jsonl line 2827; FAC-20261128-R1883 at SECOND_READING.jsonl line 2828; FAC-20261128-R1885 at SECOND_READING.jsonl line 2829; FAC-20261128-R1888 at SECOND_READING.jsonl line 2830; FAC-20261128-R1889 at SECOND_READING.jsonl line 2831; FAC-20261128-R2272 at SECOND_READING.jsonl line 2832; FAC-20261128-R2273 at SECOND_READING.jsonl line 2833; FAC-20261128-R2274 at SECOND_READING.jsonl line 2834; FAC-20261128-R2275 at SECOND_READING.jsonl line 2835; FAC-20261128-R2276 at SECOND_READING.jsonl line 2836; FAC-20261128-R2277 at SECOND_READING.jsonl line 2837; FAC-20261128-R2907 at SECOND_READING.jsonl line 2838; FAC-20261128-R2908 at SECOND_READING.jsonl line 2839; FAC-20261128-R2909 at SECOND_READING.jsonl line 2840; FAC-20261128-R2910 at SECOND_READING.jsonl line 2841; FAC-20261128-R3034 at SECOND_READING.jsonl line 2842; FAC-20261128-R3035 at SECOND_READING.jsonl line 2843; FAC-20261128-R3036 at SECOND_READING.jsonl line 2844; FAC-20261128-R3037 at SECOND_READING.jsonl line 2845.

Image locators supplied by the reader: `work/images_20261128/p270_band1.png`; `work/images_20261128/p270_band2.png`; `work/images_20261128/p270_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-270 END -->

### Printed page 271

- Scan: PDF page 76, scan idx 75; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2937-2973; `sources/french-corrected/fac_body.tex`, lines 2937-2973.
- English comparison: `sources/english/components/074_III_5_76_normal_varieties.tex`, lines 70–112 from and; `sources/english/components/075_III_5_77_homological_characterization_first_kind.tex`, lines 1–58.
- Visual reading: Compared the full page and all enlarged bands. Checked Gothic prime ideals and maximal ideal, barred g, both dimension decrements, the four bold Z memberships, and the author’s footnote. Restored the page continuation, two indented paragraphs, the run-in heading77 and footnote placement. English now uses associated prime ideals for the precise historical ideal-theoretic term and of finite type for the module. The prime-avoidance and Ext detection arguments are recorded explicitly.
- Existing corrected-French entries: No inherited original correction or transcription repair is assigned.
- New changes: {'as-printed/structure': 5, 'corrected/structure': 5, 'English/translation': 2}
- Completed: 2026-11-18 14:28:08 UTC.

<!-- FAC-CONTINUATION-PAGE-271 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2936-2972: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2936-2972: current printed-page marker block.
- `sources/english/components/074_III_5_76_normal_varieties.tex`, lines 1-110: whole-component context; header locates printed pages 270-271.
- `sources/english/components/075_III_5_77_homological_characterization_first_kind.tex`, lines 1-165: whole-component context; header locates printed pages 271-273.

Reader page accounts (wording retained):

- 2026-11-28 05:17:47 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 75.

Confirmed all previous readings and paragraph boundaries. Restored Cf. in remark1. Checked the explicit annihilator maps supporting the associated-prime rendering; no new French difference.

Explicitly listed reviewed rows: 1736, 1737, 1738, 1739, 1740, 1741, 1742, 1743, 1744, 1745, 1746, 1747, 2278, 2279, 2280, 2281, 3038.

Latest row-verdict counts: confirmed 17.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1736, 1737, 1738, 1739, 1740, 1741, 1742, 1743, 1744, 1745, 1746, 1747, 2278, 2279, 2280, 2281, 3038: **confirmed**. 2026-11-28 05:17:47 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Read the full page and all three layers, enlarging dimension identities, associated-prime notation, g-bar, citation, Ext shift, alpha maps and footnote6. Confirmed no extra parentheses around dimension quotients, low multiplication dot, Gothic p and m, the negative r+1 shift, strict q ranges and bold Z. Both display-to-paragraph breaks are printed. The French heading continues directly. Historical primes of the principal ideal are rendered associated prime ideals with the precise annihilator maps recorded below. Cf restored under the standard; full Voir aussi in the footnote remains See also.

Exact event references: FAC-20261128-R1736 at SECOND_READING.jsonl line 2846; FAC-20261128-R1737 at SECOND_READING.jsonl line 2847; FAC-20261128-R1738 at SECOND_READING.jsonl line 2848; FAC-20261128-R1739 at SECOND_READING.jsonl line 2849; FAC-20261128-R1740 at SECOND_READING.jsonl line 2850; FAC-20261128-R1741 at SECOND_READING.jsonl line 2851; FAC-20261128-R1742 at SECOND_READING.jsonl line 2852; FAC-20261128-R1743 at SECOND_READING.jsonl line 2853; FAC-20261128-R1744 at SECOND_READING.jsonl line 2854; FAC-20261128-R1745 at SECOND_READING.jsonl line 2855; FAC-20261128-R1746 at SECOND_READING.jsonl line 2856; FAC-20261128-R1747 at SECOND_READING.jsonl line 2857; FAC-20261128-R2278 at SECOND_READING.jsonl line 2858; FAC-20261128-R2279 at SECOND_READING.jsonl line 2859; FAC-20261128-R2280 at SECOND_READING.jsonl line 2860; FAC-20261128-R2281 at SECOND_READING.jsonl line 2861; FAC-20261128-R3038 at SECOND_READING.jsonl line 2862.

Image locators supplied by the reader: `work/images_20261128/p271_band1.png`; `work/images_20261128/p271_band2.png`; `work/images_20261128/p271_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-271 END -->

### Printed page 272

- Scan: PDF page 77, scan idx 76; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 2974-3022; `sources/french-corrected/fac_body.tex`, lines 2974-3022.
- English comparison: `sources/english/components/075_III_5_77_homological_characterization_first_kind.tex`, lines 60–148.
- Visual reading: Compared the full page and all three enlarged bands, first both French layers then the English. Checked the bold Z membership, all cohomological exponents and V or x,V subscripts, the Veronese subscripts, nm versus nk, all three ranges in (a)–(c), italics and the unindented continuation Pour after the displayed twist formula. Every reading and paragraph boundary already agrees; no edit. The exact pullback and homogeneous-coordinate maps behind the Veronese identification are recorded, together with the two elementary function arguments.
- Existing corrected-French entries: No inherited original correction or transcription repair is assigned.
- New changes: as-printed 0; corrected 0; English 0.
- Completed: 2026-11-18 14:33:18 UTC.

<!-- FAC-CONTINUATION-PAGE-272 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 2973-3021: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 2973-3021: current printed-page marker block.
- `sources/english/components/075_III_5_77_homological_characterization_first_kind.tex`, lines 1-165: whole-component context; header locates printed pages 271-273.

Reader page accounts (wording retained):

- 2026-11-28 05:18:32 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 76.

All layers agree. Confirmed the low multiplication dot and the nm/nk indices. Checked the explicit local generator maps and inverse underlying the Veronese twist identity.

Explicitly listed reviewed rows: 2282.

Latest row-verdict counts: confirmed 1.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 2282: **confirmed**. 2026-11-28 05:18:32 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Entire French page, corrected layer and English component075 read, with enlarged alpha and cohomology indices, low f^k.g dot, Veronese twist and all three final bounds. Confirmed nk in the polynomial degree, nm in twists, subscript V_m, all n in bold Z in Proposition3, n>=1 in (a)/(b), n<=-1 in (c), and cited propositions5/7 of65 and theorem2 of74. The low dot is visible; no source repair needed.

Exact event references: FAC-20261128-R2282 at SECOND_READING.jsonl line 2863.

Image locators supplied by the reader: `work/images_20261128/p272_band1.png`; `work/images_20261128/p272_band2.png`; `work/images_20261128/p272_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-272 END -->

### Printed page 273

- Scan: PDF page 78, scan idx 77; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 3023-3067; `sources/french-corrected/fac_body.tex`, lines 3023-3067.
- English comparison: `sources/english/components/075_III_5_77_homological_characterization_first_kind.tex`, lines 150–168; `sources/english/components/076_III_5_78_complete_intersections.tex`, lines 1–79 through the opening of Proposition 5.
- Visual reading: Read the full page and enlarged bands, with a separate retained crop of the printed m_j. Checked the corollary and proof, heading78, every index of the resolution and dual differential, side limits, special degree-one differential, Hom degrees and N+n. Restored full-height inline sums and right-hand limits, one two-line French display, and the two English inline formulas; removed the added editorial footnote. All formula signs remain as printed, with their precise chain/cochain identifications recorded.
- Existing corrected-French entries: FAC-FR-C0041 confirmed by the printed m_j and the degree-zero differential requirement. No inherited transcription repair assigned.
- New changes: {'as-printed/typesetting': 5, 'corrected/typesetting': 5, 'as-printed/structure': 1, 'corrected/structure': 1, 'English/translation': 1, 'English/structure': 2}
- Completed: 2026-11-18 14:35:57 UTC.

<!-- FAC-CONTINUATION-PAGE-273 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 3022-3066: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 3022-3066: current printed-page marker block.
- `sources/english/components/075_III_5_77_homological_characterization_first_kind.tex`, lines 1-165: whole-component context; header locates printed pages 271-273.
- `sources/english/components/076_III_5_78_complete_intersections.tex`, lines 1-98: whole-component context; header locates printed pages 273-274.

Reader page accounts (wording retained):

- 2026-11-28 05:19:33 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 77.

Confirmed the selected-index misprint correction by grading and explicit inverse evaluation maps. Replaced the earlier gathered-layout verdict by the aligned layout already present. Verified a degree-zero sign coordinate choice relating the dual formula to precomposition. No new source change.

Explicitly listed reviewed rows: 1748, 1749, 1750, 1751, 1752, 1753, 1754, 1755, 1756, 1757, 1760, 1761, 1762, 1890, 1891, 2283, 2284, 2285, 2286, 2287, 2288, 2911, 2912, 2913, 2914, 2915, 2916, 2917, 2918, 2919, 1758, 1759.

Latest row-verdict counts: amended 2; confirmed 30.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1748, 1749, 1750, 1751, 1752, 1753, 1754, 1755, 1756, 1757, 1760, 1761, 1762, 1890, 1891, 2283, 2284, 2285, 2286, 2287, 2288, 2911, 2912, 2913, 2914, 2915, 2916, 2917, 2918, 2919: **confirmed**. 2026-11-28 05:19:33 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Whole page and three layers read, with enlarged printed m_j, the differential and its degree-one line, coefficient degrees, coboundary and N. Confirmed the full side limits, center dots, narrow hats, L superscripts, inline short-arrow resolution, Ext r-p and all n-r-1 shifts. FAC-FR-C0041 restores the missing selected index in the corrected basis degree; its degree-zero map justification is recorded. The printed signs admit explicit coordinate identifications and remain unchanged. English editorial footnote removal is valid.

Exact event references: FAC-20261128-R1748 at SECOND_READING.jsonl line 2864; FAC-20261128-R1749 at SECOND_READING.jsonl line 2865; FAC-20261128-R1750 at SECOND_READING.jsonl line 2866; FAC-20261128-R1751 at SECOND_READING.jsonl line 2867; FAC-20261128-R1752 at SECOND_READING.jsonl line 2868; FAC-20261128-R1753 at SECOND_READING.jsonl line 2869; FAC-20261128-R1754 at SECOND_READING.jsonl line 2870; FAC-20261128-R1755 at SECOND_READING.jsonl line 2871; FAC-20261128-R1756 at SECOND_READING.jsonl line 2872; FAC-20261128-R1757 at SECOND_READING.jsonl line 2873; FAC-20261128-R1760 at SECOND_READING.jsonl line 2874; FAC-20261128-R1761 at SECOND_READING.jsonl line 2875; FAC-20261128-R1762 at SECOND_READING.jsonl line 2876; FAC-20261128-R1890 at SECOND_READING.jsonl line 2877; FAC-20261128-R1891 at SECOND_READING.jsonl line 2878; FAC-20261128-R2283 at SECOND_READING.jsonl line 2879; FAC-20261128-R2284 at SECOND_READING.jsonl line 2880; FAC-20261128-R2285 at SECOND_READING.jsonl line 2881; FAC-20261128-R2286 at SECOND_READING.jsonl line 2882; FAC-20261128-R2287 at SECOND_READING.jsonl line 2883; FAC-20261128-R2288 at SECOND_READING.jsonl line 2884; FAC-20261128-R2911 at SECOND_READING.jsonl line 2885; FAC-20261128-R2912 at SECOND_READING.jsonl line 2886; FAC-20261128-R2913 at SECOND_READING.jsonl line 2887; FAC-20261128-R2914 at SECOND_READING.jsonl line 2888; FAC-20261128-R2915 at SECOND_READING.jsonl line 2889; FAC-20261128-R2916 at SECOND_READING.jsonl line 2890; FAC-20261128-R2917 at SECOND_READING.jsonl line 2891; FAC-20261128-R2918 at SECOND_READING.jsonl line 2892; FAC-20261128-R2919 at SECOND_READING.jsonl line 2893.

Image locators supplied by the reader: `work/images_20261128/p273_band1.png`; `work/images_20261128/p273_band2.png`; `work/images_20261128/p273_band3.png`.

- Rows 1758, 1759: **amended**. 2026-11-28 05:19:33 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan has one two-line display with equality signs aligned. The earlier gathered choice is superseded by the aligned environment in rows2284–2285, confirmed against the enlarged differential crop; the decision to combine the two formulas remains valid.

Exact event references: FAC-20261128-R1758 at SECOND_READING.jsonl line 2894; FAC-20261128-R1759 at SECOND_READING.jsonl line 2895.

Image locators supplied by the reader: `work/images_20261128/p273_band1.png`; `work/images_20261128/p273_band2.png`; `work/images_20261128/p273_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-058: diplomatic lines 3047-3047; corrected lines 3047-3047; original C IDs: FAC-FR-C0041.
  Association: unique exact ordered character-replacement signature on the same printed page, with original source-line association.

```json
[["", "{i_"], ["", "}"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0041: confirmed. - Existing corrected-French entries: FAC-FR-C0041 confirmed by the printed m_j and the degree-zero differential requirement. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 7144.

<!-- FAC-CONTINUATION-PAGE-273 END -->

### Printed page 274

- Scan: PDF page 79, scan idx 78; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 3068-3151; `sources/french-corrected/fac_body.tex`, lines 3068-3151.
- English comparison: `sources/english/components/076_III_5_78_complete_intersections.tex`, lines 81–97; `sources/english/components/077_III_6_79_euler_poincare_characteristic.tex`, lines 1–95 through the beginning of Proposition 2.
- Visual reading: Compared full page and all enlarged bands, with a separate retained crop of Proposition5. Checked all memberships, bold Z, Gothic sheaves, the three complete-intersection formulas, centered section6, p<=3, every prime and alternating sign, the long exact sequence and the split final word. Repaired summation limits and display/paragraph structure. English restores the omitted named integer and printed emphasis. The zero-dimensional counterexample forces a positive-dimension qualification solely in corrected Proposition5(a) and its English translation.
- Existing corrected-French entries: No inherited original correction or transcription repair is assigned. New original-slip decision AUD-M274-P0 is proved by the explicit point counterexample and the preceding resolution criterion.
- New changes: {'as-printed/typesetting': 4, 'corrected/typesetting': 4, 'as-printed/structure': 2, 'corrected/structure': 2, 'corrected/misprint of the original': 1, 'English/translation': 2, 'English/reading': 1, 'English/structure': 6}
- Completed: 2026-11-18 14:37:29 UTC.

<!-- FAC-CONTINUATION-PAGE-274 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 3067-3148: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 3067-3148: current printed-page marker block.
- `sources/english/components/076_III_5_78_complete_intersections.tex`, lines 1-98: whole-component context; header locates printed pages 273-274.
- `sources/english/components/077_III_6_79_euler_poincare_characteristic.tex`, lines 1-118: whole-component context; header locates printed pages 274-275.

Reader page accounts (wording retained):

- 2026-11-28 05:20:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 78.

Confirmed the corrected positive-dimension restriction of Proposition5(a) using the explicit zero-to-K map. Amended three earlier gathered-layout verdicts to the verified aligned layout. All other readings, indices and emphasis agree.

Explicitly listed reviewed rows: 1763, 1764, 1765, 1766, 1767, 1768, 1769, 1770, 1771, 1772, 1775, 1776, 1777, 1778, 1779, 1780, 1781, 1782, 1784, 2289, 2290, 2291, 2293, 2294, 2295, 2296, 2297, 2920, 2921, 2922, 2923, 2924, 1773, 1774, 1783.

Latest row-verdict counts: amended 3; confirmed 32.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1763, 1764, 1765, 1766, 1767, 1768, 1769, 1770, 1771, 1772, 1775, 1776, 1777, 1778, 1779, 1780, 1781, 1782, 1784, 2289, 2290, 2291, 2293, 2294, 2295, 2296, 2297, 2920, 2921, 2922, 2923, 2924: **confirmed**. 2026-11-28 05:20:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Whole page and the English076–077 passages compared; enlarged clauses(a)–(c), Euler sum, paired exact sequences, induction sums and cohomology exponents. Print has no p>=1 in clause(a); the existing corrected restriction is required by the explicit point example. Confirmed finite emphasis, named integer chi, bare infinity upper limit, full q=p limits, p<=3, all primes, Gothic A/B/C/F and short arrows. The two short sequences begin at the same horizontal position, confirming the final aligned layout. No added English text beyond the justified correction.

Exact event references: FAC-20261128-R1763 at SECOND_READING.jsonl line 2896; FAC-20261128-R1764 at SECOND_READING.jsonl line 2897; FAC-20261128-R1765 at SECOND_READING.jsonl line 2898; FAC-20261128-R1766 at SECOND_READING.jsonl line 2899; FAC-20261128-R1767 at SECOND_READING.jsonl line 2900; FAC-20261128-R1768 at SECOND_READING.jsonl line 2901; FAC-20261128-R1769 at SECOND_READING.jsonl line 2902; FAC-20261128-R1770 at SECOND_READING.jsonl line 2903; FAC-20261128-R1771 at SECOND_READING.jsonl line 2904; FAC-20261128-R1772 at SECOND_READING.jsonl line 2905; FAC-20261128-R1775 at SECOND_READING.jsonl line 2906; FAC-20261128-R1776 at SECOND_READING.jsonl line 2907; FAC-20261128-R1777 at SECOND_READING.jsonl line 2908; FAC-20261128-R1778 at SECOND_READING.jsonl line 2909; FAC-20261128-R1779 at SECOND_READING.jsonl line 2910; FAC-20261128-R1780 at SECOND_READING.jsonl line 2911; FAC-20261128-R1781 at SECOND_READING.jsonl line 2912; FAC-20261128-R1782 at SECOND_READING.jsonl line 2913; FAC-20261128-R1784 at SECOND_READING.jsonl line 2914; FAC-20261128-R2289 at SECOND_READING.jsonl line 2915; FAC-20261128-R2290 at SECOND_READING.jsonl line 2916; FAC-20261128-R2291 at SECOND_READING.jsonl line 2917; FAC-20261128-R2293 at SECOND_READING.jsonl line 2918; FAC-20261128-R2294 at SECOND_READING.jsonl line 2919; FAC-20261128-R2295 at SECOND_READING.jsonl line 2920; FAC-20261128-R2296 at SECOND_READING.jsonl line 2921; FAC-20261128-R2297 at SECOND_READING.jsonl line 2922; FAC-20261128-R2920 at SECOND_READING.jsonl line 2923; FAC-20261128-R2921 at SECOND_READING.jsonl line 2924; FAC-20261128-R2922 at SECOND_READING.jsonl line 2925; FAC-20261128-R2923 at SECOND_READING.jsonl line 2926; FAC-20261128-R2924 at SECOND_READING.jsonl line 2927.

Image locators supplied by the reader: `work/images_20261128/p274_band1.png`; `work/images_20261128/p274_band2.png`; `work/images_20261128/p274_band3.png`.

- Rows 1773, 1774, 1783: **amended**. 2026-11-28 05:20:27 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The earlier gathered layout is superseded by rows2295–2297: the scan aligns the initial zeros of the two displayed exact sequences. The later aligned environment preserves this arrangement.

Exact event references: FAC-20261128-R1773 at SECOND_READING.jsonl line 2928; FAC-20261128-R1774 at SECOND_READING.jsonl line 2929; FAC-20261128-R1783 at SECOND_READING.jsonl line 2930.

Image locators supplied by the reader: `work/images_20261128/p274_band1.png`; `work/images_20261128/p274_band2.png`; `work/images_20261128/p274_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-059: diplomatic lines 3086-3086; corrected lines 3086-3086; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["L", "Pour $p \\geqq 1$, l"]]
```

<!-- FAC-CONTINUATION-PAGE-274 END -->

### Printed page 275

- Scan: PDF page 80, scan idx 79; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 3150-3217; `sources/french-corrected/fac_body.tex`, lines 3150-3217.
- English comparison: `sources/english/components/077_III_6_79_euler_poincare_characteristic.tex`, lines 95–118; `sources/english/components/078_III_6_80_characteristic_function_arithmetic_genus.tex`, lines 1–75.
- Visual reading: Read the full page, all enlarged bands and the missing-subject crop. Checked the continuation algé/briques, p<=3, Gothic F and A, round script L versus plain L, binomial height, r+1 superscripts, all primes and n_i indices. Joined the broken word, restored continuous paragraphs and the paired display, and restored inline English equations. Retained the script L alphabet after direct comparison. English finite type terms now follow the glossary and the added correction footnote is removed.
- Existing corrected-French entries: FAC-FR-C0042 confirmed: the scan omits on before obtient, restored only in corrected French and followed by English. No inherited transcription repair assigned.
- New changes: {'as-printed/structure': 5, 'corrected/structure': 5, 'as-printed/typesetting': 2, 'corrected/typesetting': 2, 'English/translation': 3, 'English/structure': 5}
- Completed: 2026-11-18 14:39:06 UTC.

<!-- FAC-CONTINUATION-PAGE-275 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 3149-3214: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 3149-3214: current printed-page marker block.
- `sources/english/components/077_III_6_79_euler_poincare_characteristic.tex`, lines 1-118: whole-component context; header locates printed pages 274-275.
- `sources/english/components/078_III_6_80_characteristic_function_arithmetic_genus.tex`, lines 1-108: whole-component context; header locates printed pages 275-276.

Reader page accounts (wording retained):

- 2026-11-28 05:21:07 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 79.

Confirmed all readings, including the missing-subject correction of the original and the script resolution sheaves. Amended earlier gathered-layout verdicts to the verified alignment. No new edit.

Explicitly listed reviewed rows: 1785, 1786, 1787, 1788, 1789, 1790, 1791, 1792, 1793, 1794, 1797, 1798, 1799, 1800, 1801, 1802, 1803, 1804, 1805, 2292, 2298, 2299, 2300, 2301, 2925, 2926, 2927, 1795, 1796, 1806.

Latest row-verdict counts: amended 3; confirmed 27.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1785, 1786, 1787, 1788, 1789, 1790, 1791, 1792, 1793, 1794, 1797, 1798, 1799, 1800, 1801, 1802, 1803, 1804, 1805, 2292, 2298, 2299, 2300, 2301, 2925, 2926, 2927: **confirmed**. 2026-11-28 05:21:07 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Full page compared in three layers, enlarging the paired exact sequences, missing grammatical subject on, script L sequence, inline binomial and final emphasis. Confirmed the source repair joining alge/briques across the page boundary, all p-1 primes and r+1 superscripts, the script L output of the sheaf functor, Gothic A/F, display-to-prose continuations and inline equalities. FAC-FR-C0042 is supported by the visibly absent subject before obtient; corrected French supplies on and English uses we. Confirmed characteristic function and its final authorial emphasis without importing later terminology.

Exact event references: FAC-20261128-R1785 at SECOND_READING.jsonl line 2931; FAC-20261128-R1786 at SECOND_READING.jsonl line 2932; FAC-20261128-R1787 at SECOND_READING.jsonl line 2933; FAC-20261128-R1788 at SECOND_READING.jsonl line 2934; FAC-20261128-R1789 at SECOND_READING.jsonl line 2935; FAC-20261128-R1790 at SECOND_READING.jsonl line 2936; FAC-20261128-R1791 at SECOND_READING.jsonl line 2937; FAC-20261128-R1792 at SECOND_READING.jsonl line 2938; FAC-20261128-R1793 at SECOND_READING.jsonl line 2939; FAC-20261128-R1794 at SECOND_READING.jsonl line 2940; FAC-20261128-R1797 at SECOND_READING.jsonl line 2941; FAC-20261128-R1798 at SECOND_READING.jsonl line 2942; FAC-20261128-R1799 at SECOND_READING.jsonl line 2943; FAC-20261128-R1800 at SECOND_READING.jsonl line 2944; FAC-20261128-R1801 at SECOND_READING.jsonl line 2945; FAC-20261128-R1802 at SECOND_READING.jsonl line 2946; FAC-20261128-R1803 at SECOND_READING.jsonl line 2947; FAC-20261128-R1804 at SECOND_READING.jsonl line 2948; FAC-20261128-R1805 at SECOND_READING.jsonl line 2949; FAC-20261128-R2292 at SECOND_READING.jsonl line 2950; FAC-20261128-R2298 at SECOND_READING.jsonl line 2951; FAC-20261128-R2299 at SECOND_READING.jsonl line 2952; FAC-20261128-R2300 at SECOND_READING.jsonl line 2953; FAC-20261128-R2301 at SECOND_READING.jsonl line 2954; FAC-20261128-R2925 at SECOND_READING.jsonl line 2955; FAC-20261128-R2926 at SECOND_READING.jsonl line 2956; FAC-20261128-R2927 at SECOND_READING.jsonl line 2957.

Image locators supplied by the reader: `work/images_20261128/p275_band1.png`; `work/images_20261128/p275_band2.png`; `work/images_20261128/p275_band3.png`.

- Rows 1795, 1796, 1806: **amended**. 2026-11-28 05:21:07 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

The scan aligns the initial zeros of the two exact sequences. The later aligned environments of rows2298–2300 supersede the earlier gathered layout while retaining the combined two-line display.

Exact event references: FAC-20261128-R1795 at SECOND_READING.jsonl line 2958; FAC-20261128-R1796 at SECOND_READING.jsonl line 2959; FAC-20261128-R1806 at SECOND_READING.jsonl line 2960.

Image locators supplied by the reader: `work/images_20261128/p275_band1.png`; `work/images_20261128/p275_band2.png`; `work/images_20261128/p275_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-060: diplomatic lines 3197-3197; corrected lines 3197-3197; original C IDs: FAC-FR-C0042.
  Association: exact region bytes on the same printed page.

```json
[["", "n o"]]
```

Additional explicit original-correction verdicts supplied by the main reader:

- FAC-FR-C0042: confirmed. - Existing corrected-French entries: FAC-FR-C0042 confirmed: the scan omits on before obtient, restored only in corrected French and followed by English. Reference: run_20261128/mechanical/french_layer_current_02/original_c_id_outcomes.json; retained exact declaration from CHECK_RECORD.md, historical line 7326.

<!-- FAC-CONTINUATION-PAGE-275 END -->

### Printed page 276

- Scan: PDF page 81, scan idx 80; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 3216-3255; `sources/french-corrected/fac_body.tex`, lines 3216-3255.
- English comparison: `sources/english/components/078_III_6_80_characteristic_function_arithmetic_genus.tex`, lines 76–108; `sources/english/components/079_III_6_81_degree_characteristic_function.tex`, lines 1–63.
- Visual reading: Compared full page and enlarged bands, including a retained crop of the containment wording. Checked the genus conversion, Gothic sheaves and lower-case prime ideals, every alpha and x subscript, notin, inline intersections/unions, and Sup. Joined the continuing opening sentence and restored the English inline formulas and finite type terms. The primary-decomposition criterion has its containment direction reversed in the print; the exact intersection calculation and an explicit three-component graded counterexample are recorded.
- Existing corrected-French entries: No inherited original correction or transcription repair assigned. New original-slip decision AUD-M276-CONTAINMENT is applied only to corrected French and English. The zero-sheaf degree/dimension convention is reserved for a separate note.
- New changes: {'as-printed/structure': 1, 'corrected/structure': 1, 'as-printed/typesetting': 1, 'corrected/typesetting': 1, 'corrected/misprint of the original': 1, 'English/structure': 5, 'English/translation': 3}
- Completed: 2026-11-18 14:41:40 UTC.

<!-- FAC-CONTINUATION-PAGE-276 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 3215-3254: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 3215-3254: current printed-page marker block.
- `sources/english/components/078_III_6_80_characteristic_function_arithmetic_genus.tex`, lines 1-108: whole-component context; header locates printed pages 275-276.
- `sources/english/components/079_III_6_81_degree_characteristic_function.tex`, lines 1-138: whole-component context; header locates printed pages 276-277.

Reader page accounts (wording retained):

- 2026-11-28 05:21:58 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 80.

Confirmed the original reversed-containment correction by diagonal quotient maps and the explicit three-component counterexample. Preserved historical arithmetic-genus convention and exact local/prime indices. No new edit.

Explicitly listed reviewed rows: 1807, 1808, 1809, 1810, 1811, 1812, 1813, 1814, 1815, 1816, 1817, 1818, 1819, 2302.

Latest row-verdict counts: confirmed 14.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1807, 1808, 1809, 1810, 1811, 1812, 1813, 1814, 1815, 1816, 1817, 1818, 1819, 2302: **confirmed**. 2026-11-28 05:21:58 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All layers compared with the whole page and enlarged arithmetic-genus sign, primary containment sentence, local intersections and Sup. Confirmed printed n est contenu dans and the justified reversal in corrected French/English; the proof below records the exact quotient maps and a redundant decomposition satisfying the printed condition. Kept authorial definition of arithmetic genus and its explicit classical conversion, all alpha superscripts, x subscripts, notin, Gothic prime ideals, and literal Sup without an added alpha subscript.

Exact event references: FAC-20261128-R1807 at SECOND_READING.jsonl line 2961; FAC-20261128-R1808 at SECOND_READING.jsonl line 2962; FAC-20261128-R1809 at SECOND_READING.jsonl line 2963; FAC-20261128-R1810 at SECOND_READING.jsonl line 2964; FAC-20261128-R1811 at SECOND_READING.jsonl line 2965; FAC-20261128-R1812 at SECOND_READING.jsonl line 2966; FAC-20261128-R1813 at SECOND_READING.jsonl line 2967; FAC-20261128-R1814 at SECOND_READING.jsonl line 2968; FAC-20261128-R1815 at SECOND_READING.jsonl line 2969; FAC-20261128-R1816 at SECOND_READING.jsonl line 2970; FAC-20261128-R1817 at SECOND_READING.jsonl line 2971; FAC-20261128-R1818 at SECOND_READING.jsonl line 2972; FAC-20261128-R1819 at SECOND_READING.jsonl line 2973; FAC-20261128-R2302 at SECOND_READING.jsonl line 2974.

Image locators supplied by the reader: `work/images_20261128/p276_band1.png`; `work/images_20261128/p276_band2.png`; `work/images_20261128/p276_band3.png`.

Current French-layer difference locators (mechanical association only):

- FR-DIFF-061: diplomatic lines 3248-3248; corrected lines 3248-3248; original C IDs: none uniquely associated.
  Association: no unique exact mechanical association.

```json
[["'", ""], ["st", ""], ["", "i"], ["u dans", "t"]]
```

<!-- FAC-CONTINUATION-PAGE-276 END -->

### Printed page 277

- Scan: PDF page 82, scan idx 81; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 3256-3308; `sources/french-corrected/fac_body.tex`, lines 3256-3308.
- English comparison: `sources/english/components/079_III_6_81_degree_characteristic_function.tex`, lines 65–138; `sources/english/components/080_paris_and_bibliography.tex`, lines 1–28.
- Visual reading: Read the full page and enlarged bands, with a separate crop of the Gothic J in remark1. Checked all sequence endpoints, n-1, tensor subscripts, the two T0044 membership signs, primes on references, and each bibliography entry1–5. Restored Gothic J, bold Z, the three French indented paragraphs, the centered bibliography heading and its smaller hanging entries. English now explicitly names the associated primes, restores avec as with, and keeps the support equality inline. Nakayama is checked at points of E; no unproved pointwise assertion outside E is introduced.
- Existing corrected-French entries: FAC-FR-T0044 confirmed at x in U_i and n in Z. No inherited original correction assigned. The q=0 induction and zero-sheaf conventions are separately recorded for the notes.
- New changes: {'as-printed/reading': 2, 'corrected/reading': 2, 'as-printed/structure': 4, 'corrected/structure': 4, 'as-printed/typesetting': 5, 'corrected/typesetting': 5, 'English/translation': 2, 'English/structure': 3}
- Completed: 2026-11-18 14:44:07 UTC.

<!-- FAC-CONTINUATION-PAGE-277 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 3255-3307: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 3255-3307: current printed-page marker block.
- `sources/english/components/079_III_6_81_degree_characteristic_function.tex`, lines 1-138: whole-component context; header locates printed pages 276-277.
- `sources/english/components/080_paris_and_bibliography.tex`, lines 1-85: whole-component context; header locates printed pages 277-278.

Reader page accounts (wording retained):

- 2026-11-28 05:24:59 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 81.

Restored the printed Cf. abbreviation in English. Confirmed all sequence arrows, tensor subscripts, prime marks, ideals and bibliography typography. Recorded the local trivialization, support calculation and finite-difference integration with its zero-dimensional endpoint.

Explicitly listed reviewed rows: 1820, 1821, 1822, 1823, 1824, 1825, 1826, 1827, 1828, 1829, 1830, 1831, 1832, 1833, 1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841, 1842, 1843, 1844, 1845, 1846, 2303, 2304, 2305, 2928, 2929, 2930, 2931, 3039.

Latest row-verdict counts: confirmed 35.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1820, 1821, 1822, 1823, 1824, 1825, 1826, 1827, 1828, 1829, 1830, 1831, 1832, 1833, 1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841, 1842, 1843, 1844, 1845, 1846, 2303, 2304, 2305, 2928, 2929, 2930, 2931, 3039: **confirmed**. 2026-11-28 05:24:59 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

All three page bands and six enlarged details read: multiplication f -> t.f, tensor product over O, the explicit avec, all four short-arrow sequences, n-1 and every E subscript, triple prime b in [12] and single prime 5.1 in [6], Gothic ideal J, bold Z, inline support equality, the Cf. reference, and bibliography entries [1]-[5. Corrected French agrees with diplomatic throughout. Associated primes uses the same annihilator description already checked at p. 271.

Exact event references: FAC-20261128-R1820 at SECOND_READING.jsonl line 2975; FAC-20261128-R1821 at SECOND_READING.jsonl line 2976; FAC-20261128-R1822 at SECOND_READING.jsonl line 2977; FAC-20261128-R1823 at SECOND_READING.jsonl line 2978; FAC-20261128-R1824 at SECOND_READING.jsonl line 2979; FAC-20261128-R1825 at SECOND_READING.jsonl line 2980; FAC-20261128-R1826 at SECOND_READING.jsonl line 2981; FAC-20261128-R1827 at SECOND_READING.jsonl line 2982; FAC-20261128-R1828 at SECOND_READING.jsonl line 2983; FAC-20261128-R1829 at SECOND_READING.jsonl line 2984; FAC-20261128-R1830 at SECOND_READING.jsonl line 2985; FAC-20261128-R1831 at SECOND_READING.jsonl line 2986; FAC-20261128-R1832 at SECOND_READING.jsonl line 2987; FAC-20261128-R1833 at SECOND_READING.jsonl line 2988; FAC-20261128-R1834 at SECOND_READING.jsonl line 2989; FAC-20261128-R1835 at SECOND_READING.jsonl line 2990; FAC-20261128-R1836 at SECOND_READING.jsonl line 2991; FAC-20261128-R1837 at SECOND_READING.jsonl line 2992; FAC-20261128-R1838 at SECOND_READING.jsonl line 2993; FAC-20261128-R1839 at SECOND_READING.jsonl line 2994; FAC-20261128-R1840 at SECOND_READING.jsonl line 2995; FAC-20261128-R1841 at SECOND_READING.jsonl line 2996; FAC-20261128-R1842 at SECOND_READING.jsonl line 2997; FAC-20261128-R1843 at SECOND_READING.jsonl line 2998; FAC-20261128-R1844 at SECOND_READING.jsonl line 2999; FAC-20261128-R1845 at SECOND_READING.jsonl line 3000; FAC-20261128-R1846 at SECOND_READING.jsonl line 3001; FAC-20261128-R2303 at SECOND_READING.jsonl line 3002; FAC-20261128-R2304 at SECOND_READING.jsonl line 3003; FAC-20261128-R2305 at SECOND_READING.jsonl line 3004; FAC-20261128-R2928 at SECOND_READING.jsonl line 3005; FAC-20261128-R2929 at SECOND_READING.jsonl line 3006; FAC-20261128-R2930 at SECOND_READING.jsonl line 3007; FAC-20261128-R2931 at SECOND_READING.jsonl line 3008; FAC-20261128-R3039 at SECOND_READING.jsonl line 3009.

Image locators supplied by the reader: `work/images_20261128/p277_band1.png`; `work/images_20261128/p277_band2.png`; `work/images_20261128/p277_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-277 END -->

### Printed page 278

- Scan: PDF page 83, scan idx 82; rendered at 400 dpi; full image and specified detail crops inspected.
- Reader: GPT-6 Astra (ChatGPT Pro mode), run FAC-20261118-01.
- French comparison: `sources/french-diplomatic/fac_body.tex`, lines 3309-3337; `sources/french-corrected/fac_body.tex`, lines 3309-3337.
- English comparison: `sources/english/components/080_paris_and_bibliography.tex`, lines 30–85.
- Visual reading: Read the full 400-dpi page and all three enlarged bands. Checked bibliography entries6–19 word by word against both French layers and English: authors, small capitals, italic titles, accents, publication details, volume numbers, years and page ranges. Restored the smaller hanging entry layout in both French layers and the comma after Zariski and hyphen in Enriques-Severi in English entry19. The final band contains no article text beyond the distributor footer. No mathematical statement is proof-checked by this bibliographic comparison.
- Existing corrected-French entries: No inherited correction or transcription-repair item is assigned to this page. Both French layers have identical bibliography text.
- New changes: {'as-printed/typesetting': 14, 'corrected/typesetting': 14, 'English/reading': 2}
- Completed: 2026-11-18 14:48:42 UTC.

<!-- FAC-CONTINUATION-PAGE-278 BEGIN -->
#### Continuation records: FAC-20261128

Current source locators:

- `sources/french-diplomatic/fac_body.tex`, lines 3308-3336: current printed-page marker block.
- `sources/french-corrected/fac_body.tex`, lines 3308-3336: current printed-page marker block.
- `sources/english/components/080_paris_and_bibliography.tex`, lines 1-85: whole-component context; header locates printed pages 277-278.

Reader page accounts (wording retained):

- 2026-11-28 05:25:39 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01; PAGE_REVIEW.jsonl line 82.

Final bibliography fully compared in all layers, including enlarged punctuation, initials, accents and publication numbers. No new edit. All 82 printed pages have now completed the ordered continuation reading.

Explicitly listed reviewed rows: 1847, 1848, 1849, 1850, 1851, 1852, 1853, 1854, 1855, 1856, 1857, 1858, 1859, 1860, 1861, 1862, 1863, 1864, 1865, 1866, 1867, 1868, 1869, 1870, 1871, 1872, 1873, 1874, 1875, 1876.

Latest row-verdict counts: confirmed 30.

The complete event history remains in SECOND_READING.jsonl; the entries below reproduce the last event for each row.

- Rows 1847, 1848, 1849, 1850, 1851, 1852, 1853, 1854, 1855, 1856, 1857, 1858, 1859, 1860, 1861, 1862, 1863, 1864, 1865, 1866, 1867, 1868, 1869, 1870, 1871, 1872, 1873, 1874, 1875, 1876: **confirmed**. 2026-11-28 05:25:39 UTC; GPT-6 Astra; effort not exposed; FAC-20261128-01.

Complete page at 400 dpi, all three bands, and enlarged bibliography details compared with both French layers and English component 080. Confirmed entries [6]-[19], names and initials including W. V. D. as printed, J-P., accents, roman versus italic titles, all volumes, years and page ranges, the comma after Zariski in [19], and the short Enriques-Severi hyphen. Footnote-size hanging bibliography typography matches print; English bibliography framework, labels and unchanged stylistic pp. retained. No textual difference between the French layers.

Exact event references: FAC-20261128-R1847 at SECOND_READING.jsonl line 3010; FAC-20261128-R1848 at SECOND_READING.jsonl line 3011; FAC-20261128-R1849 at SECOND_READING.jsonl line 3012; FAC-20261128-R1850 at SECOND_READING.jsonl line 3013; FAC-20261128-R1851 at SECOND_READING.jsonl line 3014; FAC-20261128-R1852 at SECOND_READING.jsonl line 3015; FAC-20261128-R1853 at SECOND_READING.jsonl line 3016; FAC-20261128-R1854 at SECOND_READING.jsonl line 3017; FAC-20261128-R1855 at SECOND_READING.jsonl line 3018; FAC-20261128-R1856 at SECOND_READING.jsonl line 3019; FAC-20261128-R1857 at SECOND_READING.jsonl line 3020; FAC-20261128-R1858 at SECOND_READING.jsonl line 3021; FAC-20261128-R1859 at SECOND_READING.jsonl line 3022; FAC-20261128-R1860 at SECOND_READING.jsonl line 3023; FAC-20261128-R1861 at SECOND_READING.jsonl line 3024; FAC-20261128-R1862 at SECOND_READING.jsonl line 3025; FAC-20261128-R1863 at SECOND_READING.jsonl line 3026; FAC-20261128-R1864 at SECOND_READING.jsonl line 3027; FAC-20261128-R1865 at SECOND_READING.jsonl line 3028; FAC-20261128-R1866 at SECOND_READING.jsonl line 3029; FAC-20261128-R1867 at SECOND_READING.jsonl line 3030; FAC-20261128-R1868 at SECOND_READING.jsonl line 3031; FAC-20261128-R1869 at SECOND_READING.jsonl line 3032; FAC-20261128-R1870 at SECOND_READING.jsonl line 3033; FAC-20261128-R1871 at SECOND_READING.jsonl line 3034; FAC-20261128-R1872 at SECOND_READING.jsonl line 3035; FAC-20261128-R1873 at SECOND_READING.jsonl line 3036; FAC-20261128-R1874 at SECOND_READING.jsonl line 3037; FAC-20261128-R1875 at SECOND_READING.jsonl line 3038; FAC-20261128-R1876 at SECOND_READING.jsonl line 3039.

Image locators supplied by the reader: `work/images_20261128/p278_band1.png`; `work/images_20261128/p278_band2.png`; `work/images_20261128/p278_band3.png`.

Current French-layer difference locators (mechanical association only):

The captured diplomatic and corrected page blocks are byte-identical.

<!-- FAC-CONTINUATION-PAGE-278 END -->

