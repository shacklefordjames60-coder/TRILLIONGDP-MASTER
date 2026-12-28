# JShackleford CMIE — determinant-optimal projection clearing at the actual source interface

Dec 28 11:00 ET. Continues d7621242082b5e0b253548861926097d7deb9fbe, returning to the actual projection denominator requirement. This is a conditional local lattice theorem and source audit, not an evaluated principal-level instance, fresh Lean replay, or independent RH proof. Reconstructed benchmark 1048.26974 versus 2 unchanged.

## 1. Correct the input and the objective

Read pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5, src/New/Determinant/Twist/FitTwists.lean: ClearsProjection, HasDenominatorsLe, IsDenominatorBound; src/New/Congruences/FitTwistsExist.lean: DenominatorLe.clearsProjection.

The actual source asks for an endomorphism Lambda of the good-lift range Z, with controlled determinant norm, which makes Lambda(pr_Z y) integral for EVERY integral ambient y orthogonal to the false lifts. The preceding inverse-free scalar test on the compressed comparison operator H^{-1}N is not by itself this witness. The source allows a non-scalar endomorphism and charges determinant, not max scalar exponent. Also HasDenominatorsLe has a distinct mainPair inner-product assertion; neither this nor the full m-fold twist family follows from projection clearing alone.

## 2. Optimal determinant clearing using the ambient pairing image

Work conditionally in a finite discretely valued coefficient field K, R its valuation ring, uniformizer pi and v(pi)=1. Let L=R^d in a verified integral basis of the good-lift target Z. Let A be the lattice of all permitted ambient test inputs (integral and orthogonal to false lifts), with a verified generating family y_1,...,y_n. Assume finite generation and that the projection is K-linear in these coordinates. Their projections form the rectangular matrix C in K^(d x n). In a compatible Gram convention, C=H^{-1}B, where H is the Gram matrix of the target basis and B is the matrix of all target/ambient pairings, not merely the square comparison numerator from the preceding letter.

Set J=L+C R^n. It contains L and is a full lattice. In the source the target forms themselves are among admissible inputs (orthogonal to the false-lift subspace), so in the verified lattice representation J=pr_Z(A); retaining L+C R^n is also a conservative sufficient enlargement even if this inclusion is not independently established.

Choose common scaling pi^s making H'=pi^s H and B'=pi^s B integral. Then
  delta = length_R(J/L)
        = v(det H') - v(I_d([H' | B'])),
where I_d is the ideal of maximal minors. This is the zero-shift augmented-column formula in the previous checkpoint, now using the genuine projection inputs.

Smith diagonalization of J relative to L gives J=U diag(pi^{-a_i}) R^d with U in GL_d(R) and a_i>=0. The endomorphism
  Lambda = diag(pi^{a_i}) U^{-1}
maps J onto L and v(det Lambda)=sum_i a_i=delta.
For any competing invertible clearing operator with Lambda'(J) subset L, lattice-volume monotonicity gives v(det Lambda')>=delta. Thus delta is the minimal determinant valuation for clearing the enlarged module J, and exactly optimal for the source projection when J=pr_Z(A). A scalar clearing pi^{max a_i}I costs d*max a_i instead. The non-scalar method never costs more and can be d times cheaper when only one direction has a denominator. This is the proper optimization objective for ClearsProjection.

For ramification degree e_K over Q_l, the absolute norm of the determinant is l^{-delta/e_K}. The source condition exp(-d*r*beta)<=|det Lambda| becomes delta*log(l)/(e_K*d*r)<=beta. This does not certify the main-pair inequality, the universal extension from a finite coefficient-field lattice to the source algebraic closure, the actual existence of the advertised generators, or cross-twist basis compatibility. Each remains an explicit obligation.

## 3. Exact arithmetic model check

For p=2,3,5,13, a,b in 0..10, and u,v in -3..3, take C=U diag(p^{-a},p^{-b})V with triangular integral unimodular U=[[1,u],[0,1]], V=[[1,0],[v,1]], H'=p^{max(a,b)} I, B'=H'C. Evaluate all six maximal minors of [H'|B'] and explicitly verify the clearing matrix diag(p^a,p^b)U^{-1} maps both generators to integral columns. Results: 23,716 exact model fixtures, 142,296 minor valuations; 21,560 have a strictly lower determinant cost than scalar clearing. Zero mismatches. These are deliberately constructed algebraic fixtures; no genuine Hecke or ambient forms were evaluated. For d=2 with exponents (10,0), costs 10 vs 20; at general d, improvement factor can be d. No measured performance gain claimed.

The source identifies a determinant objective rather than a scalar one. Hence the smallest actionable data request is a verified generating set (or certified upper lattice) for the allowed projected ambient inputs, compatible target integral basis and actual rectangular pairing residues, plus separate main-pair test-form information. A single compressed comparison matrix cannot settle this requirement. Use pivoted valuation elimination and no full inverse or enumeration of maximal minors in the real calculation.

Next: obtain an actual finite coefficient-field presentation of the ambient test lattice and projection; otherwise inspect the independent mainPair assertion and derive a bounded witness compatible with its own test-form quantifiers. The current work changes the proposed certificate, not the proof status or the reconstructed grid number.