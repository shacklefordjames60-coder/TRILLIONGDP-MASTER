# JShackleford CMIE — principal-level Gram ratio and conductor-factor valuation

The [finite slice checkpoint](HECKE-RATIO-SINGLE-SLICE-EXPORT.md) reduced the numerator ratio rho to two finite sums. Here the Gram side is reduced using the pinned norm-of-lift theorem. One of its factors can be evaluated exactly without assembling the Gram matrices, and **coprimality alone does not make that factor a unit**.

## Reduction to the common target space

For fixed j put d = D.targetDim and let R_theta be rallisOnGood on the common target space Y0. By [exists_normDet_goodLift_sq_eq](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Determinant/Chain/NormOfChain.lean#L126-L148), the lift Gram determinant in orthonormal source coordinates equals (A_j c_Q)^d det R_theta, with A_j independent of the twist. In a common, not necessarily orthonormal source basis both determinants acquire the same nonzero basis-volume factor. The untwisted c_empty is 1. Thus, at a fixed embedding with the relevant ratios represented in a valued coefficient field,

    v(det H_theta / det H_1) = d v(c_Q) + v(det R_theta / det R_1),
    v(det A_theta / det A_1) = d(v(rho) - v(c_Q)) - v(det R_theta / det R_1).

The second equality uses the comparison determinant transport. The two different upstream definitions named twistFactor must not be confused: c_Q here comes from the descent pair, not the auxiliary complex factor of the gluing period. This result compares determinants; it does not construct compatible local integral bases or imply that the compression preserves them.

## Exact conductor-factor valuation, by one order and a factorial interval per place

The [pinned descent-pair scalar](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Determinant/Norms/AdjointThetaLift.lean#L496-L502) is
`c_Q = (Nm Q)^(r t) ∏_(w∈Q) ∏_(i=t+1)^(t+r) (1-q_w^(−i))`.
For a rational prime ell coprime to Nm Q and v_ell(ell)=1, the contribution of w is the sum of v_ell(q_w^i−1) over that interval; the conductor prefactor and the q_w^i denominators have valuation zero. This term can still be positive, for instance the individual factor q=11, i=6 at ell=5 (illustration only).

For odd ell put h=ord_ell(q_w), U=floor((t+r)/h) and L=floor(t/h). When h does not divide i the summand is zero, and for i=h j it is v_ell(q_w^h−1)+v_ell(j), by lifting the exponent. So the contribution is

    (U-L) v_ell(q_w^h−1) + v_ell(U!) - v_ell(L!).

For ell=2 and odd q_w put U=floor((t+r)/2), L=floor(t/2). The contribution is

    r v_2(q_w−1) + (U-L) v_2(q_w+1) + v_2(U!) - v_2(L!).

The last formula follows by separating odd i and even i=2j. Factorial valuations are Legendre floor sums and need no factorial construction. The valuation of q_w^h−1 can be computed by modular powering at increasing precision, not by storing the integer power. If a uniformizer-normalized valuation in a finite extension is used instead, multiply this rational scalar's valuation by the ramification index.

Matched direct power valuations in 3,300 exact rational fixtures, 2,528 with positive contributions despite coprimality. Next mode of attack: obtain one genuine allowed twist's residue norms and an actual Rallis determinant ratio (or a certified eigensystem product with multiplicities), along with the matched finite sums for rho. Nothing here establishes those values, a new bound, Lean replay, or an independent RH/GRH proof.
