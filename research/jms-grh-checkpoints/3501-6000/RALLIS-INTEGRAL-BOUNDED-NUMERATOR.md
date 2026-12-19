# JShackleford CMIE — remove the Hall–Littlewood normalizer from the split-factor certificate

The [coefficient-only evaluation](RALLIS-COEFFICIENT-ONLY-EVALUATION.md) used a common Hall–Littlewood stabilizer polynomial V_r to get rid of divisions in the cone formula. That fixed factor is not needed in the final denominator. A formal two-variable argument gives a finite numerator construction over an integral coefficient ring and an a priori degree bound.

## Keep positive and negative Cartan weights separate

Use the [calibrated reciprocal roots](RALLIS-SATAKE-HECKE-CALIBRATION.md) α_i and independent variables U,V. For a decreasing integer Cartan vector λ use the formal term

    U^(Σ max(λ_i,0)) V^(Σ max(−λ_i,0))
      * q^(Σ (1−i)λ_i) * P_λ(α;t).

Here P_λ is the Hall–Littlewood polynomial at t; for negative λ make it a symmetric Laurent polynomial by shifting by a central power of ∏α_i. Coefficients are integral Laurent polynomials in α_i and q and polynomials in t; this uses the usual integral Hall–Littlewood P-polynomials, not termwise integral symmetrization. Each coefficient in U,V is a finite sum. For the split Rallis scalar specialize t=q^−1, U=τ, V=q^(−M)/τ, where τ and M are as in the previous checkpoint.

Let D(U,V) be the product of 1 minus each geometric gap monomial over nonempty subsets as in the calibration note, with the positive monomial of size a carrying U^a, and the negative one of size b carrying V^b after removing the q^(−Mb) and τ^(−b) from its numerical formula. The separate degrees of D are both L=r·2^(r−1).

## Degree bound and exact cancellation

Over the fraction field, apply the sign/equality cone formula to the formal power series. In any permutation and cone, every positive gap denominator is one distinct U factor of D, and every negative gap denominator is one distinct V factor. Each size occurs at most once per sign in a given cone. Moreover the total U-degree of its base monomial equals the sum of the sizes of its positive prefixes: the minimal positive block values count those prefixes. Likewise its total V-degree equals the sum of the negative suffix sizes. Therefore when D clears its gap denominators, the resulting term has separate degrees at most L in U and V. The Hall–Littlewood symmetrization coefficients, including stabilizer denominators, are independent of U,V, so summing does not increase this bound.

The formal series has integral coefficients, as does D. It follows by coefficient comparison that the resulting numerator N=D·series is an integral symmetric Laurent polynomial coefficient-by-coefficient, of bidegree at most (L,L). In particular no separate Vandermonde or Hall–Littlewood stabilizer denominator is required. This proves cancellation before any residue substitution, even when individual cone formulas are undefined there. Construct N by collecting only the series coefficients with U- and V-degree ≤L and multiplying by D in that finite box. Express symmetric Laurent coefficients through the elementary symmetric polynomials and the inverse central product. This may be expensive as r grows; the result supplies a finite certificate, not an efficiency guarantee.

A nonunit or zero evaluation of D still requires handling genuine cancellation or a justified limiting argument. If the reciprocal-root product is not a unit, a separate precision analysis is necessary. The argument does not identify an actual local Hecke spectrum.

## Verification

For rank two, checked 5,376 modular coefficients outside the predicted degree rectangle across 96 distinct parameter cases, all zero; 1,056 coefficients inside those rectangles were nonzero. The bidegree bound above is formal, not inferred from the finite checks. Next mode of attack: export a genuine Hecke polynomial and phase, then compute the required small residue of N and D or derive a more practical coefficient reconstruction. No new bound, Lean replay or independent RH/GRH proof.
