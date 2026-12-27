# JShackleford / Miles — near-optimality of the point-count endpoint template
2026-12-27 1:00 ET. Independent convex allocation obstruction on a class of proof certificates, not a lower bound on true Hecke loss or a proof of RH.

Predecessor 4c0c0a18d577cd70191d51b1bec1880aec5ad8a8. Pinned source Depth.lean uses a point-count inequality product_v deepOrder(v)<=number of evaluation points, with orders powers of P and weighted cost sum of reciprocal orders. The source deepForms dimension argument transforms this into a mean exponent upper certificate. Let N even be number of letters, k rank, r block index (1<=2r<=k), q=P^N and D=Nk/2 deep variables.

## Universal allocation floor within this template
Consider ANY distribution of nonnegative integer order exponents e_v (order P^e_v), not necessarily constant by letter or parity. In a single rectangular square-zero shear of rank r there are at most r(k-r) independent field entries, so the number of points is <=q^{r(k-r)}. The point-count condition implies sum_v e_v<=B=N r(k-r). Even if one allows one distinct interpolation point per parahoric flag rather than a rectangle, the Gaussian-binomial flag count satisfies Q<=4 q^{r(k-r)}. For P>=5, Q<P^(B+1); since sum_v e_v is integer this still implies the same B. This latter extension assumes no more than one point per flag; it does not bound arbitrary alternative interpolation constructions.

Each deep variable contributes P^{-e_v}; increasing any e lowers that cost. At fixed sum B, if exponents differ by at least 2, transferring one unit from the larger to the smaller strictly decreases their sum of reciprocal powers, since P>1. Therefore the minimum occurs only when exponents are balanced: write a=floor(B/D), t=B-aD. Then
 sum_v P^{-e_v} >= (D-t) P^{-a}+t P^{-(a+1)}.
As the average monomial exponent at each variable is n/k, every endpoint **mean-cost certificate of this point-count form** is bounded below by n/k times this expression. It is a lower bound on possible values of this *upper-bound formula*, not a lower bound on actual edge operator colength; another non-mean bound may be stronger.

For k>=2r² (true in the large-rank arithmetic family), B=2r D-Nr²; optimal allocation is e=2r-1 on Nr² coordinates, e=2r elsewhere. Hence
 C_min = [N n/(2 P^{2r})]*(1+2r²(P-1)/k).
Even ignoring the integer correction, no such certificate can improve below N n/(2P^{2r}). The alternating tree certificate from 12:30 has
 C_tree = (Nn/k)[(k-2r)/(2P^{2r})+(r-1)/P²+1/P].
Its ratio to that simpler floor is at most 1+2r P^{2r-1}/k. At the actual candidate's h=18 arithmetic example, P=p=535919, m_lifts=2^328 and k>=m_lifts^10/64=2^3274, exact arithmetic gives 2r P^{2r-1}/k<10^-780. Thus this particular endpoint mean method is already essentially optimal at that scale, regardless of how cleverly its orders or support are reallocated. This does not assume the balanced minimizer meets the rank conditions: allowing infeasible choices only strengthens the obstruction.

## Validation and change of direction
90 exact finite minimization cases with P=2,3,5, r=1..3, k=2r..8, N=2,4; dynamic programming checked 363,900 allocation transitions against the balanced formula, including 66 nonintegral-average cases. All matched. An exact integer comparison checks the 10^-780 gap for the selected arithmetic example. The convex transfer proof is independent of those tests. This rules out further mean-cost endpoint tuning as a meaningful accelerator in the actual large-rank mode, but does not address the separate rank-three surrogate benchmark or prove a lower bound on the genuine pairing. No actual global admissible data or fresh Lean replay. Benchmark remains 1048.26974 vs 2. Next: change mode to the local exceptional-rank/defect or near-inverse certificate, using exact source constraints; do not keep optimizing the same endpoint allocations.
