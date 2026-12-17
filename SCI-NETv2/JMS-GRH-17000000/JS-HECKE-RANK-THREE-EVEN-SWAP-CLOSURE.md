# JShackleford CMIE: the reverse adjacent swap removes the growing factor

At the [fixed rank-three example](JS-HECKE-RANK-THREE-SPARSE-ODD-PROBES.md), using the swap condition at even letters, not just at odd letters, removes the power-of-P loss in the bound along n=P^5. The resulting numerical upper bound is between 2^10 and 2^11 at P=2^61−1, still larger than the target 2. This checkpoint is not an independent RH proof.

Keep N=20, n=P^5, q=P^20, h=486000, and put V=q−1, w=P^19, S=V/(P−1). Write t_i=n−m_i for the degree outside the two-row block, and δ=m−a for a retained column. In the sectors with positive odd outside degrees, the earlier pivots leave only columns with δ_s≥m_s−K+1 at every even s, where K=K'_e; each odd outside degree is in [1,O−1], where O=K'_o. For the sectors with a zero odd outside degree, use K_0=K_e and O_0=K_o from the previous wider probes.

## The even-letter swap restriction

At an even letter s the swapped column's distinguished exponent is δ_s. For j=s−1, the largest cyclic weight is w, and the opposite exponent at this odd j after swapping is m_j−δ_j. The selected exponent there is nonnegative. All other weight differences are at least −n. Consequently the swapped defect at s is at least

    δ_s − [w(m_j−δ_j)+n(S−w)]/V.

A retained column must make this at most h. Using m_j≤n and δ_s≥m_s−K+1 gives

    m_s + 1 ≤ h + K + n(S−w)/V + w(n−δ_j)/V.

This is the opposite pairing from the [odd-letter swap bound](JS-HECKE-RANK-THREE-ADJACENT-SWAP-BOUND.md). The ten odd-to-even pairs are disjoint. Sum over δ_j from 0 to n, over at most O−1 positive outside degrees t_j, and over at most K eligible even exponents per m_s. A valid per-pair upper bound, rounded up, is

    C = ceil(K(O−1)(n+1) [h+K+n(S−w)/V + wn/(2V)]).

Here the final term is the exact average of w(n−δ_j)/V across δ_j=0,...,n. This overcounts by allowing δ_j beyond its actual sector degree and by discarding the opposite-direction pair condition.

## Zero-outside sectors and the final comparison

Without resolving odd digit aliases in the zero-outside cases, the universal lower bound on the swapped even defect is δ_s−n/(P−1). Thus their even degrees are bounded by M_0=h+floor(n/(P−1))+K_0−1. Let

    A_0 = K_0(M_0+1) − K_0(K_0−1)/2
    B_0 = O_0(n+1) − O_0(O_0−1)/2
    E_0 = A_0^10 [B_0^10 − (B_0−(n+1))^10].

The subtraction preserves exactly those degree tuples with at least one zero odd outside degree in this upper count. At the sample prime, K_0−1≤M_0≤n, so the triangular sum for A_0 is valid. The fixed-example normalized upper bound is

    (q²+q+1) (C^10+E_0) / binomial(n+2,2)^20.

Exact integer arithmetic puts it strictly between 2^10 and 2^11; the exception contribution by itself is less than 1. The size cancellation is structural: K is of order n/P², O of order n/P, and the bracket of order n/P. Thus each positive-sector pair contributes at most order n^4/P^4, cancelling the q² normalization across ten pairs. The exceptional contribution tends to zero along the same family.

**Remaining task:** sharpen the constant, not the leading power, at this example. In particular the independent pair count above discards the opposite-direction constraint and all additional cancellation among the leftover columns. A bound at this particular scale would still not prove the uniform Hecke estimate or the Riemann hypothesis.
