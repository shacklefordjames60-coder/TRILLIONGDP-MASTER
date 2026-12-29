# JS-SOURCE-PAIRING-TRUNCATION-CREDIT

2026-12-29 01:00 ET. Follows JS-SOURCE-EXACT-COLENGTH-GLOBAL-BUDGET (87ce49440e9e07f581c74ec6a626583d918a2158). Independent elementary matrix/lattice inequality with a source-dependent application, not independent verification of the Hecke pairing or a changed reconstructed grid benchmark.

Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/UpperBound/ElementaryDivisors/Edges.lean: multinomialExponent, exists_isEdgePairing (explicit diagonal weights).
- src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean: IsEdgePairing.edgeHeckeOperator_regroup, exists_colengthDvd_range_pairingMap_mul_edgeRestriction, elementary_divisors. The factored matrix is the edge Hecke matrix on inputs multiplied by b. The existing proof transfers the weighted matrix colength unchanged.
- src/New/UpperBound/Divisibility/HeckeEdges.lean: sourceFormOfValues, range_sourceFormOfValues, scaledHeckeOperator_comp_sourceFormOfValues. These are necessary for linking the abstract edge matrix to real arithmetic.

## A credit for input pairing weights in truncated colength
For a DVR and free lattice M of dimension D, normalize the uniformizer valuation to 1. For an integral endomorphism Z, let C_Z(j)=length(M/(ZM+p^j M))=sum_i min(j,s_i(Z)), where s_i are elementary divisor exponents including infinity. Let A=Y B, where B is diagonal with entries unit*p^beta_i, beta_i>=0. Units have no effect on images. For an integer h>0 set B_up=diag(p^max(beta_i,h)), A_up=Y B_up, and credit K(h)=sum_i min(h,beta_i).
The inclusion A_up M subset A M can increase truncated colength by no more than sum_i (h-beta_i)_+: multiplication by Y and reduction modulo the cutoff are quotient maps of the corresponding input-lattice quotient. Also A_up M subset p^h YM. At cutoff j+h:
  C_A(j+h)+sum_i(h-beta_i)_+ >= C_Aup(j+h)
    >= D h + C_Y(j).
Therefore
  C_Y(j) <= C_A(j+h)-K(h).
At a fixed known cutoff t>h, this yields C_Y(t-h)<=C_A(t)-K(h). Each min(t,s) <= t/(t-h)*min(t-h,s), so
  C_Y(t) <= min(C_A(t), t/(t-h)*(C_A(t)-K(h))).
The extra min uses A M subset Y M. This gives an independent algebraic certificate for the original operator from a known weighted operator bound and diagonal weights, with no extra matrix enumeration. It is not a lower bound on Y or a way to manufacture a missing Y.

## Direct application to pinned source's symbolic colength
The explicit weight choice in exists_isEdgePairing is b_beta = p^(N c0)/prod_s multinomial(beta_s), c0=k²(frobExp*N), degree n<q=p^(frobExp*N). By the factorial-floor formula each of the k-part multinomial's valuation contributions at p^u is at most k-1, zero for p^u>n. Thus each beta_i=v_p(b_beta) is at least
  h0 = N*(frobExp*N)*(k²-k+1).
This holds uniformly across all origin classes and off-orbit factors. Take h=h0, then K(h)=D h. In the source, A is the edge pairing/restriction product, and Y is the corresponding actual coordinate operator before weighting, after regrouping by J. The source paired-matrix bound holds at every cutoff:
  C_A(t) <= (3 c_div + theta*t) D.
Applying it at shifted cutoff t=j+h gives
  C_Y(j) <= [3 c_div + theta*j - (1-theta)h] D.
The subtraction is conditional on the source's pairing and weighted-colength theorem. In particular this does not independently establish the averaging-map congruence, defect bound, edge basis determinants, or actual weight-space conjugacy. The source valuation domain need not be discrete; on finite free coordinate lattices the corresponding determinant-valuation argument is available using finite Smith diagonalization. In the uniform h case A=p^h*Y*B1 with B1 integral; a full-rank determinant witness for im A+p^(j+h)M has every entry divisible by p^h, so dividing its matrix by p^h gives a witness inside im Y+p^j M, with determinant exponent reduced by D*h. A formal ColengthDvd version must still be added and replayed against the pinned source. The finite DVR result itself does not require the upstream theorem.

Numerical regressions: 4096 synthetic 3x3/4x4 integral matrices with varying primes and diagonal weights, 18,432 fixed-cutoff inequality checks (10,567 strict improvements of the bound relative to uncredited C_A); a separate 4096 shifted-cutoff tests (all positive credits); 512 exhaustive small 2x2 modular-kernel count comparisons confirming the capped Smith computation. 23,040 checks total, no discrepancies. One fixed-cap example p=3, t=3, D=4, beta=(2,1,0,2): C_A=8, actual C_Y=4, h=1 gives credit 3, new upper bound 7.5 (integer floor 7) instead of 8. These are synthetic matrices only and not an actual field/Hecke evaluation.

The genuine local missing certificate now divides cleanly into (1) arithmetic edge coordinates and source/weight-space intertwining, (2) weighted pairing near-inverse with the required defect-space dimension, and (3) endpoint determinant bounds. Improving the weighted matrix bound can be credited to unweighted Y without recalculating its full Smith form, but none of those three source hypotheses have been independently certified for JMS. Reconstructed benchmark 1048.26974 vs 2, unchanged. Next, focus on the explicit weighted defect averaging map in AveragingMap.lean and determine the smallest degree-wise congruence certificate sufficient for (2); test symbolic representation identities or state the exact missing evidence rather than reporting a source replay as independent proof.
