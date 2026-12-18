# JShackleford CMIE — direct local certificate for the Hecke-value ratio

The [twist numerator transport](TWIST-NUMERATOR-TRANSPORT.md) identified the scalar rho = heckeValueProd(j,theta)/heckeValueProd(j,1), and one way to calculate it via paired valuations of auxiliary twist factors. The pinned source gives a second interface: **do not extract the auxiliary complex twist factors at all**. Read the signed ratios for actual critical pairs and, where available, their normalized algebraic parts. This is a source reduction, not a computed principal-level determinant.

## Exact local formula

The [pinned decomposition](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L501-L545) gives
`rho = normQ^e * (product of the signed critical-pair ratios)^2`,
with k/2 main pairs and 5m ramified pairs. Keep the signed twist on each factor. At any fixed valuation where the factors are defined,
`v(rho) = e v(normQ) + 2 sum v(ratio_i)`.
For the comparison at an allowed principal-level prime with the existing coprimality hypothesis, the first term is exactly zero. If all inputs are in one finite coefficient extension and v is normalized to its uniformizer, the correction to the comparison determinant arising from rho is consequently a multiple of 2d at that prime. This is a consistency check, not a nonnegativity claim; negative contributions are allowed. It does not assert evenness in the normalization v(ell)=1 in a ramified extension.

For each critical pair with a verified lift-rank witness, the [ratio theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/OneLift/HeckeValues/TwistedRatio.lean#L195-L221) replaces the ratio by A_i(theta^sign)/A_i(1), the quotient of normalized algebraic parts. The factor multiplying those parts is independent of the twist and cancels. That replacement uses a rank witness and the section assumes z≥2; the full product also includes z=1 factors when the corresponding upper endpoints are positive. Those entries need a separate verified formula or input. They are not set to units, not omitted, and not inferred from real absolute values under a p-adic embedding.

## What one genuine case would require

At the same j, principal prime, twist and embedding, record the main and ramified factor identities and their signs. For each available algebraic part, a valuation certificate consists of a power of the uniformizer times a unit (certified by its nonzero reduction), not extra digits of the full complex value. Record the rank-one endpoint issue separately if it applies. Then add v(det H_1)−v(det H_theta) from compatible bases. For projection clearing rather than determinant comparison, the actual integral lift lattice and numerator residues are still required. No list of numerical algebraic parts or compatible Gram determinants is supplied by the particular symbolic lemmas audited here.

Checked 7,200 exact arithmetic assertions in 2,400 rational fixtures, including 1,896 conductor-unit and 504 conductor-nonunit cases. The factorized valuation, explicit rational determinant ratio, and uniformizer-normalized parity identity agreed. These checks are not a genuine automorphic evaluation. Next mode of attack: find the pinned z=1 valuation interface or export one actual main-pair valuation. No new grid bound or independent RH/GRH proof.
