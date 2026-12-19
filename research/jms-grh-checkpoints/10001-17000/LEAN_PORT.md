# Source-level formalization plan — not kernel checked
Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5.
1. Retain coordinate-dependent bounds in DenominatorBound.lean through exists_operator_ellVal_le_liftValuationBound. Existing diagonal combination lemma already avoids cancellation.
2. Prove sum of eigenvalue valuations gives determinant valuation, with nonzero witnesses for each coordinate. Preserve chosenGroupOrder and conjugate pairing charges; do not assert smaller local defect without estimates.
3. Formalize finite residue-field hyperplane avoidance and determinant-content evaluation. Prove finite coefficient descent, compatible integral and paired gauges and valuation normalization before applying to automorphic data.
4. Preserve twist and embedding quantifiers. Genuine Selmer construction, support restriction, comparison heights and independent nonvanishing remain open. No Lean source patch or kernel run.
