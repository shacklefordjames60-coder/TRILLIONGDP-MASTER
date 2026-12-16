# JShackleford CMIE: direct rank-two defect count

Research checkpoint, 2026-12-15 Eastern. This proves one rank-two defect-dimension inequality without the upstream polynomial packing or translating-flag detection lemma. It does not estimate the actual higher-rank Hecke operator or prove RH.

Take an alternating even/odd cycle of length N, P≥2, q=P^N. Write S_h for the rank-two prescribed-degree-n defect subspace in the pinned source: the adjacent root threshold is h≥0, with zero coefficients required on prohibited exponents in every Levi translate. In rank two the two blocks have size one, so the Levi is diagonal, and every monomial is scaled by a unit. Thus dim S_h counts precisely the nonnegative integer exponent arrays α of letter degree n with all root defects ≤h.

For a perturbation δ, the defect at letter i is δ at row 1 (even i) or row 0 (odd i), plus
```
sum_s sign(s)*P^((s-i) mod N)*(δ_(1,s)−δ_(0,s)) / (q−1),
```
where sign is + at even letters and − at odd. For each passing α, add in each letter a cell of perturbations (u,1+v−u) with 0≤u,v<1. This cell is nonnegative, has area one (Jacobian one), and δ at each row and |δ_1−δ_0| are at most 2. The absolute positive cost of the perturbation is at most 2+2/(P−1)≤4, because the sum of cyclic weights is 1/(P−1).

Choose σ to be P²−1 in row 0 at each even letter and zero elsewhere. Its defects are −1 at even letters and −P at odd letters: sum the geometric series of even or odd powers of P in the definition. Translate every cell by (h+4)σ. Its defect is now nonpositive at every letter. In coordinates (first row, total degree) the unshifted cells at different α are disjoint up to boundaries: the first-row interval starts at its integer and has width one, and the total-degree perturbation is in [1,2). Common translation preserves disjointness and each product cell has volume one.

Write T=(h+4)(P²−1). The cells fit inside the nonnegative zero-defect cone and the degree intervals [n+T+1,n+T+2] at even letters and [n+1,n+2] at odd letters. At rank two the ambient slab volume in a degree interval [d,d+1] is d+1/2 by integrating the triangle slice in (first row, degree). The preceding direct rank-two volume result makes the cone fraction 1/(q+1). We obtain the rational all-n bound
```
(q+1) dim S_h ≤ [(n+T+3/2)(n+3/2)]^(N/2).
```
Here q+1 is the rank-two index for choosing a line in the residue-field plane. If h=3t and t≥6 (as in the source rank-two hypotheses), h+4≤4t, and n+T+2≤n+4t P², so the slabs fit the upstream upper degree budget. The bound uses the previous direct volume argument, not the general signed permutation theorem.

Exact regression: 80 length-two parameter sets (P=2,3,5,7; n=0,1,4,20,80; h=0,1,5,10), checked by enumerating exponent pairs, evaluating both defects after clearing q−1, and checking 214,768 translated cell corners. Every count satisfied the claimed inequality. The proof, not the finite regression, covers the other cycle lengths.

**Faster-path decision:** for k=2 count disjoint unit cells directly; all Levi translates are diagonal, so packing is unnecessary. Do not extrapolate that simplification to k≥3: a non-diagonal Levi mixes coefficients, and thickening along the other roots can create positive defect. The useful general target remains a substitute for detecting a nonzero coefficient after a genuine Levi translate, or a direct dimension bound ignoring those extra constraints only if its weaker constant still fits the Hecke budget.

Sources: [upstream defect comparison and packing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L665-L755); [CMIE direct rank-two cone volume](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/3a68bc779e8f029a17bbe1bb5bac3a94ec190169/SCI-NETv2/JMS-GRH-17000000/JS-PIERI-RANK-TWO-DIRECT-VOLUME.md).
