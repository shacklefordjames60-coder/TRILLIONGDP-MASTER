# JShackleford CMIE: exact modular shear constraints inside one Hecke sector

The [end-row shear test](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/acc80b2ddc70896f8d40488cf7f2a25f8da42b16/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-END-ROW-SHEAR-TEST.md) isolates terms when other sources cannot cancel. For a full fixed block-total sector, modular coefficient operators capture all cancellations exactly. This is a finite linear-algebra method, not a bound on the dimension.

## Shear buckets

Work over a field K containing the residue field F_q, where q=P^N; use the initial embedding to identify it with its image. For any elementary shear within either Levi block, each letter's shear parameter is t^(P^s), up to the fixed minus sign and transposition at odd letters. Expand the shear acting on the polynomial sector V. Every term has a parameter factor t^e with e=sum_s m_s P^s, where m_s is the number of variables moved in letter s; absorb binomial coefficients and signs into the sector operator. Reduce e=0 to 0, and e>0 to 1+((e−1) mod (q−1)). This is the reduction for functions on all of F_q, including t=0. Group operators to obtain
```
rho(g(t)) = sum_{a=0}^{q−1} t^a B_a.
```
The equality holds for every t in F_q. In particular a positive exponent divisible by q−1 belongs to the q−1 bucket, not bucket zero. A polynomial of degree at most q−1 is uniquely determined by its q values, so for projection pi onto forbidden cross-defect coefficients, pi rho(g(t))f=0 for every t if and only if pi B_a f=0 in every bucket. The equality gives exact cancellations within buckets, not term-by-term vanishing. Tested 20,000 exact parameter evaluations over F_4 against the unreduced Frobenius powers.

## Full group requires closure, not one pass

Let V_0 be the allowed coordinate subspace for this sector. Form a family of coefficient operators for all within-block elementary shears. Include within-block invertible diagonal scalings to generate the full Levi over F_q: these may be handled by evaluations, or by characters reduced modulo q−1 on nonzero t. For each one-parameter subgroup the span of its coefficient operators equals the span of its evaluation operators, by interpolation (ordinary Vandermonde on F_q, or on F_q^* for diagonal scalings). Iteratively define
```
V_(j+1)=V_j intersect (intersection_B B^(-1)(V_j)).
```
Here the inverse notation means a preimage, not invertibility. This is the subspace whose images by all generator evaluations remain in V_j. By induction V_j keeps precisely the vectors for which every word of length at most j sends the vector into V_0. The descending chain stops after at most dim(V) strict decreases; at equality it is invariant under all generators, hence under the whole Levi. It is then exactly the fixed-sector part of S_H. Checking generator families just once on the original f would not establish this, because two basis changes may jointly reveal a forbidden coefficient.

**Use and limit.** This replaces blind enumeration of Levi elements with linear subspace intersections, works with same-sector cancellation, and gives a reproducible finite rank certificate. It can still be large when q or the sector dimension is large. The next analytical goal is to find a sparse subset of these bucket operators whose ranks are uniform at the exceptional scales; an exact small computation is not the combined Hecke bound or an independent RH proof.
