# JShackleford CMIE — finite Satake expression for a split Rallis factor

The [central-shift sum](RALLIS-SPLIT-SHAPE-CENTRAL-SUM.md) left an infinite sum across shapes. For a split unramified spherical eigensystem, the standard Macdonald formula turns the **whole** local sum into a finite rational expression. This supplies a symbolic input format for the removed-place calculation, not actual Satake data for the marked project.

## Combine the pinned vacuum weight with Satake

Let r be the split GL rank, q the residue cardinality, M the ambient rank in the vacuum coefficient, and π a uniformizer on the chosen side. Use Haar volume K=1 and choose Satake parameters x_i for the actual right-translation double-coset convention. For a decreasing integer Cartan vector λ, the eigenvalue of the indicator of its double coset is
`q^(Σ_i ρ_i λ_i) P_λ(x;q^(-1))`, with `ρ_i=(r+1−2i)/2`. This is the [Macdonald Satake formula, Casselman §4](https://personal.math.ubc.ca/~cass/research/pdf/S.pdf#page=13), in the Hall–Littlewood normalization; general integer λ is obtained from nonnegative partitions by a central determinant shift. It is applied to the pinned [vacuum coefficient](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/SiegelWeil/UnramifiedSeries/VacuumCoefficients.lean#L75-L79), not to a volume-normalized Hecke operator.

Let τ be the character phase and positive normalization per unit increase of Σλ_i: explicitly the inverse of b evaluated on the unitary idele (π, conjugate(π)^−1) times conjugate(χ_f(π))^M, where the inverse applies to the whole product. Then |τ|=q^(−M/2) for unitary b and Weil character. The split multiplier calculation gives vacuum weight
`τ^(Σλ_i) q^(M Σ_i min(λ_i,0))`.
Write Hall–Littlewood symmetrization as a sum over permutations σ of `∏_i x_(σ(i))^λ_i` times the usual kernel `∏_(i<j) (x_(σ(i))−q^(-1)x_(σ(j)))/(x_(σ(i))−x_(σ(j)))`, divided by the stabilizer polynomial `∏_blocks ∏_(h=1)^size (1−q^(-h))/(1−q^(-1))`. The stabilizer includes the block of zeros when present.

## Finite evaluation by sign and equality block patterns

Group decreasing λ by its positive equal-value blocks, optional zero block, and negative equal-value blocks. There are finitely many patterns for fixed r. For s positive blocks with decreasing values, write their values as `s−j+1 + Σ_(l=j)^s d_l` (d_l≥0). For t negative blocks with increasing absolute values, write their absolute values as `j + Σ_(l=1)^j e_l` (e_l≥0). This parametrizes each pattern uniquely. Each positive gap increments a prefix of positive coordinates, and each negative gap decrements a suffix of negative coordinates.

Fix a permutation and a pattern, put `Y_i=τ q^ρ_i x_(σ(i))`, and let λ0 be the minimal vector for that pattern (all gaps zero). The term at λ0 is `∏_i Y_i^(λ0_i) q^(M Σ min(λ0_i,0))`. Each positive gap then contributes a geometric ratio `∏_(i in prefix) Y_i`; each negative gap contributes `∏_(i in suffix) q^(−M)/Y_i`. Multiply that base term by one `(1−ratio)^−1` per gap, then by the fixed symmetrization kernel and inverse stabilizer polynomial. Sum over the finite patterns and permutations. This is the desired finite rational expression. The independent gap sums converge on a neighborhood of generic |x_i|=1 because M>r−1. The identity extends wherever the series is absolutely convergent and the formula is evaluated as a rational continuation; apparent poles from repeated x_i must be canceled before specialization. No p-adic convergence of the original series is being asserted.

## Verification and open input

Checked 404,128 exact sign-pattern, inverse-gap and exponent-weight assertions on 101,032 decreasing integer vectors in ranks 1–6 and finite boxes. At rank one the three patterns are the positive, zero, and negative rays and recover the previous geometric expression. These checks do not verify the actual project normalization at any marked eigensystem. Next mode of attack: calibrate x_i against the pinned split Hecke generators and export the finite Satake polynomial for one actual removed place and eigensystem. Treat any p-adic poles or cancellations in the combined expression, not termwise. No new bound, Lean replay or independent RH/GRH proof.
