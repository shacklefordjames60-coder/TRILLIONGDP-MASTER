# JShackleford CMIE: exact thin-window shear pivots

This continues the modular shear-bucket calculation at commit 898f31fdf8fcb2384cfe3d4eea529de9d70a3bda. It gives a sufficient condition for detecting individual forbidden coefficients without constructing the full Levi closure. It is not a uniform bound for the Hecke operator.

## Lemma

Fix one elementary shear, one block-total sector and one output monomial. Let M be the set of feasible transfer vectors m=(m_0,...,m_{N-1}) from allowed input monomials to this output that have nonzero binomial coefficient in the residue field. The input monomial is unique for a given vector: reverse the prescribed transfers in each letter, using the opposite row direction where the action is inverse transpose. Write q=P^N and E(m)=sum_s m_s P^s. For each letter let w_s be the range (maximum minus minimum) of m_s over M.

If every w_s is at most P−1, then distinct vectors can share a shear bucket only if they differ by P−1 in every coordinate, with the same sign in all coordinates. There is at most one such pair: they must be the simultaneous bottom and top corners, all widths must equal P−1, and both corners must occur. Even that pair is separated if its lower vector is zero, since parameter exponent zero has a separate bucket on F_q. In particular, if at least one width is at most P−2, every feasible source is individually detectable. In the full-width case every source outside the possible endpoint pair is also individually detectable.

Proof: for a pair m,m', set d_s=m_s−m'_s. Its exponent difference lies between −(q−1) and q−1. The only possible multiples of q−1 are zero and the endpoints. An endpoint requires every d_s=P−1, or every d_s=−(P−1), respectively. If the difference is zero, reduction modulo P forces d_0=0 because |d_0|<P. Divide by P and repeat. This proves the claim. For a forbidden output, a singleton bucket forces the associated input coefficient to vanish because its transfer factor is nonzero. This uses all t in F_q, not just t=1. Computing coordinate ranges over a superset of feasible sources is sound, though it may miss singleton buckets.

## Why diagonal reweighting does not break a genuine bucket collision

For a Levi diagonal T conjugating this shear, write T g(t) T^(-1)=g(alpha t), alpha in F_q^*. Interpolation gives rho(T) B_a rho(T)^(-1)=alpha^a B_a for each bucket a (including a=0 and a=q−1). Thus for a fixed output weight, every possible source of that output through B_a has the same Levi diagonal character: its output character divided by the root character raised to a. Diagonal projectors can split different source weights elsewhere, but cannot separate two contributions to this fixed output in the same bucket. A different shear, a different output, or additional information about support is needed.

## Checks and next pass

Enumerated 10,308 signed digit-difference vectors for (P,N) = (2,2), (2,4), (2,6), (3,2), (3,4), (5,2), (5,4), (7,3). For each pair of parameters the only vectors with exponent difference divisible by q−1 were zero and the two constant extreme vectors, as proved above. These checks exercise the arithmetic lemma, not the actual Hecke eigenvalue or colength bound.

Next: identify forbidden outputs in actual Levi sectors whose feasible transfer windows are thin in every letter, or pick a second root to separate the surviving endpoint pair. The raw coordinate count does not suffice; no independent RH proof or certification is claimed.
