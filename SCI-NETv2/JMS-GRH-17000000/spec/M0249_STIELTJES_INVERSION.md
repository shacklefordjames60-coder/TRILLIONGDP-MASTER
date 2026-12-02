# M0.249 — Stieltjes inversion and finite determinant identities
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For a positive finite measure nu on [0,1], S(w)=integral dnu(y)/(w-y).
A_eta(x)=-eta Im S(x+i eta)=integral eta^2/((x-y)^2+eta^2) dnu(y).
Dominated convergence gives the atom mass at x as eta tends to zero.
If all other support is distance >=delta>0 from x, with total mass M,
alpha=eta^2/(delta^2+eta^2), then w<=A<=w+alpha(M-w). Thus
max(0,(A-alpha*M)/(1-alpha))<=w<=A. The finite model checks the gap
against every supplied atom; the generic formula does not verify it.
Reference: https://mgubi.org/docs/zettels/self-adjoint-operators-proofs.html

If normalized Xi F(z)=Xi(sqrt(z))/Xi(0) has the positive Hausdorff
representation -F'/F=int dnu(x)/(1-c*z*x), c>0, then
S(w)=-F'(1/(c*w))/(w*F(1/(c*w))). Off zero this is meromorphic and
real on real intervals avoiding poles, so Stieltjes inversion excludes
all measure there. Its isolated positive poles are x_j=1/(c*z_j),
where z_j is a zero of F of integer multiplicity k_j. The residue
is c*x_j*k_j. Any remaining measure can only be an atom at zero.
For R>0, integrate the log derivative on the negative real axis:
log F(-R)>=R*nu({0}), whereas F has order at most 1/2. Thus no zero
atom exists. The multiplicity-expanded diagonal operator T with
entries c*x_j repeated k_j times has trace sum c*x_j*k_j=nu([0,1]).
Its determinant shares the log derivative of F near zero and both
are normalized to one; the identity theorem gives equality everywhere.
This is conditional on all-order Hausdorff positivity of actual Xi
moments; the construction does not establish that hypothesis.

Reference implementation: finite rational atom lists, <=32 distinct
nodes, positive weights, exact gap check and Poisson-kernel bounds.
Finite normalized polynomial identity checks exact multiplicities and
coefficient equality, total degree <=128. Reject zero atoms, duplicate
coordinates, noninteger multiplicities and mismatched polynomials.
No actual Xi computation or meromorphic continuation by software.
Baseline 569 tests, 567 ordinary passes, two expected failures.
Focused 10/10 passed. Expanded 579 tests, 577 ordinary passes, two
expected failures, zero unexpected failures. Legacy archive unchanged.
No Lean replay, independent approval or certified production artifacts.
