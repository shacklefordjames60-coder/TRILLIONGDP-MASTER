# JShackleford CMIE — verify the Rallis determinant ratio by local congruence

The [Gram reduction](GRAM-RATIO-CONDUCTOR-VALUATION.md) needs v(det R_theta / det R_1) on the common target space. The pinned source identifies both operators as spherical Hecke operators, and this gives two ways to check their determinant ratio without expanding either determinant in full. Neither has been evaluated on genuine principal-level data.

## Spectrum certificate in the common source space

The [Hecke realization and common determinant](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L306-L354) apply to each twist separately and transport the determinant to the same good-form space on Y0. The pinned [eigenspace spanning and projectors](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Multiplicities/HeckeEigensystems.lean#L477-L515) give the spectral interface. On a full simultaneous Hecke eigenspace the generated spherical algebra evaluates by the same character on every member of that subspace. For a certified complete list of eigensystems on the good forms, let m_q be the dimensions of the corresponding summands and r_theta(q) the scalar of the twisted Rallis operator on the summand. Then

    v(det R_theta/det R_1) = Σ_q m_q (v(r_theta(q)) − v(r_1(q))).

Use the same labels and embedding, and certify that their summands give all good forms. The finite-dimensional space does not depend on the twist; the scalar does. At one summand, if v(r_theta(q)−r_1(q))>v(r_1(q)), its contribution vanishes. Non-unit residue data or an incomplete spectrum cannot be discarded as zero.

## A matrix test even when a complete spectrum is unavailable

Assume both matrices are available in a common local basis over a finite coefficient extension with uniformizer π. Take Smith coordinates for the nonsingular untwisted matrix S: P S Q = diag(π^h_i), with P,Q integral unimodular after an optional common scalar clearing of entries. Put E=P(T−S)Q for the twisted T. If every entry in row i of E is divisible by π^h_i, then X=diag(π^−h_i) E is integral and

    det(T)/det(S) = det(I+X).

Thus v(det T/det S)=0 exactly when I+X is invertible modulo π. It is enough to know row i of E modulo π^(h_i+1). The stronger row divisibility π^(h_i+1) is sufficient but not necessary. If the residue determinant is zero, equal valuations have failed (assuming both full determinants nonzero); this test alone does not give the size of the positive difference. If row divisibility at π^h_i fails, the test does not apply, and the two determinants can still have equal valuations. This criterion certifies just the determinant comparison. It does not establish projection integrality on all allowed forms.

Checked 8,100 exact assertions in 2,700 finite matrix fixtures. In 1,947 cases the residue certificate succeeded despite some correction entry being nonzero modulo π. Next mode of attack: find one actual matched Rallis eigenspace and its multiplicity or obtain the matrices in a common local basis to the stated precision. An individual matched eigenspace only checks that summand. No genuine ratio, new global bound, Lean replay or independent RH/GRH proof.
