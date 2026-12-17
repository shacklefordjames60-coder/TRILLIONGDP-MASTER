# JShackleford CMIE: sum a full low-digit depth block without enumeration

This is an exact evaluation of a slice of the [previous upper bound](JS-HECKE-RANK-THREE-SECOND-INCIDENCE-SECTOR-SUM.md), not an evaluation or proof of the combined Hecke bound.

Fix one first-contraction depth e_l at an odd slot l, fix all other depths and the outside degree vector, and write e_l=HP+x with 0≤x<P, restricted by the allowed depth interval. In the variable corner formula, b_l changes by −P per step and D_l changes by −2P. Thus the numerator margin changes by −P w_{i,l} when l is an edge endpoint and by +P w_{i,l} otherwise. In the phase N=20, for even i the possible exponents of w_{i,l} are 1,3,…,19. After division by P^19 the absolute slopes are P, 1/P, 1/P³,…,1/P^17. Each occurs once as the edge rotates, and the slope of size P is negative.

For each of the nine fractional slopes the affine argument varies by strictly less than one across the block. Its ceiling has at most one jump, and clipping at zero cannot add another jump. The integer-slope ceiling is affine and its clipping at zero creates at most one further breakpoint. Its integer breakpoint and each fractional jump can be found by solving the corresponding linear integer inequalities, without inspecting individual depths.

Between these breakpoints each residual dimension factor before clipping is affine in x. If any is nonpositive, the product is zero. Intersecting the ten positivity inequalities with each interval leaves at most one integer interval per piece. The product there is a polynomial of degree at most ten, so for a piece starting at a and of length L its sum is exactly
```
sum_{m=0}^{min(10,L−1)} binomial(L,m+1) Δ^m f(a).
```
This follows by expanding the degree-ten polynomial in the binomial basis and summing that basis. At most eleven values per piece suffice, regardless of P. The same argument covers a partial block at the maximum allowed depth.

An exact integer regression replayed this piecewise polynomial accumulator against direct summation on 120 small model slices using the corresponding signed slopes; that checks the accumulator, not the arithmetic bound for the actual operator.

**Next mode of attack:** aggregate whole high-digit ranges or find a global inequality on the slice totals. This only removes one low-digit loop at a time; it leaves all the other depth coordinates and all sector sums open. No independent RH proof or certification.
