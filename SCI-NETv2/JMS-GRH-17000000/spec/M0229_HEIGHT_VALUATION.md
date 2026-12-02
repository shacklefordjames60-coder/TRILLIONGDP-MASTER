# M0.229 — Digit-corrected lemniscate valuation
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Gates remain closed.

For p=3 mod 4 prime, L(t)=integral_0^t (1-u^4)^(-1/2)du
=sum_k binom(2k,k)t^(4k+1)/(4^k(4k+1)). Its inverse is the lemniscate sine.
Put m=4k+1, j=v_p(m). For every odd i<=j, k mod p^i=(3p^i-1)/4>=p^i/2.
The floor formula for v_p binom(2k,k) therefore contributes at least
ceil(j/2); the logarithm coefficient valuation is >=-floor(j/2).
In the finite p-adic extension with alpha^(p^2-1)=p,
the coefficient valuation of alpha^(-1)L(alpha*t) is >=
-floor(j/2)+(m-1)/(p^2-1)>=0, since m>=p^j.
The series has unit linear coefficient and hence integral inverse
alpha^(-1)s(alpha*z). Writing A_n=s^(n)(0) gives
v_p(A_n)>=ceil(v_p(n!)-(n-1)/(p^2-1)).
Legendre's formula gives the exact expression
ceil((np+1)/(p^2-1)-s_p(n)/(p-1)).
Take maximum with M0.228 floor(n/p); zero derivative valuation is infinite.
Fixed p gives the leading rate np/(p^2-1) with O_p(log n) loss.
This does not prove a loss-free floor(np/(p^2-1)) bound or the coupled
entire theta-function ramp. No actual theta-lift verification.
External context: Rubinstein, https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf .

Reference budgets: n<=256, k<=1024, factorial n<=4096, odd prime<=257.
Restored all five pinned upstream metadata fixtures matching Git blobs.
Also restored missing M0.191 source and nine tests from GitHub with exact
blob hashes d9dbb53cf223c71344ddb9b8514f3ae5ec9e3df7 and
49c7e56f071f1faae040c398e068fb4197d9b85b.
Recovered baseline 399 tests, two expected failures, zero unexpected.
First expanded run failed one new test due to incorrect expected
valuation of binom(4,2)/(4^2*9): actual valuation -1, not 0.
Corrected fixture; final run 407 tests, 405 passes, two expected failures,
zero unexpected. No local Lean replay, independent certification or
production arithmetic workload.
