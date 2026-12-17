# JShackleford CMIE: split the local Hecke hypotheses in rank two

The [previous parameter audit](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/dc7798a44a4f6c297e38843f738d47c9ebb185e5/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-RANK-TWO-PRECISION-WINDOW.md) found four-letter averaging and counting compatible, but not if n^4≤q was separately retained. The proof body in [the pinned ElementaryDivisorTheorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean) shows why that extra condition need not be imposed for the local proof if its direct uses are supplied separately.

## Proof-dependency audit

This is a source-level refactor argument for the existing local proof, not a compiled Lean patch or an independent reconstruction of its arithmetic ingredients. Keep its ring, cycle, edge, and module assumptions, fix k=2, r=1 and 0<theta≤1. The large-degree bundle is used as follows.

1. In `exists_isEdgeCondition`, retain the averaging size condition 2N(ell+2)n+n+2<P^ell (N=2ell). It supplies the existing averaging map, including the pairing divisibility, under the same weighted pairing hypothesis. Supply the residue index bound directly via the rank-two count at h=360 fN², replacing the generic large-degree defect-dimension lemma. Positivity and rank requirements are immediate at k=2, r=1 with the pinned precision.
2. In `exists_basis_det_dvd`, the proof body only uses the block range for the existing sum of deep-form dimensions. No numerical lower bound on n enters that use. Use the same determinant estimate for the original and dual edges.
3. In `exists_colengthDvd_range_pairingMap_mul_edgeRestriction`, keep the upstream precision and its linear algebra. The further degree-dependent inequality absorbing the comparison loss is N c_0≤c_div, with c_0=4 fN and c_div=Nn(1/P²+1/(2P)). This direct condition is precisely n(P+2)≥2 c_0 P². Without it the same arithmetic would retain the larger additive coefficient c_div+2N c_0 rather than compressing it to 3 c_div.
4. At the top-level `elementary_divisors`, the weighted pairing exists from n<q. That weaker inequality already follows from the stated averaging bound. The final mapping to the quotient adds no large-degree requirement.

Thus the local proof has direct rank-two checks for counting, averaging, pairing existence and the comparison loss, with no separate n^4≤q requirement at these call sites. This conclusion depends on reusing the stated upstream lemmas, including the weighted pairing and deep-form estimate, and on carrying out the proof substitutions above. It does not modify other uses of the original size bundle elsewhere in the argument.

## Exact example

For f=1, N=4, theta=1/10 and the prime P=2^31−1, use n=519609437953493 from the sufficient rank-two counting bound. Exact arithmetic gives 33n+2<P², n<q, and n≥68719476641, the ceiling needed for the comparison loss. But n^4>q. This makes the distinction concrete: the source-level direct checks fit a four-letter instance that the auxiliary fourth-power size rule excludes. This example checks the scalar inputs; it does not construct or run a Hecke operator at that instance. Next: formalize the local split, then identify separately which downstream arithmetic stages still need the original size assumption. No independent Riemann proof follows.
