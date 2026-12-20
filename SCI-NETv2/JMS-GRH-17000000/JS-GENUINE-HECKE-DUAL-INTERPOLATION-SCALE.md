# JShackleford CMIE: recover dual even selectors at bounded p-adic cost

This works around the [dual multinomial zeros](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/5ace5ebcd4f4e443e9d0174b21c44ad92fa95a91) **by paying an explicit integral valuation cost**, not by assuming the missing residue coefficients are units. Scope: the dual even-letter projective vectors at an index-one marked origin before incorporating odd-letter subspaces or the positive-depth edge factor. The existence bound is source-matched, not compiled in Lean.

Keep the notation q=P^N, P=p^f, N even, k variables and degree a. The previous [affine digit realization](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/719c614358475efe962d3b6101b75f4a0c2e8c70) uses, in each even letter, exponents β_i<P²=p^(2f) on the k−1 non-padding coordinates. Write s for their sum and β_0=a−s. The condition a>(k−1)(P²−1) ensures positive padding. Every such coefficient satisfies
    v_p binom(a;β_0,...,β_(k−1))
    = v_p binom(a,s) + v_p binom(s;β_1,...,β_(k−1))
    ≤ floor(log_p a) + 2f(k−1).
The binary binomial valuation counts carries and is at most floor(log_p a). In the second factor the digit-sum formula gives at most the sum of the digit sums of the non-padding coordinates divided by p−1, bounded by 2f(k−1).

Take C=N/2 times that bracket. Over the fraction field, undo the multinomial factors term by term in each tensor selector; multiplying the whole selector by p^C makes all the resulting coefficients integral. Evaluating the selector now gives p^C times the padded function, including after a change of chart: the original linear coordinate change lifts to invertible integral letter matrices and introduces no extra denominator in the coefficient representation. The residue evaluations remain the delta selectors after factoring out the known p^C. Thus there is an integral dual evaluation matrix L such that on a list of representative projective vectors V, LV=p^C U with U congruent to the identity or an invertible diagonal modulo the maximal ideal (depending on normalization of the vector representatives). Its determinant is a unit in the local ring, so on these even projective lines one can get a scaled left inverse p^C exactly.

This establishes a bound for the cost of distinguishing the projective index in the even factors alone. It does not give a left inverse for the full weighted Hecke operator: the odd tensor directions, simultaneous lifting at both endpoints, and the positive-depth contributions still need control. In particular the existence of this scaled left inverse is not a new value for the full-grid bound.

Validation: 72,000 exact multinomial comparisons using independent factorial valuations and digit sums, with primes 2,3,5,7 and bounded non-padding compositions; all respected the stated cost. This checks the arithmetic step, not a full marked interpolation build. No independent proof.
