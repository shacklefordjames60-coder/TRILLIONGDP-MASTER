# JS-SINGLE-PLACE-QUOTIENT-PROJECTION-LATTICE

2026-12-28 — delayed early-afternoon checkpoint; not an independent proof or actual Hecke evaluation.

## Source reduction
Pinned upstream leanprover-community/riemann-hypothesis commit 7debf309b516d638efd26ab3da8f8975bae00ac5, src/New/OneLift/TestedForms.lean: mem_sup_ker_sup_range_of_isOrthogonalToFalseLifts, innerAt_eq_zero_of_mem_ker_sup_range, normSqAt_starProjection_le. For any certified split off-level w, define E as the central projection action, A as the Hecke polynomial at the lift root, N=ker E+im A. With Z contained in im E intersect ker A, the source gives y in Z+N for every false-lift-orthogonal test y, and N orthogonal to Z for every conjugate inner pairing. In particular Z intersect N=0 and projection is the Z component on Z+N. One w gives a conservative input enlargement; equality with the global admissible test lattice is not asserted.

## Exact conditional local lattice formula
Assume these spaces and the ambient integral lattice admit finite coordinates over the local fraction field K of a DVR R, with ambient integral basis identifying L=R^m. Let Z be represented by an m-by-d full-rank matrix C. Choose a saturated R-basis B of the annihilator of N in (R^m)^*, with rank q. Its row module is a direct summand, so B:R^m -> R^q is surjective and ker_K B=N.

For y in L intersect (Z+N), write y=C a+n. Then BC a=By is integral. Conversely, if BC a is integral, a lift y in R^m with By=BC a exists by surjectivity; y-C a lies in N. Thus the projected coordinate lattice of the one-place enlarged domain is exactly J_w={a in K^d : BC a in R^q}, with no conjugate Gram inverse. For a DVR Smith decomposition U(BC)V=diag(pi^{s_i}) (rectangular zero rows allowed; negative s_i permitted), J_w=V diag(pi^{-s_i}) R^d. Saturation of the annihilator is essential, not merely any rational left-nullspace basis. The actual global admissible projection lattice is contained in J_w. If a sufficient denominator inequality already holds on J_w, it holds for the actual test inputs; intersecting genuine test-place constraints can improve the bound, but is not required to obtain this conservative certificate.

When d << m, after obtaining a saturated annihilator basis, the remaining Smith problem is q-by-d, and the projection certificate uses d Smith directions rather than evaluating a Gram inverse on every test vector. Construction of B may itself be costly; no genuine runtime factor claimed. The prior dual-pairing output constraint must still be verified. This is a source-dependent linear algebra reduction, not a theorem formalized in Lean.

## Finite exact model checks
p=3, common denominator 81; B=[I_2 | (t1,t2)^T], C constructed so BC=U diag(3^s1,3^s2) V, U and V integral shears, and the last coordinate of Ca is a1+2a2. Enumerate s1 0..3, s2 s1..4, t1,t2,k -2..2, u,v -12..12 with a=(u+k v,v)/81. Compare integral BCa with the Smith-direction criterion, validate B(Ca) identity, and for accepted cases construct y=(BCa,0) and check y-Ca in N. 1093750 exact fixtures, 2372750 checks, 61750 accepted, 55450 accepted with nonintegral Ca, 0 disagreements. This fixture is not genuine Hecke data.

## Blocker
Need actual admissible split place, finite basis C, full saturated annihilator B in the genuine ambient integral coordinates and all-place dual pairing output lattice. Actual benchmark remains 1048.26974 vs 2; no new full-grid value, proof, certificate approval or deployment. This reduction is reusable for exact projection/denominator calculations in finite-dimensional local lattice problems.
