# Formalization and integration plan — not kernel checked
Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5.
1. Formalize paired projection and gluing identity for finite free lattices, then the operator-specific optimal clearing map. Over embedding valuation rings use determinant valuations, not DVR module length unless discreteness is proved.
2. In LiftVolumeHeight.lean identify actual integral good-lift coordinates at every relevant embedding; prove pairing-image and compression numerator control. Preserve all regular-family and twist quantifiers. Do not assume a self-dual ambient metric or that the conjugate lattice equals the original one.
3. For denominatorLe_span_trivialLift and norm_inner_starProjection_le in FitTwistsExist.lean, retain the two pairing ideals and any additional scalars. The rank-one model is not a replacement for the genuine main-pair L-value theorem.
4. Prove a uniform signed bound across all primes, including principal levels. Only then alter IsDenominatorBound or its weighted sum; no support exclusions are authorized by the finite models.
5. Retain the checkpoint-2000 conditional arithmetic allowance and unresolved normalization, comparison-height and Selmer dependencies. No Lean kernel verification performed.
