# M0.209 — Mandatory correction to M0.208 normalized approximation target
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

SUPERSEDES the convergence objective (not the valid finite arithmetic identities)
in M0208_ARITHMETIC.md. The sufficiency implication was vacuous.

With A=sum d_n/n=1 and u=1/x, on k<u<k+1 the approximation h(1/u)
equals u-B_k, where B_k=sum d_n floor(k/n). Minimizing the contribution
integral_k^(k+1) |u-B|^2/u^2 du over arbitrary complex B gives
B=k(k+1)log((k+1)/k) and minimum 1-k(k+1)log^2((k+1)/k).
For k=1 this is 1-2log^2(2)>0. Thus the proposed E_N->0
is impossible for any N, independent of RH. Summing finitely many
cell minima strengthens the obstruction; no attainment is claimed.
Consequently v^T G_N^(-1) v is uniformly bounded, not divergent.
The original BSY upper bound and hypothetical-zero inequality remain
valid but cannot establish RH through this particular convergence target.

Correct replacement: the classical discrete Baez-Duarte distance,
d_N^2=inf_c ||chi_(0,1)-sum_(n<=N)c_n frac(1/(n*x))||^2 over (0,infty).
Reference: https://arxiv.org/abs/math/0202141 .
RH iff d_N->0, by the established theorem. No normalization A=1.
Let G be the Gram matrix restricted to (0,1), v_n=1/n,
M=G+vv^T the full-space Gram matrix, and b_n=integral_0^1 frac(1/(n*x)) dx.
The basis is independent: if the linear combination vanishes on (0,1),
its affine slope A vanishes on (1,2) in u, as does d_1; then induction
on k gives d_k=0 from the floor sums B_k=0. Thus M is SPD.
The exact minimizer satisfies M c=b and d_N^2=1-b^T M^(-1)b.
The correct target is b^T M^(-1)b -> 1, which remains unproved.
Do not conflate the normalized family with this distance.

The reference implementation evaluates rational bounds on finite sums
of cell minima, using the positive atanh series for log((k+1)/k),
and solves exact supplied SPD Gram systems. It does not evaluate the
actual full-space Gram matrices or run a mollifier workload.
Regression: 245 tests, 243 passes, 2 expected historical failures,
zero unexpected failures; eight new tests. No actual Xi calculation,
formal Lean verification, independent acceptance or certified artifacts.
