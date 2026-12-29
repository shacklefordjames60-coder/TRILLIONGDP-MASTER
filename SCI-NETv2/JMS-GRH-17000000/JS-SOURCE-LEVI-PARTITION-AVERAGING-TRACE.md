# JS-SOURCE-LEVI-PARTITION-AVERAGING-TRACE

2026-12-29 01:30 ET. Follows JS-SOURCE-PAIRING-TRUNCATION-CREDIT (0c2ae3dc10485f70d9bb1475e13a7f8bdda1b2a8). New characteristic-zero symbolic compression of the degree-wise averaging trace; independent elementary representation-theoretic argument relying on classical Schur-Weyl decomposition, with a source-dependent application. No genuine Hecke matrix, full averaging-map congruence replay, or independent RH proof.

Pinned source leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/UpperBound/ElementaryDivisors/InvariantAverage.lean: leviTensor, schurMap, dualOperator, tensorOrbit, largeWeightSubmodule, averagePart, exists_isAverage.
- src/New/UpperBound/ElementaryDivisors/AveragingMap.lean: partialAverage, pow_dvd_pairing_partialAverage_insert_sub, exists_average_mem_defectConditions_and_dvd_sub. A one-copy average of degree up to D must be conjugation invariant, vanish on bad monomials and agree with scaled evaluation at identity under the integral bad-coefficient condition. This supports, but does not substitute for, the other Frobenius/defect and endpoint determinant certificates.

## Compress degree d by block occupancy and partitions
Work after scalar extension to a characteristic-zero splitting field K (trace is unchanged by extension on a finite free invariant lattice). Let the two Levi blocks have ranks r and s=k-r. The generic block matrix's d-fold tensor acts separately on each word-pattern of first/second block. For h positions in the first block, all binom(d,h) patterns give identical representations under relabeling of tensor positions. A representative sector is U_h=(K^r)^{tensor h} tensor (K^s)^{tensor (d-h)}.

The high-weight generating space consists of all basis words of rho-weight greater than threshold t, hence is exactly the direct sum of those full weight spaces, not one vector of each weight. The Schur-algebra orbit of this space is U_plus in the source's definition. Over K the Schur algebra is the span of generic matrix evaluations because a polynomial vanishing at every invertible block matrix over the infinite field vanishes identically. Classical Schur-Weyl decomposition gives
  U_h = direct sum_{lambda partition h,len(lambda)<=r; mu partition d-h,len(mu)<=s}
          (S_lambda K^r tensor S_mu K^s) repeated f_lambda f_mu times,
where f_lambda = h!/(product of hook lengths), and f_mu analogously. Because the generating space is the entire sum of high weight spaces, its orbit contains each entire irreducible summand whose largest rho-weight exceeds t, and no others. This also includes every multiplicity copy; no projecting by a denominator modulo p is claimed.

For the pinned averaging root weight rho with -1 at the last coordinate of the first block, +1 at the first coordinate of the second, zero elsewhere, the largest weight of the irreducible is
  W_max(lambda,mu) = mu_1 - lambda_r,
with zero padding of the partitions. This follows from the highest-weight extremum for a diagonal torus after sorting rho in each block. Thus U_plus is exactly the sum of the summands satisfying W_max>t. The source's averagePart (whole trace minus U_plus trace) retains only W_max<=t.

## Direct symbolic trace functional
Let X_1,X_2 be the two generic blocks. Define the polynomial
  K_{d,t}(X) = sum_{h=0}^d binom(d,h)
               sum_{lambda,mu: mu_1-lambda_r<=t}
               f_lambda f_mu chi_lambda(X_1) chi_mu(X_2),
where chi denotes the Schur character as a polynomial in the generic block matrix. It is the trace of the generic tensor on the low-weight quotient. Coefficient extraction commutes with trace, and the source dualOperator assigns each monomial gamma the scaled coefficient eta_gamma * coeff_gamma(psi). Consequently
  averagePart(psi) = sum_{|gamma|=d} eta_gamma coeff_gamma(psi) coeff_gamma(K_{d,t}).
The original transpose convention yields the same character. The characters can be evaluated as Schur polynomials using the complete symmetric functions from det(I-z X_i)^(-1) and Jacobi-Trudi, instead of constructing k^d-dimensional tensor matrices. This is a possible constructive route for the averaging functional. It uses characteristic-zero traces only, so does not license division of integral lattice matrices by nonunits. The pinned source's integral density and bad-coefficient divisibility argument still needs independent verification to get the actual congruence; the formula alone does not give the missing degree-D Frobenius contraction.

## Exact regression and size comparison
Enumerated canonical sectors for k=2..4, every block split, degrees 0..5 (k<=3) or 0..4 (k=4), h=0..d. Constructed the actual integer Schur-span orbit generators directly by grouping output words with the same input/output contingency matrix; exact fraction-free row elimination with gcd normalization gives the rational rank of the accumulated high-weight orbit. Compared against the hook-length/Weyl dimension sum from the proposed largest-weight condition.
- 108 canonical sectors, 108 full-dimension identities.
- 876 threshold-rank comparisons, 52 proper nonzero high subspaces.
- 12,014 explicitly constructed integer generator columns; no discrepancies.
The tests are characteristic-zero small examples and do not evaluate the true Hecke matrix or full averaging map.

Illustration only: k=4, split 2+2, d=40. The full word space has 4^40=1,208,925,819,614,629,174,706,176 basis words. Grouping by block occupancy leaves 41 representative sectors with total 41*2^40=45,079,976,738,816 basis words (about 26.8 billion-fold reduction in aggregate representative dimension). The partition formula counts only 3,311 candidate partition pairs before applying the threshold. These are size/term counts; computing their generic character coefficients is still expensive, and no genuine large-degree runtime is claimed. In particular these counts are not calculations at the actual source's enormous n.

Next mode of attack: implement the low-weight trace character for small blocks and verify actual average values/conjugation against a direct tensor trace, then isolate the integral lifting/precision step. The exact source-weight Frobenius factors and the degree-wise actual polynomial of the missing averaging matrix remain required. Reconstructed numerical benchmark 1048.26974 vs 2, unchanged. No independent certification; no change to main.
