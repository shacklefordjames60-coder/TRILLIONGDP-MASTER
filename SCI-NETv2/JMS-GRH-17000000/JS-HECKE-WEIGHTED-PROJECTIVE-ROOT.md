# JShackleford CMIE: weighted projective proof of the residue-field root inequality

2026-12-15 Eastern. This extends the previous two-letter proof to arbitrary cycle length in the characteristic-p residue-field model. It independently derives the published least-height root inequality in that model; it does not derive the mixed-characteristic, higher-precision root estimate, aggregate Hecke bound, or RH.

## Setup

Reanchor at the letter being tested; put w_s=P^s (0≤s<N), q=P^N, and w_0=1. Work in one fixed sector of root pair degrees d_s and other exponents, invariant under the root SL₂. Let F be the dehomogenized polynomial with coordinates z_s=Y_s/X_s, Y_s the higher-height variable. After normalizing the first coordinate, residue-field lowerings are the coupled translations z_s↦z_s+c_s t^{w_s}, t∈F_q and c_s a nonzero sign, c_0=1. The simultaneous Weyl swap takes the origin to the all-infinity chart. Let m be the least total high-variable degree in the orbit in this sector, and e a nonzero coefficient of F at that ordinary degree. Write D=Σ_s w_s d_s.

The orbit condition gives vanishing order at least m at all q+1 rational graph points, including infinity, on the graph z_s=c_s z_0^{w_s}. This is ordinary local order in the ambient product of projective lines: translations give the finite points and the Weyl swap gives infinity.

## Weighted normal coordinates

In the finite chart write x=z_0 and v_s=z_s−c_s x^{w_s} for s>0. Expand
```
F(x,(v_s+c_s x^{w_s})_s)=Σ_b H_b(x) v^b.
```
The minimum normal weight λ of the nonzero coefficients is measured with positive weights C_s=q+1−2w_s, so λ=min{Σ_s C_s b_s : H_b≠0}. Positivity follows from 2w_s≤q for s>0. In the original ambient total degree at x=v=0, replacing z_s by v_s+c_s x^{w_s} leaves the initial homogeneous part unchanged, since w_s>1. Thus H_(e_1,...,e_(N−1)) is nonzero and λ≤Σ_{s>0} C_s e_s.

In the infinity chart use u=1/x and v'_s=1/z_s−c_s^(-1)u^{w_s}. On the overlap of the two charts along the graph,
```
v'_s = −v_s/(c_s x^{w_s} z_s).
```
Each coordinate changes by a unit times itself, with no other normal variable mixed into the linear part. Trivializing the multihomogeneous form in the infinity chart multiplies its finite-chart value by x^(−d_0)∏_{s>0} z_s^(−d_s). Since all C_s>0, this unit and the normal-coordinate units act on the lowest-weight coefficient layer by their values at the graph; all corrections have strictly higher normal weight. Therefore if b has weight λ and H_b≠0, its infinity-chart coefficient is
```
H'_b(1/x) = nonzero constant * x^(−D+2Σ_{s>0} w_s b_s) H_b(x).
```
In particular this coefficient pair defines a nonzero section of degree L_b=D−2Σ_{s>0} w_s b_s on P¹. This does not require any global splitting of higher layers, only the explicit diagonal transition on the first nonzero weighted layer.

At each finite rational point and at infinity, a regular change to the (base, normal) coordinates preserves ambient order at least m. Extracting the same normal coefficient yields order ≥m−|b| in the base coordinate. If m−|b|≥0, count zeros with multiplicity in the section to obtain L_b≥(q+1)(m−|b|). If it is negative, the same inequality follows because a nonzero section has L_b≥0. Consequently
```
D ≥ (q+1)m−Σ_{s>0} C_s b_s
  = (q+1)m−λ
  ≥ (q+1)e_0 + 2Σ_{s>0} w_s e_s.
```
This is the required zero-or-negative defect at the anchor: D−2Σ_s w_s e_s≥(q−1)e_0. The argument can be reanchored at every letter. The chosen b need not equal e off the anchor; taking the minimum with exactly these weights is what makes the comparison work. The empty-normal-coordinate case uses simple projective zero counting.

## Faster path and proof boundary

This replaces the affine missing-term argument and the single-graph-factor restriction with one weighted leading layer and projective zero counting. No flag enumeration or polynomial-packing theorem is used to derive this root lemma. The separate arithmetic passage from valuation-plus-weight at nonzero precision, and the final Hecke defect-space and global estimates, are still open in this independent approach. In particular the proof uses exact residue-field Frobenius; it cannot be substituted at higher precision by ignoring the Frobenius error. Next test whether the coordinate transition has a usable filtered analogue over the relevant truncated valuation ring, or whether a counterexample forces a different method. No Lean run claimed.

Sources: [published characteristic-p root lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L1051-L1069); [preceding CMIE projective two-letter derivation](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/a2a61d9c605cbc65fcd92e573124f2344621158c/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-TWO-LETTER-PROJECTIVE-ROOT.md).
