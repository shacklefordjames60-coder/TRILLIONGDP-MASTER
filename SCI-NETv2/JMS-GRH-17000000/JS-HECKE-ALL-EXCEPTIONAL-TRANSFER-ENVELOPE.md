# Source scale envelope for all exceptional marked primes

Continue the unpadded gauge result. Let Lx=log x, L1=log x1, B=log b, r=ceilLogLifts p, K=|Λ|. The pinned [Magnitudes.lean L75–84,419–422,486–501,530–532](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean) supplies L1≥10^6 Lx, B≥10^6 L1, Lx≥100 log B, log B≥10^12 constantBound, m≤exp(Lx/2+2), n_m≤exp(5.5 Lx+12), f≤exp(11Lx+log B/5+constantBound), a=exp(B+Lx). Its constantBound≥64 ensures these logs are positive and L1>17. Thus f≤exp(12 Lx), n_m+m≤exp(5.5 Lx+13), and r≤m because p≥2. Since K≤f and p<x1, the normalized padded transfer term satisfies
 m K ν/(fa/p)=m K p r(n_m+r)/a
 ≤m² f p(n_m+m)/a
 ≤exp(17.5 Lx+L1+17−B)
 ≤exp(3L1−B) ≤exp(−B/2)=b^(-1/2).
This uses only source size inequalities, not an instantiated numerical Data. The marked common gauge from the previous checkpoint is thus ≤(6+b^(-1/2))*fa/p for every exceptional full mark, even allowing the source padded ν.

Generalize the refined colength: [MarkOperator.lean L391–405](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L391-L405) establishes p≥13 and the required large-degree hypotheses for each l∈Λ. Hence the earlier near-inverse ε bound is universally ε13=2/(108³*13)=2/16376256≈1.22128037e−7. With sum A_l≤fa, K≤f, j=ceil(2mfa/p), the normalized product colength is at most
 C≤4(1+ε13)*fa/p+2fa/p+1/m.
Since p/(mfa)≤x1/a≤b^(-1/2) by the same scales, C≤(6+4ε13+b^(-1/2))*fa/p.

Therefore a **source-linked symbolic common error** for all exceptional full marks is E_exc=(6+4ε13+b^(-1/2))*fa/p, replacing the explicitly padded 2*loss(p)=2(log b)^2 fa/p on this branch. The exceptional-prime definition excludes p congruent ±1 modulo m, so the extra multiplier m in loss(p) is absent there. No new claim for nonexceptional primes or level N follows. The contribution to the prime-weighted exceptional sum is correspondingly at most (6+4ε13+b^(-1/2))*fa times sum_{p exceptional} log(p)/p. This is a direct upper bound on that component, not a measured global benchmark, and does not rely on actual individual marked-edge coefficients. It depends on the pinned source theorems and requires formal replay before being treated as a verified Lean theorem.

128 exact scaled-integer comparisons checked the transfer logarithm and rounding inequalities over four Lx magnitudes and four scale ratios at each step. The symbolic proof above is general under the source inequalities; the finite checks do not instantiate principal-level Data.

Next: assess the nonexceptional collision branch, level-N loss, and original global error numerator separately; only then recompute any previously verified benchmark on its own exact definition. Current global benchmark 1048.26974 versus 2 remains unchanged. Independent RH proof unresolved.
