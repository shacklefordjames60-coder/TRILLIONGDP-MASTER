# Source integration plan — not kernel checked
Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5.
1. Formalize the finite free DVR clearing module and prove its length via Smith exponents. Prove the rank/depth bound using minors and Cauchy–Binet, with zero matrices and rectangular leakage handled explicitly.
2. Formalize the integral resultant Bezout certificate and polynomial projector on an invariant direct sum. Prove commutator divisibility by telescoping powers. For several separators require the SAME projector.
3. In LiftVolumeHeight.lean distinguish the actual good-lift range from the larger Hecke kernel and the false-lift-orthogonal admissible space. Establish integral lattice/gauge compatibility at each embedding; do not assume a finite free DVR lattice over the entire algebraic closure without proof.
4. Prove actual spectral separation or modular invariance and uniform local bounds for comparisonOp on the good-lift range. Independently control main-pair scalar denominators; preserve all twist/embedding quantifiers from FitTwistsExist.lean.
5. Only then replace the existing clearing costs in determinant-height estimates and aggregate in LongForms/MainInequality. No completed Lean source patch or kernel run.
