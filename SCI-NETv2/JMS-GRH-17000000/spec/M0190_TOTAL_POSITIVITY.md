# M0.190 — Total positivity and proof-path audit

Creator / Originator: James Marcelle Shackelford | TrillionGDP.
Attribution is not independent approval. NOT_CERTIFIED; all execution gates closed.

## Classical RH equivalence
Let F(z)=Xi(i sqrt(z))/Xi(0)=sum b_k z^k, b_0=1, and b_k=0 for k<0.
The Aissen–Edrei–Schoenberg–Whitney theorem characterizes one-sided
Pólya frequency sequences by generating functions
exp(gamma z) prod(1+alpha_j z)/prod(1-beta_j z), with nonnegative
parameters and summable alpha_j,beta_j. Since F is entire, no positive
beta_j can occur (no cancellation at positive poles). Its order is
at most 1/2, excluding a nonzero exponential factor.
The paired Hadamard product and Xi's evenness therefore give
RH iff every finite minor of T_ij=b_(j-i) is nonnegative.
This is a known criterion, not a proof of the inequalities.
References:
https://pmc.ncbi.nlm.nih.gov/articles/PMC1063359/
https://doi.org/10.1016/j.aim.2025.110760

## Exact bounded implementation
Cauchy–Binet: det(H_n^shift)=sum over n-element index subsets S
of prod(x_j^(1+shift), j in S) prod((x_b-x_a)^2, a<b in S).
The implementation checks rational real signed nodes; the identity
itself holds over complex numbers as well. It is not a positivity
argument for complex Xi nodes.
Dual Jacobi–Trudi: s_lambda=det(e_(lambda'_i-i+j)).
For the Xi coefficient sequence b, this provides a formal symmetric
polynomial specialization; nonnegative evaluations are not assumed.
All ordinary Schur specializations being nonnegative would imply
skew Schur nonnegativity via Littlewood–Richardson coefficients,
and hence all Toeplitz minors. No such universal result is established.

## Noncircular counterexample
For the positive measure (2 delta_0 + delta_1)/3, the cosine-hyperbolic
transform is F_*(z)=(2+cosh(sqrt(z)))/3.
Every Taylor coefficient is strictly positive; b_0=1 and
b_k=1/(3(2k)!) for k>=1. Yet the consecutive Toeplitz minor with
rows (0,1,2,3), columns (1,2,3,4) is exactly -17/362880.
The previous 3-by-3 consecutive minor at the same offset is 1/2160.
Thus positivity of the input measure, positivity of all coefficients,
and entire order at most 1/2 do not suffice for PF infinity.
This is a positive measure fixture, not an actual Xi kernel or RH counterexample.

## Scope and release
The scan checks every minor of order <=4 in a supplied square matrix
of size <=8, and stops on a rigorously negative upper endpoint.
Single exact minors of order <=8 and interval minors of order <=6
are supported. Missing coefficients are rejected, not zero-padded.
Actual Xi coefficients were not evaluated. All evidence is synthetic;
no independent acceptance, Lean build, or GRH family extension.
Historical expected failures remain. Next theorem obligation: prove
all-order Toeplitz nonnegativity for the actual Xi coefficients or
supply a rigorous counterexample; do not count finite tests as proof.
