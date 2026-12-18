# Source-level formalization plan (not kernel checked)
Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5.
1. Carry proposed epsilon through local gauges, gainExponent and normalization; reprove Poincare integrality. Keep colength independent and all twist/chain quantifiers.
2. FirstFactors.lean: retain raw log expression, prove sufficient scale inequalities, strengthen IsIntegralAndSmall and its existence theorem to 10000*f*m*b*log b.
3. GluingMaps.lean: retain splitting and choice-count bounds, propagate 10400 budget without altering the integral construction.
4. LiftVolumeHeight.lean: retain frame prefactor and existing conjugate norm/inner-product inequalities, propagate 10500*f*m*b*log b. Do not assume general field automorphisms preserve adjoints. Retain signed direction term and explicit denominator budget.
5. LongForms/MainInequality: use the new lower budget, preserve coverage and completion, verify rational endpoint and audit imported axioms. No completed Lean patch or kernel run.
