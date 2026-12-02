# M0.237 — Certified generalized eigenvalue pencils
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent project gates remain closed.

For Hermitian A and positive definite B, the pencil A-tB is congruent to H-tI with H=B^(-1/2) A B^(-1/2). Its inertia counts the generalized eigenvalues below, equal to, and above t. Exact rational Schur complement elimination from M0.236 therefore permits bisection without square roots. Repeated eigenvalues retain multiplicity.

For B positive definite of dimension n, g=det(B)/tr(B)^(n-1) is a positive lower bound for its smallest eigenvalue, since each other eigenvalue is at most tr(B). Set R=max_i sum_j |A_ij| / g. The Rayleigh quotient v^*Av/(v^*Bv) lies in [-R,R], since the symmetric/Hermitian operator norm of A is at most its maximum absolute row sum. Each ordered generalized eigenvalue is enclosed after m bisections with width <=2R/2^m. Zero radius and exact midpoint roots are handled separately. A may be indefinite or singular, but B must be positive definite.

The determinant ratio det(A)/det(B) equals the product of generalized eigenvalues. Multiplying the signed intervals using all four endpoint products encloses this ratio even for indefinite A. For A positive definite and a strictly positive certified lower spectral endpoint L, the weighted condition number of H is at most U/L, where U is the largest upper endpoint. This is not a bound on the Euclidean condition number of A or B individually. Congruent changes of basis preserve the generalized eigenvalues and determinant ratio. Initial radius and finite bisection widths may differ under congruence.

For transported bases with B=G_(j-1) and A=G_j, the generalized eigenvalues are the squared restricted singular gains, and their product is the exact volume multiplier. This links M0.234 through M0.236; it does not supply actual theta-lift arithmetic data or spectral estimates.

Reference limits: real rational symmetric matrices up to 6x6, coordinate numerator/denominator magnitude <=10^9, and at most 128 bisections per eigenvalue. Exact arithmetic; no production theta-lift computations or independent Lean replay. Observed baseline 463 tests (461 passed, two expected failures). Expanded 471 tests (469 passed, two expected failures, no unexpected failures). Eight new tests passed. No independent gate approval or certified artifacts.
