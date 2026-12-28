# JS — cyclic Frobenius all-coset separator and noncancellation rank witness

Dec 27 21:00 ET. New source-interface mathematical argument conditional on admissible K and the previously verified marked field arithmetic. It resolves noncoordinate interference for a constructed residue-field test, not the full principal-level weighted determinant or independent RH. Reconstructed benchmark remains 1048.26974 vs 2. Predecessor f2fdae765810a3abb3faaffca1a4080cf5d1451e showed coordinate-only projection fails for a noncoordinate transvection.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: UpperBound/ElementaryDivisors/TwistingData.lean letterMatrix, polyAction_X, letterRep, deepIndicator; ElementaryDivisorTheorem.lean edgeHeckeOperator; UpperBound/Divisibility/HeckeEdges.lean eq_of_origin_eq_of_mem_parahoric and h_edge. Use candidate p=535919, T=2h, all marked letters in one orbit, H singleton and residue field F_(p^T), reductions of even embeddings Frobenius^2j. In the algebraic valuation ring work in its residue field (not assume the potentially nondiscrete quotient by p is a field).

## 1. A cyclic polynomial separator

An edge into a fixed terminus reduces to L(beta^-1)^T P0 L(g)^T. Its transpose on a terminal polynomial F is L(g) P0 L(beta^-1)F. Since the last factor restricts even-letter vectors to the Frobenius conjugates of V=beta^(-T) E_r (E_r is coordinate first-r subspace), distinct parahoric cosets give distinct r-subspaces V over F_(p^(2h)). The upper-right-zero parahoric is precisely the stabilizer under beta^(-T). The odd variables can be arbitrary for this separator.

For j in Z/h, let v_j be the k variables for even letter 2j. Assume h>=r. Form a k-by-r matrix with columns
  v_j, v_(j-1)^[p²], ..., v_(j-r+1)^[p^(2(r-1))],
where powers are entrywise and indices cyclic. On the V restriction all these columns lie in the SAME subspace V^[p^(2j)], even when a window wraps around, because the coefficient Frobenius has order 2h. The variable powers themselves are ordinary polynomial powers; no inverse Frobenius on variables is used.

Let D_j be its first-r-row determinant and N_(i,t,j) the determinant replacing row i (1..r) by row t (r+1..k), preserving row order. Define
  D = product_j D_j^(p²-1),
  N_(i,t) = product_j N_(i,t,j)^(p²-1),
  S = D * product_(i,t) (D - N_(i,t)).
If V is outside the first-r coordinate chart, D vanishes identically. If V is in the chart, write V=graph(X) over E_r. Determinant multilinearity gives
  N_(i,t,j)=X_(t,i)^[p^(2j)] D_j
on the restricted variables. Thus
  N_(i,t)=X_(t,i)^(p^(2h)-1) D,
which equals 0 when X_(t,i)=0 and D otherwise. Consequently S restricts identically to ZERO on every V other than E_r. On E_r all N vanish, S=D^(1+r(k-r)), a NONZERO polynomial because h>=r and each determinant uses r distinct independent variable slots. This isolates ALL noncoordinate and coordinate cosets, not merely individual monomial rows. Rotate polynomial variables by the Frobenius conjugates of a GL_k(F_(p^T)) change of basis to isolate any chosen V instead of E_r.

Each even letter occurs once in each of r window positions. Therefore D and each N have exactly per-letter degree
  (p²-1) (1+p²+...+p^(2(r-1))) = p^(2r)-1.
S has even-letter degree
  d_sep=(1+r(k-r))(p^(2r)-1),
and degree zero on odd letters. If a>=d_sep, multiply S by degree (a-d_sep) monomials in the even variables and degree-a monomials in odd variables to obtain a source weight vector F. For a chosen V, choose these extra polynomials in its shallow coordinates. Restriction to V is multiplication by the nonzero S|V, hence injective. All other cosets are identically killed, so the selected contribution is not canceled by any other edge into that terminus regardless of global origin labels. The source invertible L(g) preserves nonzero. This proves a genuine all-coset noncancellation WITNESS at the residue-field interface under the stated hypotheses, not merely a selected formal edge term.

## 2. Actual source scales and global rank lower bound

Use source r=ceilLogLifts(p), so p^r<=pm; m²<=4x, k<=3x^5 and a=xb with b>=x^(10^12), x>=2. Then
  d_sep <= (1+k²)*4p²x <= 40p² x^11 << a
for this fixed p<2^20. In the explicit candidate h=2^7215*3^13, h>=18=r. No need to enumerate the finite field or even evaluate S concretely. Representation degree-a is sufficient for this polynomial. Source rank k-r>0 as required.

At the selected terminus the dimension of the separator witness subspace is
  R_iso = [binom(a-d_sep+r-1,r-1) binom(a+k-r-1,k-r-1)]^h.
The original depth-zero projector rank R0 has d_sep replaced by zero. Ratio bound by product factors:
  R_iso/R0 >= 1 - h(r-1)d_sep/(a+1).
With h<=f<=x^12 and r<=k<=3x^5, the loss is at most 120p²x^28/a, extremely small in the source scales. This is near-full depth-zero PER-EDGE rank, not near-full source weight rank.

For a finite actual source class set, every terminus has B=number of parahoric cosets edges. Source eq_of_origin_eq_of_mem_parahoric injects all edges into pairs (origin, transpose-origin parahoric-coset). Domain and codomain both have |classes|*B elements, so the map is bijective and every origin also has B edges. The resulting finite regular bipartite multigraph admits a perfect matching by Hall's theorem (for a terminal subset the B-times-size edge count is at most B times its neighbors). Select one edge per terminus with distinct origins. For the TRANSPOSE of the full source edge operator, use the separator witness spaces supported at each matched terminus. Their images are supported only at distinct matched origins, so are independent. Hence
  rank_residue(H) >= |classes| * R_iso.
Even without enumerating the matching, this proves the lower bound; with the specific earlier 16-edge path there are 16 distinct origins and compatible representatives. No cancellation of THESE witness subspaces can occur in the full sum. The argument is independent of actual origin-change matrices beyond their established invertibility.

This is a lower bound on residue rank; it does NOT control all elementary divisors, global weighted Gram determinant, or prove RH. In particular R0 itself can be a tiny fraction of the full source weight space. Need a stronger depth-sensitive separation for enough directions to meet the upper loss target, and independent verification of source admissibility and formal replay. Do not conflate this new proof interface with a complete instantiated level.

## 3. Verification and computational reuse

GF(3^4) model F3[u]/(u^4+u+2) checked via generator order 80; h=r=2,k=3. For all 6,643 planes (6,561 in chart), the cyclic separator evaluated nonzero only at the target for chosen independent cyclic frames. Another 13,286 mixed and dependent frame comparisons all agree (dependent frames vanish). 13,860 exact binomial ratio inequalities checked. No mismatches. Algebraic determinant identity and finite-field exponent prove the general separation; this finite model is just regression evidence, not actual source field replay. Symbolic degree is O(r(k-r)p^(2r)) independent of residue degree T except the repeated cyclic product; this replaces the naive q^(r(k-r))-class product or q-1 degree in one slot. It can be reused for Frobenius-twisted Grassmannian interpolation and residue rank certificates.

Next: derive a version controlling higher depths (jet multiplicity) instead of only depth-zero, perhaps replacing each chart factor by a power and comparing the per-letter degree budget against required p-adic depth. This is the first real noncancellation witness in the present compatible edge construction; not a complete proof.
