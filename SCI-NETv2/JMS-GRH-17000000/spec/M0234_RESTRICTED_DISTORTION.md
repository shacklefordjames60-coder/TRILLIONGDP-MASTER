# M0.234 — Restricted operator distortion
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent gates remain closed.

For compatible finite-dimensional maps T_j and an initial k-dimensional
subspace E_0, set E_j=T_j E_(j-1). If each restriction has positive
minimum gain alpha_j and maximum gain beta_j, the composition has gains
between the products of alpha_j and beta_j on E_0. Rank is preserved.
Ambient singularity is permitted; a rank loss on E_0 cannot be recovered
by later linear maps.
Transport a full-rank column basis B_j=T_j B_(j-1), G_j=B_j^* B_j.
The exact squared k-volume multiplier at stage j is det G_j/det G_(j-1).
The ratios telescope. With Q an orthonormal basis of E_(j-1), the ratio
is det(Q^* T_j^* T_j Q). The restricted squared gain bounds l_j,u_j
are equivalent to l_j G_(j-1)<=G_j<=u_j G_(j-1) in Loewner order.
Consequently the total ratio lies between product l_j^k and product u_j^k.
For full-dimensional square invertible stages this recovers determinant
multiplicativity. The ratios are invariant under a common change of basis.
For ambient dimension d and eigenvalues lambda_1>=...>=lambda_d of H=T^*T,
compression interlacing bounds the stage ratio between the products of
the smallest and largest k eigenvalues (zeros included). These may be
weaker than the transported-subspace bounds.
If H is positive definite, complete Q to a unitary [Q R]. Schur complement
or the complementary principal minor identity gives
 det(Q^* H Q)=det(H)*det(R^* H^(-1) R).
For codimension r=d-k this yields det(H)/lambda_1^r <= restricted ratio
<= det(H)/lambda_d^r. It makes the dimension-defect correction explicit,
but does not supply actual arithmetic theta metric constants.

Reference implementation accepts real rational matrices of at most six
rows/columns, transported rank <=4 and at most eight stages. Exact PSD
checks via all principal minors verify supplied positive squared gain bounds.
Reference only: no actual theta-lift operators or arithmetic theorem replay.

Observed recovered baseline: 422 tests run, two expected failures and one
provenance setup error. New focused: 8/8 passed. Expanded discovery: 430
run, two expected failures and one setup error, because M0.225 upstream
fixtures and nine M0.191 tests are not available in the recovered workspace.
Archive dependencies restored without overwrite. No full-suite pass claim.
No local Lean replay, independent proof acceptance or certified artifacts.
