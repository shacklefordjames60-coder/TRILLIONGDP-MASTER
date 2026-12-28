# JS — first divided-contraction jet and matched weighted rank witness

Dec 27 23:30 ET. Extends 7afc23d37b11c9b0f7c023480a2024c3399d6e55 (mixed-precision residual rank), c4e3bc4a31c1482bcbe2066594c6c032b8f8c890 (cyclic monic basis), and f97244099443037c44079d6badfb275fd42b8273 (all-coset separator). Conditional source-interface lemma, not a full source pairing. No fresh Lean replay or independent RH proof; separate benchmark 1048.26974 vs 2.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207 grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean, edgeHeckeOperator: transposed operator uses each edge action rho(g) depthPower rho(beta), with invertible changes at both ends (the beta or its inverse depends on coset convention) and scalar unit for singleton H. TwistingData.lean defines polyAction, deepIndicator and Frobenius congruence. Work in the candidate unramified coefficient DVR. All steps below concern the transpose and its equal Smith invariants.

## 1. Normalized divided contractions require only first-order arithmetic

Let L(g) be polynomial substitution by the integral twisted action, B_s=sum_i X_(i,s)^p X_(i,s+1), and D_p scale each deep variable by p. Write pi_j for projection to homogeneous degree j in deep variables. The adjacent Frobenius inverse-transpose identity gives L(g)B_s=B_s mod p, pi_0(B_s)=0. Therefore the integral normalized polynomial has reduction
  Q_(g,s) := (D_p L(g)B_s)/p mod p
           = (pi_0(L(g)B_s)/p mod p) + pi_1(B_s mod p)
           = E_(g,s) + U_s.
Here E is degree ZERO in deep variables, whereas
  U_s = sum_(i shallow at s) X_(i,s)^p X_(i,s+1)
has deep degree ONE and is independent of g. Terms of deep degree >=2 disappear after division; the depth-one congruence error also disappears. Calculating E requires L(g) B_s only modulo p²; U is exact without a lift. This is not merely the claim that Q is primitive: its highest-deep-degree part is the SAME explicit polynomial for every edge.

For shift tuple j_s, total d=sum j_s, an input product B^j R has edge-normalized output modulo p given by product Q_(g,s)^j_s times pi_0(L(g)R), before outer transport. In particular arbitrarily large d requires only first-order contraction coefficients, not evaluating the entire unnormalized product modulo p^(d+1). This is an algebraic reduction, not a measured source runtime.

## 2. One separator suffices for simultaneously many relative depths

Take the prior cyclic separator S for a selected terminal coset and rotate it to that coset. Its selected shallow restriction S0 is nonzero; all unselected shallow restrictions vanish. It has degree D=(1+r(k-r))(p^(2r)-1) on each even letter, zero on odd letters. At the chosen terminal choose the polynomial input
  F_(j,R) = S * (product B_s^j_s) * R,
where in the selected chart R is a shallow-coordinate monomial. Its degree at letter s is a_s=a - D*[s even] - p*j_s - j_(s-1); require a_s>=0. Lift the rotated R to the integral ring. After applying ANY edge, the product of B powers contributes p^d. Divide this one input's edge output by p^d. The wrong cosets vanish modulo p because of S, with no need to use S^J or S^(d+1). The chosen output, after undoing its invertible outer transport and scalar, is
  S0 * R0 * product_s (E_(g,s)+U_s)^j_s.
The highest deep degree of this expression is d, with component S0 R0 product U_s^j_s.

Choose i_s one fixed shallow index for even s and a different fixed shallow index for odd s. In the weight order of the 22:30 checkpoint, M_s=X_(i_s,s)^p X_(i_s,s+1) is the unique leading monomial of U_s. Its deep variable occurs at letter s+1, with index i_s, distinct from every other selected deep variable. All R0 are entirely shallow. Thus the leading monomials product M_s^j_s * R0 are distinct: the selected deep exponents recover every j_s, and the remaining shallow exponents recover R0. For a fixed d, these polynomials are independent over the residue field; remove the common nonzero S0 using the domain property. For different d, take the highest deep degree in a putative relation, which cannot be canceled by lower-degree terms. Hence ALL the individually normalized output vectors are independent, simultaneously, even though lower-depth E terms are unknown. No identification of the whole normalized matrix A in the old monic basis is needed here.

Use the previous Hall matching: one selected edge per terminal with distinct origins. After individual division and reduction, the outputs from different terminals are supported on their distinct matched origins. Independence modulo p gives a unit minor (split injection) for the entire family of normalized witnesses. It follows that, for any J, the image of the actual source-shaped operator modulo p^J contains a submodule of length at least
  U * sum_(d<J) (J-d) [z^d] F(z),
where U is the number of classes and F(z)=sum_j z^(sum j_s) product_s C_(k_s)(a_s), k_s=r even, k-r odd, C_b(n)=binom(n+b-1,b-1) for n>=0 and zero otherwise. This follows by mapping the actual integral input vectors: each output is exactly p^d times the corresponding primitive normalized vector, and those primitive vectors have linearly independent residue images. For W=C_k(a)^T the truncated colength is consequently <=U*(W*J - the displayed sum without U). This is a global conditional witness family, stronger than isolating a single edge. Unlike the uniform S^J construction, one separator supports all relative depths simultaneously. It still covers only selected shallow remainders and does NOT establish the target upper loss or complete rank.

## 3. Small transfer and exact validation

For q=floor(a/p), state prev,cur in 0..q, define K_s(prev,cur)=C_(k_s)(a-D*[s even]-p*cur-prev) z^cur. The generating polynomial F is trace((K_even K_odd)^(T/2)). Cycle closure enforces every degree constraint. Compute the first J coefficients using truncated polynomial operations, so cur>=J may be dropped; compare to old enumeration over (q+1)^T tuples. With matrix dimension M=min(q+1,J), dense truncated multiplication has O(M³ J² log T) coefficient operations, ignoring coefficient bit growth, with O(M² J) storage. This is theoretical only; actual candidate a,T huge.

Validation: 66,104 exact first-order coefficient checks covering 5,298 alternating matrix/parity instances in Z/p², p=3,5,7 with invertible lifts; 21,626 distinct leading-monomial checks; 5,760 exact transfer-coefficient comparisons; 5,085 weighted-length bounds. All agree. Illustrative k=4,r=2,p=3,T=4,a=12 and separator-degree budget D=1 (toy budget, NOT actual separator) gives 630,532 independent-label counts out of full weight dimension 42,859,350,625, illustrating why this still is not a complete certificate. The proof is symbolic and the small examples do not instantiate the actual exceptional source. Reusable for relative-depth interpolation, normalized polynomial jets and modular lattice rank verification.

Next: enlarge the shallow remainder family using higher-depth local coordinates or show a sharper aggregate bound for the uncovered residual. A polynomial family of divided contractions plus a single separator now avoids high precision and wrong-coset cancellation for these witnesses; it does not resolve all source directions or the weighted global determinant.
