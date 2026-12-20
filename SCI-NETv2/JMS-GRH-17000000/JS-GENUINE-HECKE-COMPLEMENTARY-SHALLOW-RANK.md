# JShackleford CMIE: two residual ranks suffice for every Frobenius letter

This refines the [depth-zero cross-block evaluation](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/ae05afd21432446bfa4355bdc928fc4fcf4aed1b) using the **actual parity action**, not assuming all letters act by the same ordinary matrix. Here U,V are the two relative frames over the common local residue field, after absorbing the matched endpoint basis changes over W.

The [source letter action](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/UpperBound/Divisibility/HeckeEdges.lean#L537-L555) is ordinary for even letters, inverse transpose for odd letters. Each residue embedding is a field embedding and preserves ranks. Thus in the consistent untransposed convention, all even letters use t_+=rank(U_11 V_11), and all odd letters use t_−=rank((U^(-T))_22 (V^(-T))_22). Block 11 is r by r; block 22 is (k−r) by (k−r). Transposing the whole cross-block gives the same ranks. One pair of smaller rank computations suffices regardless of the number of Frobenius letters.

There is a useful certificate that avoids the odd product altogether. Put a=rank U_11 and b=rank V_11. The complementary nullity identity gives
    rank((U^(-T))_22) = k−2r+a,
    rank((V^(-T))_22) = k−2r+b.
For example, to see that U_11 and (U^(-1))_22 have the same nullity, write the standard splitting as E_1⊕E_2. The first nullspace is E_1∩U^(-1)E_2, and U sends it bijectively onto E_2∩U E_1, the second nullspace. Transposition preserves rank. By the inequalities for ranks of products,
    max(0,k−3r+a+b) ≤ t_− ≤ k−2r+min(a,b).
If the even product is invertible, both U_11 and V_11 are invertible, so the odd product is also invertible. If the even product is zero and there is a positive-degree even letter, the whole shallow compression is zero. If both parities occur and k>3r, the even product alone therefore determines whether the whole compressed block is zero, although the precise nonzero rank still depends on the odd product unless the even product is invertible.

Exact check: all ordered pairs in GL(3,F_2) and GL(2,F_3), all possible internal split indices, for 58,752 comparisons. The complementary identities, product bounds and full-even-rank implication held throughout. These verify the linear algebra, not the actual list of cross frames; machine verification and the global weighted bound remain open. No independent proof.
