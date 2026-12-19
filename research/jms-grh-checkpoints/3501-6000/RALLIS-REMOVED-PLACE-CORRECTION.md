# JShackleford CMIE — track the conductor places removed from the Rallis series

This audits the common-support requirement behind the [Rallis congruence test](RALLIS-RATIO-CONGRUENCE.md). The source does not compare two series over identical place sets: the twisted one omits the twist conductor and its conjugate. Even if the common-support operators agree at the needed precision, there can be a residual determinant contribution from the removed factors. This connects to, but is not the same as, the explicit c_Q factor in the lift norm.

## Exact place partition

Let A0 be the complement of the conjugation closure of the chosen places. The [lift series definition](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Determinant/Norms/AdjointThetaLift.lean#L607-L629) and [twist modulus description](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Determinant/Chain/Moduli.lean#L9-L17) give A_theta=A0 minus the conjugation closure of Q. Put B=A0 intersect that closure. Then B is finite and these sets are conjugation-stable and disjoint. The rank inequality and unramified and level hypotheses in [rallisSeries_union](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/SiegelWeil/UnramifiedSeries/RallisSeries.lean#L224-L255) give the exact untwisted composition on forms: the series on A_theta composed with the untwisted one on B. The untwisted character stays the same for both of these factors. The twisted series on A_theta still uses its own character.

When the two partial untwisted series are certified to be endomorphisms on the same good space (or their scalar actions on a complete list of good eigensystems are certified), let C1 be the common-support untwisted part, Ctheta the twisted part on A_theta, and E_B the untwisted removed part. Then R_1=C1 E_B and R_theta=Ctheta. For a fixed valuation with these nonzero determinants,

    v(det R_theta/det R_1) = v(det Ctheta/det C1) - v(det E_B).

In one simultaneous eigenspace the same formula holds for the three nonzero scalar actions, multiplied by its multiplicity for the total determinant. An agreement at sufficient precision on A_theta only shows the first difference is zero; the removed term must still be accounted for. If separately factorizing E_B into conjugate-place blocks, count each conjugate orbit once (in particular an inert fixed place once).

## What to check in a genuine example

For one actual allowed theta, export the finite list B and one untwisted removed-factor scalar on a fixed good eigensystem, including the precise local normalization. For the common-support congruence one still needs a justified finite-precision calculation of Ctheta versus C1; even termwise congruence in finite truncations is not enough unless truncation is justified in the chosen valuation or there is a closed algebraic expression. The pinned complex convergence and the existence of a spherical Hecke realization do not alone supply a p-adic truncation guarantee. Do not assume a removed factor is a unit merely because its place is away from the chosen principal prime.

Checked 4,800 exact assertions in 2,400 finite spectral fixtures. The common ratio was a unit in every fixture; 663 still had a nonzero determinant correction from the removed factors. This source reduction does not verify a genuine eigensystem or scalar, change the bound, replay Lean, or establish independent RH/GRH.
