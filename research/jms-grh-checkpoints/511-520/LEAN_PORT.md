# Source-level port plan (not kernel checked)
Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5.
1. Retain the explicit smaller denominator budget in FitTwistsExist.lean and transport through all regular-family, comparison and main-pair height statements without changing twist quantifiers.
2. In ShortColumns.lean retain the short-basis and ramifying operator cost before absorption. Establish its scale bound using Magnitudes.lean.
3. In ArchimedeanSize.lean retain raw chain overhead; keep the existing row-size U/2 bound.
4. In Estimates.lean and ShortAndEnough.lean refine only the summed logarithmic normalization loss; do not change gainExponent or local gauges.
5. Update the MainInequality.lean budget comparison and use the explicit completion theorem. Recheck all changes with Lean and audit axioms. No kernel run performed.
