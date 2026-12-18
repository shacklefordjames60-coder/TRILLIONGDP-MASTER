# Source-level port plan — not kernel checked
Pinned upstream commit 7debf309b516d638efd26ab3da8f8975bae00ac5.

1. ColengthAtLevel.lean: retain the explicit witness sumDegreeOf(last)*(m/2+1) rather than bounding it by m*f*b*dim. Use mul_sumDegreeOf_le, k_pos, the source-rank magnitude and m_eq_two_mul_varrho_add_two. Prove the weighted level cost using logLevelTarget_mem_Icc and log_N_mem_Icc_logLevelTarget.
2. LocalDivisibility.lean: introduce a source-colength allowance distinct from allowedLoss. Exceptional branch retains the full-mark bound (checkpoint 410); ordinary branch zero; level branch the retained degree witness. Keep the same ColengthDvd and GaugeLe conclusions, twists and normalizing exponents.
3. ShortAndEnough.lean: sum the new costs through indexLe_of_colengthDvd, the near-full source dimension inequality and indexLe_card_mul. Establish the revised per-target-dimension budget without altering normalizedPoincare_mem_integralVectors.
4. MainInequality.lean: use integral_forms_long_with_completion_cost and mul_completion_cost_le, with the new index allowance, coverage, and b/L<=t^-104. Formalize the monotone rational inequality checked in verify.py. Source changes and kernel checking are not executed.
5. Selmer data and regular twist family prerequisites are unchanged. No independent construction of the crystalline representations or Stickelberger systems has been performed.
