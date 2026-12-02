# M0.227 — Arithmetic Gram determinant bridge

Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
External proof: Levent Alpöge with Claude; shortened edition by Luke Sernau and collaborators.
NOT_CERTIFIED; project gates remain closed.

Reference: Michael O. Rubinstein, An outline of the shortened proof of the Riemann hypothesis, v1.5.7, 2026-11-29, Sections 8–10 and 14.
https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf

For a full column rank rational matrix V with dV integral, Cauchy–Binet gives det(V^T V)>=d^(-2n), with n the number of columns. Hadamard gives the upper bound product of squared column norms. A basis change U multiplies the Gram determinant by |det U|^2. These elementary identities are not the external arithmetic lower bound.

Under the external Theorems A, B and C, the logarithmic covolume upper allowance is c=n(h-m rem+E) and D(h-3E)<=c+2 delta, with h,E,delta>=0, 1<=n<=D, m>=1. Subtracting gives nm rem <= (n-D)h+(3D+n)E+2 delta. Dropping the nonpositive term gives rem <= ((3D+n)E+2 delta)/(nm). For n>=D/2 this yields m rem <=7E+4delta/D. With E=fa(log b)^4 and delta<=10D log(1+2b^2)fa(log b)^3, b>=3 implies m rem<=127fa(log b)^4. If log b>=127 this is at most fa(log b)^5.

The arithmetic Theorem C relies on completion to a basis, local twists, product formula, Hecke L-value comparisons, congruence denominators and Selmer-group estimates. Neither a generic positive Gram determinant nor the elementary rational denominator bound establishes that theorem. The near-full-rank hypothesis and all other external construction conditions must be independently justified.

Reference code computes finite rational matrix determinants, Gram bounds and conditional main-term cancellation. Matrix limits are 32 columns and 64 rows. The arithmetic premises are not verified by the code. Synthetic test inputs only. No arithmetic theta lifts, actual Xi values, local Lean replay or project certification.

Observed local baseline 383 tests, 381 passed and two expected failures. Expanded 391 tests, 389 passed and two expected failures; zero unexpected failures. Python 3.13.5.
