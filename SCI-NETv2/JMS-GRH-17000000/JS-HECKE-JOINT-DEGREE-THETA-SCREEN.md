# JShackleford CMIE — joint degree and theta feasibility screen

The [pinned source theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L755-L787) requires q=P^N, r≥1, k≥2r, a^4≤q and (Nk log(q)/θ)^5 P^(3r)≤a with 0<θ≤1. From the preceding theta checkpoint, the last condition is feasible exactly when a≥B=(Nk log(q))^5 P^(3r).

Eliminating the integer a as well, an unconstrained positive integer a satisfying these two size inequalities exists exactly when max(1,ceil B)^4≤q. This follows by taking the smallest admissible integer and using monotonicity of the fourth power. It does not show that such an a occurs in the source Data record, or satisfy any additional restriction on a. With a rational enclosure [B_lo,B_hi], max(1,ceil B_lo)^4>q certifies rejection; max(1,ceil B_hi)^4≤q certifies feasibility of these two inequalities alone. Otherwise refine or leave unresolved.

There is also an exact integer prefilter before any threshold enclosure. Since P≥2, N≥1 and k≥2, Nk log(q)≥2 log(2)>1 (integrate 1/x over [1,2]). Consequently a≥B implies a>P^(3r), and q≥a^4>P^(12r). Since q=P^N, one must have N≥12r+1. This can reject a proposed cycle without any logarithms, powers, or search over a or θ. It is only a necessary condition; passing does not certify either size inequality. If the data already fixes a, do not substitute the minimum integer: check the given a against both inequalities.

The integer rounding rule was also compared with direct enumeration for 11,960 small rational-threshold cases. This is a source-level consequence, not a Lean replay or a concrete Frobenius cycle or pairing. Neither the numerical benchmark nor the independent-proof status changed.
