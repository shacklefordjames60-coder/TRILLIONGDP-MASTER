# JS — adaptive residual-depth separator and quantitative scope obstruction

Dec 28 00:00 ET. Extends 16b44427477afb56674bf72ce8b516ae33911987 (first divided-contraction jet), f97244099443037c44079d6badfb275fd42b8273 (all-coset separator), and c4e3bc4a31c1482bcbe2066594c6c032b8f8c890 (monic leading basis). Conditional source-interface proof; no full genuine global pairing, fresh Lean replay, or independent RH proof. Separate benchmark still 1048.26974 vs 2.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean edgeHeckeOperator and TwistingData.lean depth and alternating Frobenius action. Use candidate unramified DVR, T=2h alternating letters, P=p, one marked orbit and singleton H. Retain all source hypotheses, including admissible level and finite regular matching.

## 1. Adaptive separator power matches residual depth, not total depth

For cyclic contraction shifts j_s with total d=sum_s j_s, choose a monomial R in the selected edge chart whose total deep-variable degree is t. Exclude exactly one deep variable at each letter, namely the incoming selected index i_(s-1) from the leading term of U_(s-1). All other deep variables and all shallow variables may occur. Let S be the selected coset separator, with degree D=(1+r(k-r))(p^(2r)-1) on even letters, zero on odd letters. Use the input
  F_(j,R) = S^(t+1) * product_s B_s^j_s * R.
Lift R by inverse substitution for that chosen chart, so it is exactly the desired depth-t monomial after the selected integral basis change. Its per-letter remaining degree is
  a_s = a - D*(t+1)*[s even] - p*j_s - j_(s-1).
Only nonnegative a_s are allowed.

Every edge contribution has divisibility p^d from the universal B factors. Each wrong coset is divisible by p^(t+1) from S^(t+1), hence vanishes modulo p AFTER division by p^(d+t), regardless of the wrong-edge transform of R. At the selected edge, the depth scaling of R contributes exactly p^t and the individually normalized residue is
  S0^(t+1) * R * product_s(E_(g,s)+U_s)^j_s,
before the invertible outer transport and scalar. Its leading deep-degree component has total deep degree d+t and equals S0^(t+1) R product U_s^j_s. No lift beyond the first-order normalized contraction data and the exact integral chart choice is needed in this expression.

In the order that compares deep-degree first, then the monic weight order of c4e3bc4, the leading monomial is
  LM(S0)^(t+1) * R * product_s M_s^j_s.
The chosen deep variable at each letter records exactly j_(s-1) (R excludes it). All remaining deep exponents record the deep part of R and determine t. Thus two distinct tuples j,R cannot share this leading monomial: after recovering j,t and the deep exponents, divide out the known monomial powers to recover shallow R. This proves simultaneous residue independence across all normalized inputs, even with different t,d, and without knowing E coefficients. By the same Hall matching as the prior checkpoint, selected origins differ between terminal classes; normalized outputs are independent for the full transpose edge sum. The family strictly includes the midnight predecessor's t=0 family whenever the available degree permits a positive t and an other-deep coordinate.

## 2. Exact bivariate cyclic transfer

Fix t, outside the local transfer. At letter s, write k_s=r for even and k-r for odd, ell_s=k-k_s-1 for the number of OTHER deep variables. Let C_b(n) count degree n monomials in b variables, including C_0(0)=1 and C_0(n>0)=0. For previous and outgoing shift i,j, form
  K_(s,t)(i,j;z,w) =
    z^j sum_(u=0..a_s) C_(k_s)(a_s-u) C_(ell_s)(u) w^u,
  a_s = a-D*(t+1)*[s even]-p*j-i.
Use zero when a_s<0. The count of normalized witnesses at valuation shift v=d+t is
  N_v = sum_(0<=t<=v) [z^(v-t) w^t] trace((K_(even,t) K_(odd,t))^h).
Only t<=floor(a/D)-1 and shifts j<=floor(a/p) occur. For U source classes and W=C_k(a)^T, the truncated colength for any J is at most
  U*[W*J - sum_(v<J)(J-v)N_v].
This follows from independent normalized output vectors, each multiplied by p^v in the actual image. At a fixed precision J one needs t<J and shifts less than J; tile/truncate polynomial multiplication instead of enumerating (floor(a/p)+1)^T tuples. This is a mathematical rank/length certificate, not an actual measured source matrix runtime.

## 3. Important obstruction: this whole family remains too small

The preceding extension is stronger locally, but it has an exact global limitation. Suppose k>=3. At least one parity has ell_s>=1, and each of the h letters of that parity has a designated OTHER deep variable. For every witness, its leading monomial has exponent at that variable <=t<=floor(a/D)-1. Neither the selected contraction leading monomials nor the shallow separator leading monomial changes this exponent. For a uniform degree-a monomial in k variables, the fraction with one exponent <=L is at most
  (L+1) C_(k-1)(a)/C_k(a) = (L+1)(k-1)/(a+k-1).
Taking L=floor(a/D)-1, distinct leading monomials thus give
  sum_v N_v / W <= [floor(a/D)(k-1)/(a+k-1)]^h
                <= (k/D)^h <= (p²-1)^(-h).
Here 1+r(k-r)>=k for 1<=r<k. This is an upper bound on the count offered by THIS constructive family, not on the actual rank. Its maximum possible normalized image length is at most the same tiny fraction of WJ, at any J. The real candidate p=535919, r=18, h enormous satisfies k>=3. Consequently even the adaptive relative-depth method cannot alone come close to the required global loss upper certificate. Do not keep tuning the one-separator family as a route to the full determinant. This is a scope obstruction and an acceleration decision: redirect to the aggregate source primitive/defect restriction theorem or a substantially different witness that covers the missing directions.

## 4. Exact finite validation

70,212 direct distinct leading-monomial checks across small p,k,r,T,a,D; 3,720 bivariate transfer coefficient comparisons to tuple enumeration; 3,720 weighted image-length checks and predecessor inclusion checks; 612 exact coordinate-count obstruction checks. No discrepancies. For toy k=4,r=2,p=3,T=4,a=8,D=1,J=5 (D is a synthetic budget, NOT actual Grassmannian separator degree), lower image-length witness grows from 139,402 to 629,245 per class, factor 4.514, against ambient 3,706,003,125. It is still a tiny fraction and not an improvement of the reconstructed numerical benchmark. Reusable algebraically for noncancellation of selected weighted polynomial families and residual-depth rank certificates.

Next mode: stop trying to cover the global bound by this single matching/one-separator family; study the pinned source edgeRestriction / primitive pairing/defect condition for a dimension-aggregate reduction that does not lose most weight directions. The exact scope obstruction justifies this pivot. Need actual admissible source inputs and full formal verification; no independent RH conclusion.
