# Source-level port, not kernel checked
Pinned upstream: leanprover-community/riemann-hypothesis @ 7debf309b516d638efd26ab3da8f8975bae00ac5.

1. PrimeSums.lean: use f_eq_card_aPlaces_mul. In MarkedPrimes.lean, prove the map tau -> placeOfInt(-p^o0)*tau preserves aPlaces and exchanges the two parts of a full mark, using placeOfInt_mul_mem_aPlaces_iff and inducedPlace_neg_pow_mul_of_odd. Injectivity and finite cardinality give equality of the two part sizes. Obtain sum_heckeScalingExponent = a*#aPlaces/2 and mark cardinality <= #aPlaces/2.
2. LocalDivisibility.lean line 348: retain the repeated sum cost before hl.trans h_colength_budget. Introduce a distinct source-colength allowance, leaving allowedLoss, gainExponent and every twist quantifier unchanged. Ordinary branch zero, exceptional branch retained full-mark cost, level branch m*f*b.
3. Establish sum log(p)/p<=2 log n via the factorial and floor inequality, including the n=1 empty case; use phi(q0)>=3840 and logLevelTarget_mem_Icc, log_N_mem_Icc_logLevelTarget. Derive C as in README.
4. ShortAndEnough.lean: replace coarse colength sum by d_X*C and retain d_R >= (1-b^-8)*d_X. Transport through indexLe_of_colengthDvd and indexLe_card_mul. Do not modify the gauge or normalization lemma.
5. MainInequality.lean: update private helper's index budget; retain integral_forms_long_with_completion_cost and mul_completion_cost_le. Use M>=0, b/L<=t^-104, coverage and the rational certificate for the finite-scale bound. A full source patch and Lean kernel run are still needed.
6. The Selmer and regular family input is unchanged. No independent proof or kernel verification is claimed.
