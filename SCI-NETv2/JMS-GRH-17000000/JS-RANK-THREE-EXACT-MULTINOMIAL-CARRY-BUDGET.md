# JS — exact multinomial carry budget for the rank-three weighted interface

Status: exact arithmetic maxima for the fixed abstract rank-three model, and a proposed source-proof parameterization. Not a fresh Lean replay, not a measured characteristic-zero Hecke matrix, not an independent RH proof. Independent numerical reconstruction remains 1048.26974 vs 2.

Inputs: P=p=5, N=400, k=3, n=5^100, q=5^400, ell=200. Upstream pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
- Edges.lean: exists_isEdgePairing, IsEdgePairing.pow_dvd_pairing_letterRep.
- InvariantAverage.lean: cast_multinomial_dvd_pow, exists_isAdjointWeight, sum_trace_dualOperator, exists_isAverage.
- AveragingMap.lean: exists_average_mem_defectConditions_and_dvd_sub, pow_dvd_pairing_partialAverage_insert_sub.
- ElementaryDivisorTheorem.lean: pairingMap_mul_nearInverse_one, IsEdgeCondition.pow_dvd_mul_sub_smul_one.
All under grh/src/New/UpperBound/ElementaryDivisors. Continues 6089cae2ccdc4f08169bdb528d4c4ace06c72f17.

## 1. Exact carry computation

For t parts adding to d, write base-p digits d_j, incoming carry c_j and outgoing c_(j+1), with c_0=c_L=0. The sum of the t digits at j is d_j+p*c_(j+1)-c_j. This is possible iff it lies between 0 and t(p-1), because any integer in that interval is a sum of t digits. Carries lie in 0..t-1. Legendre's factorial formula, or digit-sum telescoping, gives v_p(multinomial)=sum_j c_(j+1).

Dynamic programming stores maximum score at each (carry, comparison), with comparison tracking the processed low-digit number relative to a budget D. A different current digit supersedes the previous comparison because the new digit is more significant. For a fixed d use only its exact digit; for d<=D allow every digit, and at the final position require carry zero and comparison <=0. This gives all feasible compositions, no heuristic pruning. Backtrack a maximizing path; distribute each digit sum greedily among the t parts and independently verify the valuation by Legendre.

Pseudocode:
  dp[(0,=)]=0
  for digit position j, least significant first:
    for each (carry,relation), digit a and cnext in 0..t-1:
      S=a+p*cnext-carry
      if 0<=S<=t*(p-1):
        nextRelation = compare(a,D_j) if a!=D_j else relation
        newDP[(cnext,nextRelation)] = max(old,dp+ cnext)
  maximize terminal states (0,= or <); exact case only equal.
Complexity O(L*t^2*p), at most three comparison states.

## 2. Actual fixed inputs and exact maxima

Pairing denominators (3 parts, fixed n=5^100): max v5 = 199, attained by (4*5^99-1, 5^99-1, 2). Prior c0=k^2*log_p(q)=3600 is valid but much larger.

The auxiliary averaging degree cap D=N*k*(ell+2)*n*P^ell=242400*5^300. For nine parts and all degrees d<=D, exact maximum v5 = 2450, attained by (5^307-1, 4*5^306-1, six copies of 5^306-1, 8). Their total is 3*5^307 <= D. D+k<q, so the original residue-room requirement is still satisfied. Both max witnesses are verified directly by Legendre's formula.

The DP visited 704 feasible transitions for the fixed-degree case and 206090 for the degree-cap case. 744 comparisons to exhaustive compositions over p=2,3,5,7, t=2,3,4, degrees 0..30 verified both modes; zero discrepancies. These are denominator arithmetic, not full Hecke matrices.

## 3. Proposed proof-interface refinement

Define b_beta=product over letters of p^199/multinomial(beta_s), b'_beta=product of the multinomials. All b entries are integral by the exact maximum. The coefficient adjoint identity for symmetric powers is unchanged by uniform scalar multiplication; b*b'=p^(N*199). This constructs diagonal weights for the abstract integral symmetric-power action, NOT an actual global edge matrix.

The source average sums degree-wise traces using eta_alpha=p^3600/multinomial(alpha). Its proof only requires a common integral numerator divisible by every multinomial of degree <=D, together with the coefficient adjoint identity. Replacing that common scalar by p^2450 is therefore a candidate generalization of exists_isAdjointWeight and exists_isAverage, keeping uniform weights in degrees <=D and zero above D. The averaging argument uses only adjointness and integrality when controlling pairing errors; its comparison to identity would scale by p^(N*2450).

If the two scalar parameters are separated throughout the source lemmas, the near inverse product would carry p^[N*(199+2450)] = p^1059600 in place of p^2880000 (63.21% reduction). Keep original congruence precision w^7200000; the existing required inequality 2*1059600+1<=7200000-1 holds. This is NOT yet the new exponent of a fully verified operator: IsEdgePairing and IsEdgeCondition presently hard-code the common c0, so the altered parameters and transfer require formal integration, including the averaged map and the end-factor estimates. The existing large-degree and uniform arithmetic-prime assumptions must still be checked.

Next: formulate the least changes to the scalar-parametric near-inverse proof and examine whether the characteristic-zero averaging construction can be replayed with these numerator parameters. Reusable technique: exact carry-max dynamic programming for multilinear coefficient denominators, avoiding enumeration of exponentially many exponent tuples.
