# JS — 16 compatible marked-edge transports and exact depth-zero scalar

Dec 27 20:00 ET. Source-dependent constructive candidate, conditional on the actual admissible source level and the previous nonprincipality/17-grade certificate. Extends f40d3de2ca1969d3179d4b586f2673f71f37e496 (explicit one-edge norm-one transport), and 8e86420ecf5400ca79e956475b29683391b30dfc (all marked places in one orbit). No full global matrix, fresh Lean replay or independent RH proof. Separate benchmark 1048.26974 vs 2.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, UpperBound/Divisibility/HeckeEdges.lean edgeStep, HeckeEdges.rep_mul_edgeStep_eq and h_edge. Source group is standard definite unitary, J=1. Denote the previously constructed norm-one element by w=c/bar(c) to avoid confusing it with the Frobenius generator -p.

## 1. One class-compatible path, not separately chosen edge gauges

Let gamma=diag(w I_r,I_(k-r)), d=diag(p I_r,I_(k-r)), h=ofSplitPlace_l(d), t=ofSplitPlace_l(gamma_l). The element t/h is in maxCompactAt l subset K, since w/p is a unit. Thus t and h have the same local valuation and grade. Set rho_0=1 and for j>=1
  rho_j = gamma^(-j) * t^(j-1) * h.
These are explicit adelic points, each integralAbove p: at l their first block is p/w independently of j, at the conjugate place the appropriate inverse-conjugate, and elsewhere above p gamma is a unit matrix. Away from p these are legitimate rationally transported finite adelic components.

The identity-coset edge from the class [rho_j], j>=1, sets its local component to d. Its new adelic point is rho_j*t, since (rho_j)_l^(-1)*d=gamma_l. Exactly
  rho_j*t = gamma*rho_(j+1).
For j=0 the edge is h=gamma*rho_1. The same rational part gamma and origin basis-change diag((p/w)I_r,I) work for each consecutive step. Arbitrary parahoric representative of the identity coset only changes the K-factor as in the previous checkpoint.

The class of rho_j equals [h^j] because gamma^(-j) is rational and (t/h)^(j-1) lies in K. The prior descent shows the edge grade g in Z/17 is nonzero for r not divisible by 17 and the grade certificate's hypotheses. Hence [rho_0],...,[rho_16] are all distinct: their grades are 0,g,...,16g. The choices of representatives can therefore be made simultaneously, not one incompatible choice per edge. This constructs 16 linked identity-coset edges without an enumeration of classes. It does NOT show rho_17 returns to rho_0: matching grade does not imply matching class. It also does not show uniqueness of paths between these endpoints.

## 2. The marked path has an exact depth-zero projector

At the p-adic place selected previously, the normalized unit U=w/p reduces to 23499+353243u with u²=-9239. The positive-degree source weights are precisely the full orbit of T marked places. In the chosen ordering even positions induce l and odd positions bar(l). The orbit generator -p has order 2 modulo 36960 and is identity on Q(u); thus every even position fixes E'=Q(u,zeta_36960). Consequently for the diagonal edge gamma the normalized coefficient in depth zero is independent of monomial allocation there. Explicitly, degree a at each place, h_t=# entries in the first r variables, depth
  sum_even(a-h_t)+sum_odd h_t.
Depth 0 exactly when all even monomial degrees are in the first r variables and all odd degrees are in the complementary block. The coefficient then reduces to
  lambda=U^(-a T/2).
All other diagonal entries vanish mod p. Hence that single edge operator reduced mod p is lambda P_0, where P_0 is a coordinate projector. Its rank is exactly
  R_0 = [binom(a+r-1,r-1)*binom(a+k-r-1,k-r-1)]^(T/2);
full weight dimension is binom(a+k-1,k-1)^T. For the 16-step distinguished path the product of these reduced edge maps is lambda^16 P_0, which is nonzero because lambda is a unit and P_0 is nonzero. This is a path contribution ONLY, not a block of the full operator power after all paths are summed. Interference/cancellation remains the missing certificate.

## 3. Finite arithmetic shortcut

The multiplicative order of U in F_(p²)^* is exactly 47,868,195,760 = 2^4*5*7*11*29*267959. The group order factors as 2^5*3*5*7*11*29*267959. Verified the power at the proposed order equals one, all six prime-divisor order exclusions are nontrivial and the remaining large factor is prime by trial division. Thus lambda can be evaluated by reducing a*T/2 modulo this 36-bit order, rather than multiplying T separate scalar factors. In the earlier illustrative h=18 tower (s=7216,c=13) T/2 mod order=33834256704; U^(T/2)=515739+260331u, with inverse 517117+531793u. Therefore lambda=(517117+531793u)^a for that arithmetic candidate, without claiming a fully instantiated admissible D.

Validation: 272 exact grade checks for all 16 nonzero grades and 17 positions; 360 exact small-model projector rank equalities with 13014 composition evaluations, all consistent; order power and 6 prime-divisor checks above. The path construction itself is algebraic from the source, not a synthetic simulation of class membership. Storage for the path is 16 symbolic points sharing the same gamma, no expanded T-letter tensor. Reuse: small-field scalar transport and compression along class-graded paths. No genuine whole-matrix timing or measured determinant.

Next: separate the contribution of the other edges with the same origin/terminus grade and identify a noncancellation criterion or a genuine finite block. The grade alone does not distinguish other paths, so do not infer a global determinant from the distinguished product. Actual admissible level data, complete pairing and formal verification remain required.
