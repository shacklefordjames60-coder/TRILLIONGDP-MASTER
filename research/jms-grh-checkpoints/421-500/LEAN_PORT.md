# Source-level port plan — not kernel checked
Pinned upstream commit 7debf309b516d638efd26ab3da8f8975bae00ac5.

1. ShortAndEnough.lean: copy span_short_integralRamified_eq_top with the unabsorbed norm error x^99+4*errorUnit+2*b. Preserve the original normalization and integral source.
2. LiftVolumeHeight.lean: retain the sum of the compression height and inverse Hecke-value height immediately before liftDeterminant_height_budget_le. Keep the negative directionAmount term. Main-pair and comparison-operator estimates are unchanged.
3. LongForms.lean: generalize single-lift and chain-height allowances, retain the exact m-fold sum and scalar budget b, then use the same auxiliary completion proof. No new twist choices.
4. MainInequality.lean: use the retained short-form error, the lower-height error and checkpoint-420 index bound. Maintain the mainAmount sign and near-full-rank hypothesis. Apply the scalar bounds in README and the exact rational certificate in verify.py.
5. FitTwistsExist.lean line 247: optional later work retains the explicit sum of localDefectBound, twistError, denominatorError, chosen group and class-number costs rather than the denominatorBudget. Not used for current bound.
6. Compile and audit the resulting theorem and its axioms in the pinned upstream environment before claiming Lean certification. No independent Selmer arithmetic or RH/GRH proof is claimed.
