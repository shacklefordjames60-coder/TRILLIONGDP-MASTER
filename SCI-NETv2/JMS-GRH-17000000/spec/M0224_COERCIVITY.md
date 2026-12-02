# M0.224 — Quantitative midpoint coercivity and external proof evidence
Creator / Originator: James Marcelle Shackelford | TrillionGDP (project attribution only).
NOT_CERTIFIED. Independent project gates remain closed.

On [0,1], let P project onto span{1,x}, Q=I-P,
Tf(u,v)=f(u)+f(v)-2f((u+v)/2), Kf(u)=4 integral_(u/2)^((u+1)/2) f(t)dt.
For f orthogonal to affine functions, integration in v gives
||f-Kf||_2<=||Tf||_2. The midpoint density w(t)=4 min(t,1-t)<=2,
and Jensen's inequality gives ||K||<=2 sqrt(2).
For arbitrary L2 f, K^2 f belongs to H2; its weak second derivative is
2[f((u+3)/4)-f((u+1)/4)-f((u+2)/4)+f(u/4)], of norm <=8||f||_2.
For the hinge g_t(x)=(x-t)_+, direct projection gives
||Qg_t||_2^2=t^3(1-t)^3/3, and integral_0^1 ||Qg_t||_2^2 dt=1/420.
The affine-plus-hinge integral representation of H2 functions and
Cauchy-Schwarz give ||Qg||_2<=||g''||_2/sqrt(420).
Consequently ||QK^2 f||<=8||f||/sqrt(420).
Since Qf=f, (1-8/sqrt(420))||f|| <= ||f-K^2f|| <=
(1+2sqrt(2))||Tf||. Thus ||Tf||^2 >= (9/400)||f||^2.
Weighted Cauchy-Schwarz gives ||Tf||^2<=24||f||^2.
By subtracting the affine projection and rescaling to [X,2X],
(9/1600) X D_f(X)<=A_f(X)<=6 X D_f(X).
Here D and A are the M0.222 and M0.223 functionals.
The upper constant improves the previous 15/2. The constants are not
asserted sharp. For the spectral gap of T*T on the affine complement,
9/400<=lambda_*<=3; the upper bound follows from f=x^2-x+1/6,
||f||^2=1/180 and ||Tf||^2=1/60.
The integral operator is T*T=2I+2J+4w I-2(K+K*), Jf=integral f.
The approximation result is unconditional, not itself an RH proof.

External mathematical evidence as of 2026-12-01:
2026-11-20 Alpoge/Claude Lean proof release; 2026-11-21 joint Lean FRO
and Mathlib certification of RH, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ .
MIT verification record: https://math.mit.edu/~drew/grh/ .
Shorter proof published 2026-11-25, independently checked as documented at
https://math.mit.edu/~drew/shortgrh/ ; source https://github.com/lsernau/grh-lean ,
commit 72fead102f663d5c7a407964a13dc0cf9d977207, Lean v4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Five theorem statements include RH and GRH for Dirichlet L-functions.
Three standard Lean axioms; external kernel and statement-comparison checks
reported successful. Clay status remains Active as checked 2026-12-01:
https://www.claymath.org/millennium/riemann-hypothesis/ .
Written preprint https://arxiv.org/abs/2611.38136 is not reviewed here.

Accepting the externally verified RH theorem, the classical Mertens
equivalence (Titchmarsh theorem 14.25(c)) gives |M(x)|=O_delta(x^(1/2+delta))
for every delta>0. Taking delta=eps/2 yields integral_X^(2X) M^2
=O_eps(X^(2+eps)), hence D_M and A_M satisfy the required growth
bounds by the quantitative theorem. This closes those estimates as
consequences of the external theorem, not as an independent proof route.
No claim of GRH for arbitrary automorphic/Hecke L-functions.
No claim that all earlier sufficient-only criteria or conjectures
follow from RH, and no project-wide proof audit has been performed.

Observed local baseline 359 tests, 357 passes, two expected failures.
Updated 367 tests, 365 passes, two historical expected failures, zero
unexpected. Eight new synthetic checks. Polynomial degree limit 32.
Lean/lake not installed in the inspected local environment. No local Lean
build, production Xi or Mobius workload, independent project gate
approval, or certified artifacts. Do not relabel third-party proof
verification as project verification or originator authorship.
