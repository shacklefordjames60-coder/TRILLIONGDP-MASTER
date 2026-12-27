# JS — shared-degree carry envelope for multiple Levi blocks

Status: elementary arithmetic bound and exact attained lower certificate, plus finite tests. This does not certify the source invariant-average sector theorem, actual weighted Hecke data, or RH. Separate reconstructed benchmark remains 1048.26974 versus 2.

Continues exact single-block formula 3b8cd6871fbade2e9dd814ac1aa913d96d9447a0 and block-multidegree average 504d3a1b76dc9f9a14a48628d24c140d8c7a583e. Source pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, InvariantAverage.lean.

## 1. Joint cap instead of spending D in every block

Let t_i=s_i² be the number of entries in block i; ignore singleton blocks (their multinomial is always 1), and suppose b>=1 nontrivial blocks remain. If none remain the answer is zero. Write d_i for the degree in block i, with sum d_i<=D. For p prime, U_i(j)=t_i-ceil(t_i/p^j), Q_j=floor(D/p^j). The sum of block carries at level j is bounded by min(Q_j, sum_i U_i(j)): use the per-block fixed-degree bound and sum floor(d_i/p^j)<=floor(D/p^j). With F(x)=v_p(x!), L=floor(log_p D), and J the last crossing in 0..L where Q_j>=sum U_i(j), the upper bound for the joint maximum is

 A = sum_i [J(t_i-1) - F(t_i-1) + F(floor((t_i-1)/p^J))],
 q = floor(D/p^J),
 H = A+F(q).

Take D=0 separately. The crossing is monotone. This expression uses one search, two valuations per block, and one tail valuation. H <= sum_i M_p(t_i,D), avoiding the previous independent budget relaxation. It is an upper bound, not always exact.

## 2. Construct a witness within b-1 carries per tail digit

Choose integers e_i satisfying U_i(J) <= e_i <= p U_i(J+1) and sum e_i=q. This is always possible: lower endpoints sum <=q by the crossing; q<p*sum U_i(J+1) because Q_(J+1)<sum U_i(J+1). (If J=L, Q_(J+1)=0 and some nontrivial block ensures strictly positive upper count.) Each upper endpoint >= lower endpoint. Start at the lower endpoints and distribute remaining capacity greedily, without enumerating possible multidegrees. Set d_i=p^J e_i.

For j<=J, each d_i has zero residue mod p^j and floor(d_i/p^j)>=e_i>=U_i(J)>=U_i(j), so all early carries can be maximal. Also d_i <=p^(J+1) U_i(J+1)<=t_i(p^(J+1)-1), so for j>J the fixed-degree bound equals floor(d_i/p^j). The preceding fixed-degree digit construction realizes all these carries simultaneously. The combined lower witness is therefore

 G = A+sum_i F(e_i).

The gap is exactly F(q)-sum_i F(e_i)=v_p(multinomial(q;e_1,...,e_b)), at most (b-1)(L-J), by base-p carries. This supplies an actual attainable jointly budgeted valuation G and a rigorous uniform upper H. Only the short upper-digit tail separates the two, not the entire degree length. No matrix or exponent arrays need be enumerated to compute either scalar. This improves the source-dependent bound when the independent multidegree budgets are loose.

## 3. Tests, concrete examples, and limitation

22,320 exact small three-block budget instances (p=2,3,5,7, t_i=1..5 except all singleton, D=1..45) compared the greedy witness/upper pair to an exhaustive split DP using the independently proved fixed-degree formula. Zero inequalities violated; 17,732 strict upper improvements over the separate caps, 14,157 exact sandwiches. A further 25,600 two-block model cases (t_i=2..9,D=1..100) compared the best saturated-cut allocation to exact split optimization; all bounds held. A real obstruction to treating the saturated split as an exact optimum: p=2,t=(2,4),D=18 gives J=2,q=4, unique saturated e=(1,3), G=8, true optimum 9, H=10. Thus do not claim a generally exact joint formula.

Rank-three 1+2 source-model blocks t=(1,4), D=242400*5^300: H=G=921 unchanged, singleton irrelevant.
Rank-four illustrative 2+2 block model, p=5,D=323200*5^300: independent caps 1842; H=G=1840. 
Balanced-large illustrative t=(10000,10000), p=5,D=10^100: independent caps 2743440, H=2736512, G=2736507; 6928 fewer denominator powers at the rigorous upper end and uncertainty of five. These are arithmetic inputs, not an instantiated source Hecke operator. Asymmetric stress case p=535919,t=(324,(2^3274-18)^2),D=p^400: H reduces separate cap by 111113, greedy gap 344 <=345; chosen D is artificial, not the actual source degree. This demonstrates scalability in t and a limitation: absolute savings need not be large relative to the enormous dominant block.

The new bound is reusable for exact integral representation computations with coupled degree caps. It does not change the rank-three conditional near-inverse exponent 448000 or independent 1048.26974 diagnostic. Next: stop tuning carry budgets that do not move the relevant rank-three scalar; focus on one actual sector adjointness proof/transport interface and its effect on the global determinant bound. No fresh formal replay claimed.
