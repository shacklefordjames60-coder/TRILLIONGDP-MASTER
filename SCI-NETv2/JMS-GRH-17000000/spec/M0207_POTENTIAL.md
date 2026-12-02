# M0.207 — Jensen zero-counting defect
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED; gates remain closed.

U(z)=xi(1/2+(1+z)/(1-z))/xi(3/2) is holomorphic in the disk and U(0)=1,
unconditionally. Jensen's formula gives J(r)=mean log|U(re^{i theta})|
=sum_{|p|<r} m_p log(r/|p|). Circle zeros contribute zero by continuity.
J is nonnegative and nondecreasing, and r J'(r)=n(r) away from zero radii.
By monotone convergence, J(1-)=sum_{|p|<1} m_p log(1/|p|).
It vanishes iff there are no right-half-plane zeros, hence iff RH.
This is a finite-radius potential-theoretic reformulation related to the
Balazard-Saias-Yor criterion, not a claim of novelty or proof of RH.

For rho=1/2+delta+i gamma with 0<delta<1/2, its mapped zero p satisfies
|p|^2=((1-delta)^2+gamma^2)/((1+delta)^2+gamma^2).
By (x-1)/x<=log x<=x-1, its limiting Jensen contribution is between
2 delta/((1+delta)^2+gamma^2) and 2 delta/((1-delta)^2+gamma^2).
The upper bound is at most 1/gamma^2 for gamma nonzero.
The published Platt-Trudgian verification excludes off-line zeros with
|gamma|<=T=3*10^12 (https://doi.org/10.1112/blms.12460).
The classical zero-counting estimate N_all(Y)=O(Y log Y), counting both
signs with multiplicity, therefore implies J(1-)=O(log T/T).
For independently established N_all(Y)<=C Y log Y for every Y>=T
and log T<=L, sum the dyadic shells (2^k T,2^(k+1)T]:
each contributes at most 2C*(L+k+1)/(2^k T).
Summation gives J(1-)<=4C*(L+2)/T. The reference implementation
does not certify the externally supplied C,L or the zero list.
A positive upper bound, however small, cannot establish exact zero.
Further increase of the verified height cannot be assumed.

The BSY criterion uses the boundary log of zeta with a Cauchy weight
at a different normalization; no equality of the two defects is assumed.
See https://arxiv.org/abs/1306.0856 .

Observed local baseline 221 tests (219 passes, 2 expected failures).
Updated suite: 229 tests, 227 passes, 2 expected failures, 0 unexpected.
Eight new synthetic tests. No actual Xi workload, independent review,
Lean build, gate approval, universal proof, or certified artifacts.
