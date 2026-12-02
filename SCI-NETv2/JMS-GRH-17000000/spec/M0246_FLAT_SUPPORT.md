# M0.246 — Flat Hausdorff support and algebraic multiplicity
Project originator: James Marcelle Shackelford | TrillionGDP.
NOT_CERTIFIED. Independent gates remain closed.

For a feasible even moment prefix m_0,...,m_(2r), r>=1, let H_j be
its leading Hankel matrices. If rank H_r=rank H_(r-1)=k, a representing
measure exists by truncated Hausdorff feasibility. Singularity of H_r
implies a nonzero polynomial of degree <=r vanishes on its support.
Vandermonde rank then forces exactly k distinct atoms. The leading H_(k-1)
is positive definite for k>0. Solve H_(k-1)*q_low=-[m_k,...,m_(2k-1)]
to obtain the monic degree-k annihilator; the zero measure is separate.
The support is the simple roots of q in [0,1], and the masses are uniquely
determined by the first k moments. This is the univariate feasible case
of the flat extension framework; see Curto and Fialkow, arXiv:math/0507067.

Compute Newton sums s_j as traces of companion matrix powers. The weight
polynomial W of degree <k solves sum_l s_(j+l)*W_l=m_j for j=0,...,k-1.
The power sum matrix is the Vandermonde Gram of distinct real roots.
The exact masses W(root) are positive by existence and uniqueness.
Replay every supplied moment via these traces and verify the recurrence.
SymPy rational root isolation supplies intervals for every simple root.
For scale c>0, positive Fredholm multiplicities require W(root)/(c*root)
to be a positive integer. For each irreducible factor f not equal to x,
compute W*(c*x)^(-1) modulo f; it must be a constant positive integer.
If one algebraic root satisfies W(root)=c*root*k for integer k, its
minimal polynomial divides that relation, proving the factor-wide check.
An atom at zero with positive mass is not a Fredholm spectral atom.
This checks only the supplied flat finite measure, not actual Xi or GRH.

Implementation uses SymPy 1.14.0 exact rational algebra, dimension bounded
by inherited moment order 32, isolation precision 1 through 128 bits.
Baseline 541 tests (539 ordinary passes, two expected failures), focused
10/10 passed, expanded 551 tests (549 ordinary passes, two expected
failures, zero unexpected failures). Legacy archive unchanged.
No production workload, Lean replay or independent certification.
