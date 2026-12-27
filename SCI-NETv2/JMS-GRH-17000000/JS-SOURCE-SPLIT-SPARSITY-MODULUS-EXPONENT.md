# JS-SOURCE-SPLIT-SPARSITY-MODULUS-EXPONENT (2026-12-26 19:30 ET)

Status: source-derived construction lemma proposal, exact integer checks; not formally replayed or an independent RH proof. Upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207.

Previous JS-SOURCE-LOGARITHMIC-MODULUS-SCALE.md (0be3d46bc013db9b3621c2ae9e9870703e4e971c) replaced a sufficient modulus witness n by one logarithmic in Q=q0*d. We now isolate the only exponential-in-n sparse-place conditions instead of charging them to the modulus witness.

## Direct source argument
Existence.lean:488–508 needs 2^s<=W^n, (5184 y)^n<=W, 7776 y n 2^n<=W for the sparse-set construction. Lines 620–641 couple this n to the modulus bound; 688–734 propagate the modulus witness into q1*d, b and q1 estimates. Lines 834–871 use that same n for the rank and prime windows. These uses can instead be partitioned:
* n_G for the sparse place construction and 2^s <= W^n_G.
* n_M for q2^2 <= W^n_M and q1*d <= W^n_M, the b construction and prime windows, with both n_G+1,n_M+1 <=W. Take n_M>=n_G or use max(n_G,n_M)+7 for the upper window exponent; then m<=W^n_G and 24L<=W^7 imply 24mL<=W^(max+7).

Take y=log x>=100 and eta in (0,1/100), W=exp(eta*y/6). The least power of two m>=sqrt(x) satisfies m<=2 sqrt(x). From 2^s=m^22,
log(2^s)=22 log m <= 11 y + 22 log 2 <=12 y.
Hence n_G>=72/eta suffices, independent of d and q0. Keep the existing conditions on geometric room and count with n_G, not n_M. The latter can be selected >390 log(Q)/eta from the prior result. Each fixed n_G or n_M admits the same eventual polynomial-versus-exponential estimate in x. Thus this split preserves the asymptotic existence proof's size premises without requiring uniform-in-d onset, which the analytic subfamily criterion does not demand. It leaves all other large-scale inequalities, class-number and constantBound requirements, actual prime-window existence and norm constraints intact.

For eta=1/200: n_G=14400; Q=170736720 has n_M=1482001 by the previous exact log certificate. Original padded shared witness was 20283522336001. This does not reduce the actual tower degree 2^s or field rank.

## Exact illustrative room checks
Restrict to y=2^k. Because 5184,7776<2^13 and log(2)<7/10 (positive exponential series proves exp(7/10)>2), sufficient coupled inequalities are
2^k >= 840 n (13+k);
2^k >= 840 (13+k+ceil(log2 n)+n).
They imply the two original room/count conditions when log W=y/1200.

n_G=14400 meets these conservative tests at k=29 (y=536870912).
n_M=1482001 meets them at k=36 (y=68719476736).
old n=20283522336001 meets them at k=61 (y=2305843009213693952).
Thus the isolated sparsity sufficient threshold in log(x) can be 128 times smaller than the prior logarithmic shared exponent bound, or 2^32 times smaller than the original padded shared bound. These are illustrative sufficient dyadic thresholds, not thresholds for all admissible data or measured runtimes. Increasing k preserves the inequalities because the left side doubles and the right side grows linearly. Checked 3072 exact integer comparisons across 512 consecutive k values for each of the three choices. The independent proof of the inequalities was symbolic; no new Lean replay.

## Consequence and remaining barrier
The large geometric room condition can be chosen independently of auxiliary-prime d. Actual prime nets, constantBound, class group, field data and weighted Hecke integrality remain dependent on d. A rich certified family is not established, and the fixed independent reconstructed benchmark stays 1048.26974 versus 2. Next audit whether the prime-window exponent itself needs max(n_G,n_M)+7 or can be derived directly from m<=2 sqrt(x) and log b<=W^6+1, and isolate the surviving d-dependent obstacles. No proof, runtime speedup or actual Hecke witness claimed.
