# JShackleford CMIE — exact split central-ray contribution to one removed Rallis factor

The [removed-place correction](RALLIS-REMOVED-PLACE-CORRECTION.md) still needs the scalar of an actual removed factor. This checkpoint gives a closed expression for one explicit piece of a split factor: the central translates. It also gives a concrete obstruction to using a p-adic truncation of the complex series without additional analysis.

## Central cosets and the pinned vacuum coefficient

At a split pair {w, conjugate(w)}, let q be the common residue cardinality, r the local unitary rank, and choose the central element g that is uniformizer times identity at w and conjugate-inverse uniformizer times identity at conjugate(w), trivial elsewhere. For n in Z, the g^n represent distinct cosets of the integral local group. Each is a central double coset consisting of one right coset. In a spherical eigensystem write λ for the scalar of the translate by g; g^(-1) acts by λ^(-1). For the usual unitary realization the central translate is unitary and |λ|=1.

Write Δ for finMultiplier and M for the ambient rank used in the [vacuum coefficient](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/SiegelWeil/UnramifiedSeries/VacuumCoefficients.lean#L75-L79); M here is not the principal level. For n≥0 the diagonal saturation formula shows Δ(g^n)=Δ(g)^n: the denominator idele of each diagonal coordinate is supported on one side of the split pair, with exponent growing linearly in n. Apply the same argument to g^(-1) separately. See [diagonal saturation](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Construction/FiniteMultiplier.lean#L634-L650), [diagonal multiplier](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Construction/FiniteMultiplier.lean#L754-L763), and [norm and inversion](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/Lib/Weil/Construction/FiniteMultiplier.lean#L982-L994). The kept-lattice index is q^r for g, since exactly one side of the pair contributes r uniformizer factors; hence Δ(g)Δ(g^(-1))=q^r.

Set α=λ·vacuumCoeff(g) and β=λ^(-1)·vacuumCoeff(g^(-1)) in the untwisted character and normalization. The two rays contribute geometric terms α^n and β^n, with αβ=q^(−rM). Under the stated unitary normalization |α|=|β|=q^(−rM/2)<1 in C. Summing gives the exact central contribution

    S_central = (1−αβ)/((1−α)(1−β)).

Count the identity once. In rank one this exhausts the split local right cosets, since the group there is GL1. In higher rank noncentral cosets also contribute; S_central alone does not give the local scalar or a bound on its valuation.

## Finite arithmetic versus invalid truncation

For algebraic α,β at a specified embedding, compute the valuation from the three factors of the rational expression, rather than summing the geometric series p-adically. For example in a rank-one numerical fixture take q=11, M=4, α=β=11^(−2), and ell=5. Individual terms are 5-adic units and do not tend to zero, but the rational expression is (1+11^(−2))/(1−11^(−2)) and has valuation −1. Even a place coprime to ell can therefore contribute denominators. The example is not an actual CMIE eigensystem.

Verified 3,200 exact rational identities comparing the rational expression with finite partial sums and the exact tail. Next: export one true split-place label and its normalized central eigenvalue, and account for the noncentral part before using the full-rank removed factor. No actual local scalar, global bound change, Lean replay or independent RH/GRH proof.
