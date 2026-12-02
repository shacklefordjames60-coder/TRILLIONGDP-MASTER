# M0.245 — Exact interval sum-of-squares certificates
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED; independent gates remain closed.

For a<b, Markov-Lukacs represents polynomials nonnegative on [a,b]
with degree bound 2r as s0+(x-a)(b-x)s1, with SOS degrees <=2r and
<=2r-2, and degree bound 2r+1 as (x-a)s0+(b-x)s1, each SOS degree <=2r.
The theorem concerns real coefficients. Supplied rational Gram matrices
are sufficient exact certificates, not an algorithm for finding them.
A symmetric PSD rational Gram matrix is decomposed by positive diagonal
pivots Q -> Q-d*v*v^T, where d=Q_ii>0 and v=Q_i*/d. Negative diagonals
or a nonzero all-zero-diagonal remainder reject the matrix. The method
extracts a weighted sum of rational polynomial squares, with positive
rational weights, and checks every reconstructed coefficient. Singular
matrices and zero blocks are allowed. Singleton intervals are evaluated
exactly, without a Gram matrix.

The M0.244 primal decomposition is checked by exact support feasibility.
The dual polynomial p must have verified certificates for p on [0,1]
and p-1 on [a,b]. The primal mass and min(m0,L_m(p)) bound the maximum;
a zero gap proves optimality. No solver or rational recovery claim.
Moment and polynomial orders 0 through 32; interval endpoints in [0,1].
Source: https://link.springer.com/article/10.1007/s10013-024-00700-3
Baseline 531 tests, 529 ordinary passes, two expected failures.
Focused 10/10 passed; expanded 541 tests, 539 ordinary passes, two
historical expected failures, zero unexpected failures. Synthetic only.
No actual Xi evaluation, local Lean replay or independent certification.
