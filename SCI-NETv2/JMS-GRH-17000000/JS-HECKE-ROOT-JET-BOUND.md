# JShackleford CMIE: a characteristic-p root bound from one univariate jet

2026-12-15 Eastern. Partial independent derivation in the residue-field polynomial model; the stronger general root inequality and the arithmetic Hecke estimate are not established here.

## Setup

At a simple root and an anchor letter i, relabel the cyclic letters by s=(letter−i) mod N and put w_s=P^s, q=P^N, w_0=1. Write X_s for the lower-height root variable, Y_s for its higher-height partner. Fix all other exponents and the degree d_s in each root pair; this sector is preserved by the root SL₂. Work in characteristic p on the chart X_s=1, with z_s=Y_s/X_s. The affine lowerings substitute z_s↦z_s+c_s t^{w_s} with c_s∈{±1}, c_0 normalized to 1, and t∈F_q. This follows from the alternating standard/inverse-transpose actions and the residue Frobenius relation. The simultaneous Weyl swap reverses the two coordinates (with signs) in every letter. Let m be the minimum total Y-degree in the root orbit in this sector; take a nonzero coefficient of F(z) at e with sum e_s=m. Individual degrees satisfy u_s≤d_s for every monomial z^u of F.

## Direct argument

For b=(e_s)_{s>0}, straighten the affine curve by writing z_s=v_s+c_s z_0^{w_s} for s>0, and let H_b(z_0) be the coefficient of v^b in F after this change. The substitutions replacing any v_s by the curve term increase ordinary total degree, since w_s>1. At total degree m the change therefore leaves the homogeneous part unchanged; in particular H_b has nonzero coefficient at degree e_0.

Every translate F(z+c*t^w) lies in the ideal of ordinary total degree ≥m. In local coordinates about any t, after curve-straightening, the increments in the original z coordinates have zero constant term: z_0=t+u, z_s=v_s+c_s(t+u)^{w_s}. The vanishing order remains ≥m. Extracting v^b shows (z_0−t)^{m−|b|} divides H_b for each t∈F_q. Hence (z_0^q−z_0)^{e_0} divides H_b, so deg H_b≥q e_0. This uses the elementary distinct-root multiplicity argument, as in the published root lemma's Stepanov count, without its iterated filtration.

Set D=Σ w_s d_s. The Weyl swap belongs to the orbit, so ∑(d_s−u_s)≥m for every nonzero monomial z^u of F. In H_b, a monomial contributes only if u_s≥b_s for s>0, and its exponent of z_0 is Σ w_s u_s−Σ_{s>0} w_s b_s. (Some binomial coefficients may vanish; none can increase this exponent.) Thus deg H_b≤D−m−Σ_{s>0} w_s b_s. Combining gives
```
D ≥ (q+1)e_0 + Σ_{s>0}(w_s+1)e_s.
```

The true nonpositive-defect inequality at this anchor would require
```
D ≥ (q+1)e_0 + 2 Σ_{s>0} w_s e_s.
```
The discrepancy is precisely Σ_{s>0}(w_s−1)e_s. Therefore the direct argument proves the required root inequality at any anchor where the least-height term has all its higher-variable exponent at that anchor. It also gives a quantified relaxation everywhere, but no bound small enough to use that relaxation in the actual Hecke estimate.

## Faster-path decision

Use the univariate proof when the least-height term is concentrated in a single letter and only the corresponding root/anchor inequality is needed. Do not claim it handles all anchors: choosing an anchor with e_0=0 does not eliminate the missing weighted contribution. For general exponents, the next useful sharpening is a lower bound on the *weighted* order lost at the Weyl chart, rather than another calculation of low-rank coefficients. Keep the published stronger root lemma as an upstream dependency until that sharpening is established independently.

Sources: [upstream polynomial multiplicity count](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L56-L83); [least-height root lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/RootLemma.lean#L1051-L1069). No Lean run or new finite arithmetic test claimed.
