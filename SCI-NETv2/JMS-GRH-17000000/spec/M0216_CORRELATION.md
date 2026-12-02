# M0.216 — Quadratic correlations and fixed-shift obstruction
Creator / Originator: James Marcelle Shackelford | TrillionGDP (attribution only).
NOT_CERTIFIED. All gates remain closed.

For a bounded real step sequence a_n, S(n)=sum_(j<=n) a_j,
E_N=sum_(n<=N) S(n)^2/[n(n+1)].
Expanding gives E_N=sum_(i,j<=N) a_i a_j [1/max(i,j)-1/(N+1)].
Separating the diagonal and positive shifts h gives E_N=D_N+2 sum C_h(N),
where D_N=sum a_j^2[1/j-1/(N+1)] and
C_h(N)=sum_(j<=N-h) a_j a_(j+h)[1/(j+h)-1/(N+1)].
D_N<=1+log N if |a_j|<=1. For actual Mobius steps, RH is equivalent
to E_N=O_delta(N^delta) for every delta>0, by the M0.215 dyadic criterion.
The diagonal is already subpower; controlling the sum over shifts is the gap.
Related literature: Tao, https://arxiv.org/abs/1509.05422 .
No claim that fixed-shift or logarithmic estimates imply the required sum.

Counterexample in the class of general bounded sequences:
take a realization of independent symmetric signs with mean and every
fixed nonzero shift Cesaro correlation tending to zero. Such a realization
exists by the strong law, splitting shift products into independent
subsequences and intersecting countably many probability-one events.
Replace signs by +1 on [2^k,2^k+floor(2^(3k/4))-1], k>=1.
Only O(X^(3/4)) entries through X change. Thus the mean and every fixed
shift correlation remain zero in the limit. However on each inserted run
of length L the partial sums are A+j, j=1,...,L. Their squared sum is at
least L(L^2-1)/12, regardless of A, by completing the square.
The dyadic weighted energy B_k is at least L(L^2-1)/(48*2^(2k)),
which is bounded below by a positive constant times 2^(k/4) for large k.
Consequently fixed-shift cancellation does not suffice by itself for the
subpower energy target. This is a synthetic nonmultiplicative sequence,
not a counterexample for Mobius, Chowla or RH.

Local restoration: recovered six missing source/test files from the
existing M0.180 reference archive without replacing existing files.
Recovered kernel_inequalities_m0191.py and its test from GitHub,
matching blob hashes d9dbb53cf223c71344ddb9b8514f3ae5ec9e3df7 and
49c7e56f071f1faae040c398e068fb4197d9b85b. Baseline: 293 tests,
291 passes, two expected historical failures. Updated: 301 tests,
299 passes, two expected failures, zero unexpected. Eight new tests.
Reference limit 512 supplied steps; quadratic implementation is not
a production Mobius computation. No actual Xi evaluation, Lean build,
independent acceptance, universal proof or certified artifacts.
