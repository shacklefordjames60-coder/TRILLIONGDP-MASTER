# JShackleford / Miles — exceptional-prime congruence-stratified endpoint aggregate
2026-12-27 02:30 ET. Conditional source-derived refinement, not an independent RH proof or fresh Lean replay.

Predecessors: f267fd197696335c1a37dc89c3d664c158f378c3 (exact endpoint mean), b3bba57019df13e476bc2b15e959503262ecea99 (central exponent), 99bb8ef0add7e25918fe4626d643eab46eac6402 (orbit sum), 244f5211bdb86ec2c4f4b8b7a9594ce12f6b9e12 (global envelope). Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: MarkedPrimes.lean (IsExceptional.hasExceptionalOrbits, card_mul_transferExponent_add_sum_lowColumns_le), FieldsAndPlaces.lean (Parameters.dvd_q₀), MarkOperator.lean (isLargeDegree_of_le_card), Sizes.lean (m_sq_mem_Icc). New classical dependency: Montgomery–Vaughan, The large sieve, Mathematika 20 (1973), https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf (Brun–Titchmarsh bound, no GRH assumed).

## Split the actual exceptional predicate
Use m=number of lifts, r=ceilLogLifts(p), P=p^e, e=o0 odd and 1<=e<=r. Given q0 divisible by Q=18480, phi(Q)=3840. If p>=m, r=1, so e=1 and (-p) has order 1 modulo q0, hence p≡-1 modulo Q. The source m is a large power of two, not a prime. For p<m, split p<=sqrt(m) (P^r>=m) from sqrt(m)<p<m (r>=2, P^(2r)>=p^4).

Let theta(t)<=3t as in the prior elementary prime sum. Extend nonnegative sums over all qualifying primes, not requiring a concrete list. First two ranges give
  sum_{p<=sqrt(m)} log(p)/m² <=3/m^(3/2),
  sum_{p>sqrt(m)} log(p)/p^4 <=4/m^(3/2)
by partial summation (discard the negative endpoint term). For the third range m>=Q³, apply unconditional Brun–Titchmarsh pi(t;Q,-1)<=2t/(phi(Q)log(t/Q)) for t>=m. Then theta(t;Q,-1)<=3t/phi(Q), so
  sum_{p>=m,p≡-1 mod Q} log(p)/p² <=6/(phi(Q)m).
Therefore m sum_exceptional log(p)/P^(2r) <=7/sqrt(m)+6/3840.
This is a source-derived uniform bound using the real exceptional predicate, not an enumeration of a concrete admissible instance. Using the fixed divisor Q avoids dependence on the actual variable q0.

## Aggregate with exact endpoint
From exact mean depth C_exact = Na/k *((k-2r)/(2P^(2r))+r/P), the earlier per-prime orbit coefficient 6amU for 3C_old becomes at most amU for the first term and 2amU for the second. U<=f/7680:
  C_p(endpoint) <= fa*m/(7680 P^(2r)) + fa*m*r/(3840 kP).
The second is at most one third of the old r² term. For the central exponent keep c2<=C_old/800000 (previous result) rather than padding it by 2C_old. The remaining theta*j terms are unchanged. Work at x>=10^28, weaker than the earlier source x>=B^100 for B=log b>=10^12; m>=sqrt(x)>=10^14>Q³, sqrt(m)>=10^7. Let R2=16*2592²/(1280*x^(13/4)), R3=4/(1920*x^(1/4)), R4=1/(1280*x) from the 22:00 checkpoint. The conservative normalized aggregate is
  A <= 6/(7680*3840)+7/(7680*10^7)+R2/3+R3+R4+(1/640+R2/3)/800000
    <= 0.000000205703125... < 21/100000000.
This is more than 99.98% below the previous rounded cap 0.00157, for this exceptional-index component only. Since the unrelated first-factor/gluing coefficient dominates, the combined earlier source envelope is only slightly improved:
  [(5.140593+(64/15)*A)/B+(16+26*A)/B²]/(1-4/B²)
  <=5.141e-12 for B>=10^12.
At B=10^12 with the rounded cap, approximately 5.140593896016e-12. The positive inverse powers decrease over this domain. All formulas retain the earlier source normalization assumptions; the interface and downstream witness must be rebuilt and replayed.

Verification: exact totient enumeration of 18480 residue classes; 8184 integer ceil-log partition checks on finite illustrative m,p grid (all integers, no claim of actual prime enumeration); four exact checks including totient, m>=Q³, aggregate and global cap. Analytic inequalities are symbolic and invoke the stated classical theorem, not a synthetic result or an independent verification of source. The independent benchmark remains 1048.26974 versus target 2; missing genuine principal-level matrix and certified global transfer remain. No actual determinant measured. Reuse: exploit a residue-class restriction in weighted sums to avoid enumerating astronomical prime ranges. Next: inspect the remaining dominant first-factor/gluing contribution for a genuine rate or constant reduction; do not repeat endpoint padding.
