# JShackleford CMIE — bypass endpoint values with one matched lift coordinate

The [prior endpoint partition](HECKE-RATIO-THREE-ENDPOINTS.md) found three factors outside the stable-rank algebraic-part formula. A different pinned identity bypasses them **jointly**: one matched coordinate of a lift on either side of the twist determines the whole scalar. It does not isolate the individual endpoint L-values or compute a principal-level case.

## Exact extraction

Fix a lift index j with nonzero good-form source, and any nonzero y in that source. In the common tuple space define
`Z_theta = (glue j theta)^* (goodLift theta j y)`.
The [seesaw identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L978-L1003) is
`c_theta Z_theta = periodLift j y`.
The [injectivity and nonzero factor statements](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L1018-L1039) imply that Z_1 is nonzero. Pick any coordinate functional L with L(Z_1) nonzero; for example a nonzero component evaluation. Use the SAME functional on Z_theta. The ratio
`q = L(Z_theta)/L(Z_1) = c_1/c_theta`
is then nonzero and independent of which nonzero coordinate was chosen. The [Hecke-product identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/LiftVolumeHeight.lean#L171-L190) gives
`rho = q * conjugate(q)`.
This extracts rho without separate endpoint evaluations or either auxiliary twist scalar. It uses upstream results, not a new proof of the seesaw identity.

We can even use one matched nonzero series value instead of the adjoint when a point can be exported: the [same matching relation for firstFactorPairing](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L309-L321) shows that the ratio of twisted to untwisted values at the same (i,g) is q. A zero untwisted coordinate or zero series value is not a certificate and gives no division.

## Minimal-valuation certificate

If two nonzero vectors of common algebraic coordinates represent Z_1 and Z_theta and satisfy the pinned relation, a specified valuation v gives
`v(q) = min_i v(Z_theta,i) - min_i v(Z_1,i)`,
with v(0)=+infinity. This follows from proportionality, so the minimizer need not be supplied on both sides. Apply it separately after the conjugate embedding and add the results to obtain v(rho). An integral coordinate vector with some unit coordinate has minimum zero. If both vectors are certified primitive at both embeddings, rho is a local unit. Primitivity is not automatic from integral gluing, and no algebraic coefficient field or actual finite coordinates have been established here.

Compared individual-coordinate extraction with the minimum rule on 2,400 finite rational vector fixtures, 8,988 exact checks, with the first coordinate zero in 606 cases. Next mode of attack: export a genuine nonzero y and matched coordinate pair, or a genuine matched series value; confirm the algebraic field, embedding and conjugate valuations. The Gram determinants and projection-integrality test remain separate. No new bound, Lean replay or independent RH/GRH proof.
