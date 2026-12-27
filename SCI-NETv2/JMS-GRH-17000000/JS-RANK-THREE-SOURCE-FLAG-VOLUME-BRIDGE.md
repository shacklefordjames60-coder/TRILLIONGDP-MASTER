# JS — fixed rank-three source flag-volume bridge

Status: direct specialization of the pinned upstream theorem to the *abstract* fixed rank-three defect space, not an independently established inequality, not an actual principal-level Hecke matrix, and not a fresh Lean replay. The independent transfer benchmark 1048.26974 versus target 2 remains unchanged.

Inputs from JS-HECKE-RANK-THREE-FULL-GRID-NO-RESET.md at bfea08fd0fdca06ac91bf6e15523c949d314672d: P=5, N=400, k=3, n=P^100, q=P^N, block r=1, defect cutoff h=1215*N^2. Upstream lsernau/grh-lean pinned 72fead102f663d5c7a407964a13dc0cf9d977207:
- grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean: FrobeniusCycle, defectConditions.
- grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean, lines 752–784 (exists_finrank_defectConditions_le_volume), 933–995 (index_mul_finrank_defectConditions_le), and prod_mul_volume_defectCone_inter_degreeSlab.
- grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean: IsLargeDegree, congruencePrecision, exists_isEdgeCondition.
- grh/src/New/UpperBound/ElementaryDivisors/Edges.lean: multinomialExponent.

## 1. Concrete abstract cycle, not the arithmetic candidate

Take W=K=F_q, p=5, frobExp=1, letter s maps x to x^(5^s), with parity s even/odd. Since x^q=x in F_q, the cyclic wrap is exact. Parity alternates since N is even. The field is local with residue field itself; its cardinality is q, and sqrtPrime=0 squares to 5=0. Thus these data meet the characteristic-p FrobeniusCycle conditions abstractly. No characteristic-zero edge pairing or adelic class data is thereby constructed. In particular p=5 is not the actual exceptional-prime branch (which uses p>=13).

The exact source constants are c0=k^2*N=3600, c=5*N*c0=7200000, t=3*k*c=64800000, h=3*t=194400000=1215*N^2. The block boundary is (0,1). Also n^4=q exactly. For the full IsLargeDegree condition, using 600<log q<800, theta=10^-7 suffices; theta=10^-8 does not. These two comparisons are exact rational bounds, not an assertion that all source assumptions transfer to an arbitrary matrix model.

## 2. Weaker sufficient theorem for the dimension question

The source dimension theorem needs only n>0, t>=2(k+1), theta<=1, and 8*N*k*t*P^(2r)<=theta*n, not the stronger full elementary-divisor size condition. Set
 E=4*t*P^(2r)=6480000000,
 U=8*N*k*t*P^(2r)=15552000000000,
 theta0=U/n approximately 1.9714502134749423e-57.
For S=T.defectConditions n 0 1 bottom (3*t), d=binom(n+2,2), the pinned theorem therefore implies
 (q^2+q+1)*dim(S)/d^N <= 1+theta0 < 1+2*10^-57 < 2.
Here the index is the number of lines in F_q^3; with the opposite parabolic convention the plane count is the same.

There is an even sharper source-derived expression: the index times the Levi flag count is at most the complete flag count F=(q+1)(q^2+q+1). The source cone-volume theorem identifies F*volume(cone intersect slab)=volume(slab). The slab degrees are bounded by n+E, so the ratio is at most ((n+E)^2/(2*d))^N. Exact integer evaluation encloses its excess over 1 between 657*10^-60 and 658*10^-60. This relies on the source flag-volume and dimension-transfer theorems; it does not evaluate the actual dimension.

## 3. Why the independent transfer cannot be replaced yet

The grid reconstruction counts a relaxed monomial support via 200 two-letter transitions and gives an upper certificate, whereas S is a linear subspace defined by *every Levi translate* of each vector. A larger upper bound on a relaxation cannot contradict a sharper bound on a subspace. The source obtains dimension from the all-translate restrictions, a polynomial-lattice amplification along m=q^j and a limiting volume; the complete-flag factor cancels against the cone volume. No proof that the current transfer entries implement those stronger constraints has been supplied, and no equality between the reconstructed relaxation and S is established.

Accordingly no more independent grid bin refinement merely to reproduce a source-dependent answer. The next independent mode of attack is to separate the two key inputs: a finite-rank all-translate dimension-to-volume inequality, and the flag/probability-volume identity for the zero-defect cone. Inspect the latter in PieriCone.lean and attempt a self-contained rank-three argument using the explicit cyclic linear map. Neither the local source bound nor the abstract cycle is a uniform RH proof.

Validation: 11 exact checks (constants, degree equality, threshold hypotheses, integer power bound for slab excess, and large-degree theta bracket); no simulated matrix or new measured Hecke coordinate. Calculation is reusable for finite-field representation dimension estimates conditional on a valid flag-volume transfer.
