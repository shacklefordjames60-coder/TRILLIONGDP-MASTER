# JShackleford CMIE — calibrate the finite split factor to pinned Hecke eigenvalues

The [finite split Satake formula](RALLIS-SPLIT-FINITE-SATAKE.md) needed a normalization connecting its x_i with the actual pinned Hecke labels. This checkpoint identifies those labels and eliminates the extra square roots of the residue cardinality from the geometric factors. No genuine numerical eigensystem was found in the audited sources.

## Calibrate the polynomial before evaluating

Fix a split place w away from the chosen principal level, rank r, and a spherical eigensystem h. The pinned source identifies [T_(w,i)](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Multiplicities/HeckeEigensystems.lean#L316-L354) with the generator for the i-coordinate uniformizer double coset and uses
`P_w(X) = Σ_(i=0)^r (−X)^i q^(i(i−1)/2) h(w,i)`.
For the Satake convention of the prior checkpoint, the minuscule weight (1^i,0^(r−i)) has Hall–Littlewood polynomial e_i(x), so its normalized indicator acts by `q^(i(r−i)/2)e_i(x)`. Combining these powers yields
`P_w(X)=∏_(i=1)^r(1−α_i X)` with `α_i=q^((r−1)/2)x_i`.
Here the α_i are reciprocal roots of the polynomial in X, not its roots. A useful calibration is the central i=r generator: its eigenvalue must equal the product of the x_i, and the top coefficient of P_w is (−1)^r q^(r(r−1)/2) h(w,r). No inversion of the roots or additional volume division is intended.

At any permutation in the cone formula, replace `Y_i=τ q^ρ_i x_(σ(i))` by `Y_i=τ q^(1−i) α_(σ(i))`. All powers of q from this replacement are integral. At M=6r the q^(−M/2) already in τ is also an integral power; the separate character phase still has to be supplied. The Hall–Littlewood kernel uses only ratios of α_i, so their common rescaling cancels there.

## Check the possible geometric denominators using polynomial data

For a subset I of size a, a positive-prefix gap ratio is
`τ^a q^(−a(a−1)/2) ∏_(i∈I) α_i`.
For a subset J of size b, a negative-suffix gap ratio is
`τ^(−b) q^(−Mb+b(2r−b−1)/2) (∏_(i∈J) α_i)^(-1)`.
The factors 1 minus each of those ratios are the geometric denominators of the formula. Their products at each subset size are symmetric in the reciprocal roots. Equivalently they are determinants of I minus a scalar times the appropriate exterior power of a companion matrix with eigenvalues α_i (or of its inverse). Thus one may test these products directly from P_w without explicitly labeling Satake roots. A zero or nonunit factor is not proof that the final scalar has a pole or denominator: final summation and cancellation must still be evaluated. The stabilizer constants and apparent root-difference poles intrinsic to the symmetrization must also be handled in the combined expression.

Checked 3,780 modular prefix/suffix exponent identities in ranks 1–6. Next mode of attack: obtain one genuine list h(w,i), the phase τ and a coefficient-field embedding at the chosen principal prime, then evaluate the finite split factor, preserving multiplicities and cancellations. This checkpoint verifies a normalization and finite data contract, not a local value, new bound, Lean replay or independent RH/GRH proof.
