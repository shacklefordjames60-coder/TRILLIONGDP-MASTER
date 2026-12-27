# JS — exact closed carry envelope for multinomial denominators

Status: proved arithmetic lemma by elementary carrying, exact finite replay, and source-derived use in the conditional block-multidegree average. No genuine Hecke matrix, fresh Lean replay, or independent RH proof. Separate reconstructed numerical benchmark stays 1048.26974 versus 2.

Input source: pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, InvariantAverage.lean (cast_multinomial_dvd_pow and exists_isAverage); earlier rank-three carry DP bdebcc335b36280c11a908b1a2f0e260b76849ae and block-multidegree average 504d3a1b76dc9f9a14a48628d24c140d8c7a583e.

## Fixed total d, t parts, prime p

For each j>=0 put q_j=floor(d/p^j), r_j=d mod p^j. Put B_j=floor((t(p^j-1)-r_j)/p^j), and C_j=min(q_j,B_j). C_0=0; C_j=0 eventually. In any t-part composition of d, the carry from the lower j digits is bounded by C_j: the sum of residues is at most t(p^j-1) and the carry cannot exceed q_j.

All these upper bounds are attainable simultaneously. Write a_j for the j-th base-p digit of d. Then q_j=a_j+p q_(j+1) and
 B_(j+1)=floor((B_j+t(p-1)-a_j)/p).
The recurrence follows by substituting r_(j+1)=r_j+a_j p^j and taking integer floors. We have
 0 <= a_j+p C_(j+1)-C_j <= t(p-1).
For the upper inequality, if C_j=B_j use C_(j+1)<=B_(j+1); if C_j=q_j use C_(j+1)<=q_(j+1). For the lower inequality, both q_j<=a_j+p q_(j+1) and B_j<=a_j+p B_(j+1) hold, the latter because t>=1 and the floor remainder is at most p-1. Take the minimum. Each required digit sum is therefore realizable by t base-p digits; choose them independently at each position. The terminal carry is zero and the constructed parts sum to d. Legendre's formula or digit-sum telescoping gives v_p(multinomial)=sum_{j>=1} carries. Thus the exact maximum is sum C_j, no DP over t states.

## Capped degree D: closed exact envelope

Let U_j=t-ceil(t/p^j)=(t-1)-floor((t-1)/p^j). It increases with j; Q_j=floor(D/p^j) decreases. For d<=D, fixed-degree C_j<=min(Q_j,U_j). Let J be the last j in 0..floor(log_p D) for which Q_j>=U_j (j=0 works; D=0 gives maximum zero). This crossing need not inspect every digit; binary search suffices.

The resulting bound is exact. Choose d0=p^J floor(D/p^J) <=D. For j<=J, d0 mod p^j=0 and floor(d0/p^j)>=Q_J>=U_J>=U_j, so C_j(d0)=U_j. For j>J with Q_j>0, Q_j<U_j and D < (Q_j+1)p^j <= U_j p^j <= t(p^j-1). Consequently d0<=t(p^j-1), which implies B_j(d0)>=floor(d0/p^j)=Q_j, hence C_j(d0)=Q_j. If Q_j=0 the contribution is zero. The fixed-degree construction realizes this sum. With F(m)=v_p(m!)=(m-s_p(m))/(p-1), the exact capped maximum is

  M_p(t,D) = J(t-1) - F(t-1) + F(floor((t-1)/p^J)) + F(floor(D/p^J)).

For t=1 it is zero, as required. Formula uses one monotone crossing and three factorial valuations, independent of enumerating t compositions or t carry states. Binary search costs O(log L) comparisons for L=floor(log_p D) once L is known; exact powers, integer divisions and digit-sum arithmetic are not constant-time and machine time for the real gargantuan input is not measured. A witness composition can be produced if practical, but the bound does not require materializing its t entries.

## Verification and implications

- 625 exhaustive small fixed-total compositions over p=2,3,5,7,11, t=1..5, d=0..24; 625 corresponding capped maxima. All matched.
- 1,000 larger deterministic cases checked the carry inequalities and compressed versus direct envelopes, 41,044 digit-carry checks including small cases. All matched.
- 1,800 further deterministic cases checked the attaining rounded-down degree and closed-form envelope, including p=535919. Zero mismatches, maximum eight binary-search probes in these fixtures.
- Rank-three source model: p=5, t=4, D=242400*5^300 gives J=307 and exact M=921, the prior DP's 42,109 feasible transitions replaced by one monotone search and three factorial valuation terms. Fixed n=5^100, t=3 gives 199. Therefore conditional central exponent 448000 is unchanged, now independently supported by exact arithmetic rather than the earlier DP alone.

General Levi sector with block sizes s_i has product of multinomials in t_i=s_i² parts; sum_i M_p(t_i,D) is a valid uniform valuation upper bound for all block multidegrees with total <=D. It may not be jointly sharp because this separately allocates D to each block. For the rank-three 1+2 split, the singleton denominator is exactly 1, so this bound remains sharp. For huge rank, this is a tractable scalar-budget alternative to the O(L*p*t²) DP whose dependence on t is infeasible. Actual arithmetic-parameter construction, sector IsAverage formal interfaces, and the global loss estimate remain separate outstanding work. This is not an improved global numerical benchmark.

Next mode of attack: derive a shared-degree-budget bound across blocks or implement the minimal sector adjointness lemma. Reuse in exact p-adic multinomial arithmetic is immediate at the mathematical level, but formal integration and real runtime measurement remain necessary.
