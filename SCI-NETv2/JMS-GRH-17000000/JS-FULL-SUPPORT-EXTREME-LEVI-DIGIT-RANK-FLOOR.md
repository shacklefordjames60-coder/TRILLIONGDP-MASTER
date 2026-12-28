# JS — full-support extreme Levi row and central digit-rank floor

Dec 28, 2026. Consolidated research checkpoint following extended live conversation; prior 02:00 step d540939114574d124aa6925c9d11f416c4c4455d established a digit-resolved conditional rank bound. Here a direct source-compatible rank contribution is proved, without enumerating all Levi translates. No full source profile, fresh Lean replay, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: TwistingData.lean defectWeight, rootVar, polyAction, translatesIn and defectConditions; DefectCount.lean defectCone and its documented cyclic defect formula; ElementaryDivisorTheorem.lean exists_isEdgeCondition. Use candidate p=535919, P=p, N=T, q=p^T, both Levi block sizes r,k-r >=2, and H=3*defectThreshold(k,c)=9kc. Source degree a and precision c=5 k² T². Earlier compression uses forbidden-coordinate rows B and remaining G.

## 1. Maximal defect on each exact Levi multidegree

Fix degree a per letter and d_s in the first block, a-d_s in the second. Distinguished coordinates are A=r-1 and B=r (zero-based). Let v_s be a-d_s on even letters and d_s on odd letters. For any monomial beta with this block multidegree, set x_s=epsilon_s*(beta_(B,s)-beta_(A,s)), and let u_s be beta_(B,s) if even, beta_(A,s) if odd. Then x_s<=v_s and u_s<=v_s. The source defect at letter t is
  D_t(beta)=u_t + sum_s p^((s-t) mod T) x_s/(q-1).
An extreme monomial beta* attains all these upper bounds simultaneously: put all second-block degree on B in even letters and on a fixed coordinate other than B in odd letters; put all first-block degree on a fixed coordinate other than A in even letters and on A in odd letters. Then
  D_t(beta*)=v_t+sum_s p^((s-t) mod T)v_s/(q-1).
This is the exact maximum of the defect over the whole fixed block multidegree, not merely over sampled permutations or transvections. It follows that if every D_t(beta*)<=H, no initial forbidden row occurs in that multidegree. If any D_t(beta*)>H, beta* is an actual forbidden monomial. For quick screening, if any v_t>H it is forbidden; if all v_t<=H/2 it is not.

Compute the cyclic weighted sums once and update by
  p S_(t+1)=S_t+(q-1)v_t.
Thus exact classification of a multidegree needs O(T) integer operations rather than repeatedly evaluating T summands per letter. Big-integer bit costs are not included; the actual candidate T remains enormous.

## 2. Full-support row from one Levi group element

Over F_q (p odd), for any block of size m>=2 and two distinct chosen output indices b,c, choose u=(1,...,1) and v with all entries nonzero and sum v=0. For even m take pairs 1,-1; for odd m>=3 use 1,1,-2 plus pairs. Extend u to a basis of the annihilator of v and assign those m-1 row vectors to every row except c, with u in row b. Choose row c to pair to 1 with v. The resulting g in GL_m has row b all nonzero, and g v=e_c so row c of g^(-T) is v, also all nonzero.

Apply one such g in each Levi block using the output indices of beta* above (even desired row of g and odd desired row of g^(-T)). The coefficients in the Frobenius-conjugate embedding at each letter stay nonzero. For ANY input alpha in the fixed multidegree, the coefficient of beta* under the twisted action is a product of powers of these nonzero entries, one output coordinate per block per letter; there are no competing multinomial terms because every factor must contribute to the same selected output coordinate. Thus this coefficient is nonzero.

If beta* is forbidden, e_(beta*) rho(g) belongs to the actual source constraint row module and has full support on its entire multidegree. After removing forbidden coordinates it still has full support on the remaining good coordinates of that component. Project it by the integral torus characters and precision-budgeted digit projections from 02:00. Every nonempty good label (multidegree, torus character, first exponent digits) contributes a nonzero row in its own disjoint block. This proves a lower bound on dim U_digit without a global edge operator or full local matrix:
  dim U_digit >= sum_(eligible multidegrees) #nonempty good labels.
It does not show that each label has rank equal to its size. Nor does it automatically improve the source's existing residue dimension estimate.

## 3. Explicit central-multidegree rank floor

In the candidate, H>=2(p-1). Define L=max(H+1, max(r,k-r)*(p-1)). If a>=2L, take d_s in [L,a-L] independently for all T letters. Every v_s>H, so each such multidegree is eligible. In a block of m variables with total degree d>=m(p-1), every choice of the first m-1 least-base-p digits specifies a unique final digit modulo p. The sum of these digits is <=m(p-1)<=d and congruent to d, so the remaining multiple of p can be placed on a NON-distinguished coordinate of the block. Keeping the distinguished coordinate equal to its least digit gives a representative with both distinguished exponents <=p-1 in every letter. Its defect is <=2(p-1)<=H since the normalized geometric weights sum to 1. That representative is good.

Thus every central multidegree has all p^((k-2)T) least-digit labels represented by good monomials, each at least one torus-character refinement. The full-support row proves the explicit rank floor
  dim U_digit >= (a-2L+1)^T p^((k-2)T).
Combine with d_j<=|G|-dim U_digit for all j<=e from 02:00, and independently with the existing source residue dimension bound (take the smaller upper bound; do not add incompatible improvements). In the original source scales x>=2, k<=3x^5, T<=x^12, so H<=1215x^39 while a=xb, b>=x^(10^12); central interval is nonempty and immense. This is a genuine symbolic source-scale rank contribution conditional on admissibility, but it may remain tiny compared with W=C_k(a)^T. The actual residual lifting dimensions or global benchmark are not computed. The source pairing still cannot be declared closed.

## 4. Exact arithmetic checks and reuse

504 finite-field matrix/inverse-column construction checks, 55,440 nonzero pure-output coefficient checks, 129,600 exact maximal-defect coordinate comparisons, 30 digit count identities, and 11,100 explicit good low-digit representatives across 36 block-size/degree cases. All passed; these validate the symbolic construction on small finite models, not the actual gigantic source classes. Three candidate threshold comparisons also passed. Reuse: sparse endpoint coefficient certificates for symmetric powers, exact cyclic defect screening, and rank floors from disjoint modular labels.

Next: determine whether more than one independent row per good digit label is achievable by varying the two nonzero dual-coordinate vectors, or whether a dimension-count obstruction makes this particular floor negligible relative to the source theta budget. This is a specific aggregate local target, not an isolated edge search. No independent RH conclusion.
