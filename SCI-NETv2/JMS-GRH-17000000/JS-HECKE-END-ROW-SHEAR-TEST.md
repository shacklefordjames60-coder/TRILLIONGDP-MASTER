# JShackleford CMIE: a Levi shear eliminates the two-end-row counting obstruction from its own span

The [coarse-grid counterexample](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/7b46b8a1888595ed45d720e661eea60d8c724271/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-COARSE-GRID-COUNT-COUNTEREXAMPLE.md) produces too many raw monomials obeying every defect inequality. They do not automatically yield that many compatible polynomials. One Levi shear detects many of these terms; at zero cross cutoff and with both blocks of size at least two, only one end-row monomial survives in their span.

Let the block sizes be r and k−r, with k−r≥2. Write R=k−1. Let f be supported only on rows 0 and R, of degree n per letter. For a monomial parameter v_i, its minority entries are row R at even letters and row 0 at odd letters, as in the counterexample. Suppose f is in S_H: in every Levi translate, every monomial with nonzero coefficient has cross-root defect ≤H at every letter. We need no extra conditions at the other roots of those translates.

Choose a right-block transvection whose substitution sends x_R to x_R+x_r at even letters and fixes x_R at odd letters. It exists because the odd action is inverse transpose and the shear coefficient 1 stays 1 in all embeddings. For an even letter i, in the translated monomial select the term that moves all v_i units from R to r at i and keeps every other letter unchanged. Its coefficient from the given source term is 1, even in positive characteristic. No second source term in the end-row span can contribute: every Levi substitution preserves the two block totals in each letter, and those totals uniquely determine v across the entire end-row support.

If r≥2, the first block's boundary row r−1 remains absent, so the cross-root defect at i of this selected term is exactly (1+1/(q−1))v_i. Thus each nonzero end-row coefficient has v_i≤H/(1+1/(q−1)) in every even letter. If r=1 the left boundary row is row 0. Its even letters contribute at worst −n times the sum of even powers divided by q−1; the odd letters contribute nonnegatively. The selected term's cross defect is therefore at least
```
(1+1/(q−1))v_i − n/(P²−1).
```
So v_i≤(H+n/(P²−1))/(1+1/(q−1)), an extra power of P over the raw family at H=0 in that parity. Checked 45,072 exact defect computations of these two cases.

When r≥2 as well as k−r≥2, reverse rows and parity to obtain the same strict bound for odd letters. At H=0 this rules out every term in the end-row span except v_i=0 for all i. That surviving monomial really lies in S_0: after a Levi substitution it is still supported only in the left block in even letters and the right block in odd letters. The distinguished cross entries vanish and all signed cross differences are nonpositive. Thus the intersection of S_0 with this span has dimension exactly one.

**Scope and next step.** An arbitrary polynomial can include other supports with the same block totals, so their contributions can cancel. The shear test proves neither a bound on the full S_H nor an independent RH proof. It identifies manageable sectors: each prescribed block-total vector is stable under the Levi action, so cancellation between sectors is impossible. The next useful problem is bounding the kernel inside sectors with internal row multiplicities, not counting individual raw exponent arrays.
