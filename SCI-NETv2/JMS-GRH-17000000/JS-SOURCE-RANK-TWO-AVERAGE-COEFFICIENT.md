# JS-SOURCE-RANK-TWO-AVERAGE-COEFFICIENT

2026-12-29 02:00 ET. Follows JS-SOURCE-LEVI-PARTITION-AVERAGING-TRACE (8b7c7cddd404bfbcb06bf7b9a2f7e46432da98ea). Source-dependent symbolic/computational reduction, not an independent proof. Pinned source leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5, src/New/UpperBound/ElementaryDivisors/InvariantAverage.lean (exists_isAdjointWeight, dualOperator, largeWeightSubmodule, averagePart), AveragingMap.lean.

## Direct coefficient extraction for rank-two blocks
For X=[[a,b],[c,d]], let h_n be the complete symmetric character, and use variables A,D,B for exponents of a,d,bc. From
  sum h_n z^n = 1/(1-(a+d)z+(ad-bc)z^2)
              = sum_{j>=0} (bc)^j z^(2j)/(1-az)^(j+1)/(1-dz)^(j+1),
we obtain [a^A d^D (bc)^B] h_n = binom(A+B,B) binom(D+B,B) if A+D+2B=n, zero otherwise.
For partition (p,q), p>=q>=0, chi_(p,q)=det(X)^q h_(p-q). Consequently at homogeneous degree p+q=A+D+2B,
  [a^A d^D b^B c^B] chi_(p,q)
    = sum_{l=0..q, l<=B, A>=q-l, D>=q-l}
        (-1)^l binom(q,l) binom(A+B-q,B-l) binom(D+B-q,B-l).
Coefficients with unequal b,c exponents are zero. The formula follows by the binomial expansion of (ad-bc)^q; no eigenvalue computation, interpolation or division by a nonunit is needed. The hook multiplicity f_(p,q)=binom(p+q,q)-binom(p+q,q-1) is integral. The coefficient is zero outside the irreducible weight range, in particular if A+B>p or D+B<q. For rank one the character is simply x^n.

For two blocks of rank <=2, the previous checkpoint's K_{n,t} trace polynomial retains pairs with mu_1-lambda_r<=t. For a specified monomial gamma, the first block's degree fixes h uniquely (no sum over sectors); multiply binom(n,h), the two hook multiplicities and the two explicit character coefficients, and sum only admissible partition pairs. Each block character coefficient needs at most floor(block degree/2)+1 integer terms. The fraction-field trace identity therefore gives a way to evaluate individual averaging coefficients without constructing the generic tensor operator, or expanding all of K. This is a rank-one/two specialization and does not by itself handle the actual arbitrary-rank source.

## Exact direct trace regression (not just rank)
Constructed canonical sector words for ranks (1,1),(1,2),(2,1) through degree 6, and (2,2) through degree 5; every occupancy h and threshold -n-1..n. For each high-weight basis word, grouped output words by their input/output contingency vector to get actual coefficient-operator columns of the generic tensor. Fraction-free echelon elimination yields the high-weight orbit basis. Use the nonpivot coordinate unit vectors as a quotient basis over Q; for every coefficient matrix, reduce its image of these vectors modulo the echelon basis and sum quotient diagonal entries as exact rational numbers. Compare that result coefficient-wise to the partition trace polynomial, not merely the dimension. Source transpose convention does not change the trace.

- 105 sectors, 1,022 threshold cases, 70 proper nonzero high subspaces, largest representative tensor dimension 64.
- 2,265 exact quotient-trace coefficient comparisons on union of the computed and predicted supports (including cancellation); 1,622 nonzero coefficient comparisons.
- 3,066 exact conjugation evaluations at small integer matrices under integral upper-unitriangular block conjugation.
- 6,795 exact p-local denominator checks for trace coefficients scaled by eta_gamma=p^(k^2*f)/multinomial(gamma), choosing p=2,3,5 and smallest f with degree<p^f. These check membership in Z_(p), not integral rationality or source congruence.
- Separate rank-two coefficient regression through degree 24: 1,547 complete-symmetric coefficients against the recurrence h_n=(a+d)h_(n-1)-(ad-bc)h_(n-2); 15,015 Schur coefficients against the independently expanded determinant/recurrence formula. Of those 2,366 outside-weight cases vanished and 10,198 coefficients were nonzero. No discrepancies.
These are finite exact integer/rational computations on small representations, not a replay of the actual source, a proof of the integral spanning hypothesis, or genuine Hecke data.

## Remaining certificate and next
For d<p^f the pinned source explicitly assigns eta_gamma using its multinomial divisibility lemma. The polynomial character coefficient can be computed integrally before applying eta, so in this low-rank setting no Schur projection denominators need be introduced into the arithmetic. To evaluate modulo p^j, write multinomial=p^v u with u a p-local unit; multiply the integer coefficient by p^(k^2 f-v) and invert u modulo p^j (or use reduced precision j-(k^2 f-v) if positive). Off-block monomials and terms whose valuation lower bound reaches j can be omitted. This conditional shortcut is compatible with the source's eta formula, but does not establish integral density, trace on the source's actual high-weight lattice, or the conjugation/bad-coefficient defect congruence in AveragingMap. Next isolate a certified coefficient valuation bound (or a sparse general-rank trace formula) at the actual source parameters and verify how it reduces the partial-average defect budget. Actual genuine Hecke pairing, endpoint determinant and independent proof still missing; reconstructed benchmark 1048.26974 versus 2 unchanged. No main change.
