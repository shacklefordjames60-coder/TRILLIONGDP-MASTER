# JShackleford CMIE — count native Hecke cosets by a fixed subspace without enumeration

At a native marked place, reducing the [source parahoric](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L134-L147) identifies the incoming coset keys at one terminus with the h-dimensional subspaces L of F_q^k, where h=k−r. Instead of exporting the individual keys, fix an s-dimensional subspace B and count keys by j=dim(L∩B). The exact count is

    [s choose j]_q [k−s choose h−j]_q q^((s−j)(h−j)),

for max(0,h−(k−s))≤j≤min(s,h), and zero otherwise. Here the brackets denote Gaussian binomial coefficients.

To see this, first choose J=L∩B of dimension j, then choose the image M of L in F_q^k/B of dimension h−j. After taking the quotient by J and fixing any splitting, a subspace with these fixed choices is the graph of a unique linear map M→B/J. There are q^((s−j)(h−j)) such maps. The classification is independent of the chosen splitting. Summing over j counts all h-planes, recovering the Gaussian binomial [k choose h]_q.

This gives an exact compressed aggregate for any **local** quantity constant on these intersection classes; it needs at most min(s,h)+1 class terms instead of one per edge key. For integer weights depending on j, multiply each count by that weight before summing. When weights vary within a class, the count alone does not determine the weighted sum. The native origin, off-marked factors and exact pairing entries have not been shown to factor through j. Hence this is not a weighted transfer calculation, a new numerical bound, or an independent proof.
