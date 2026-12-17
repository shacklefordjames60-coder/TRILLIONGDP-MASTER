# JShackleford CMIE: wide targets give full rank on the rank-three obstruction family

The [three-digit barrier](JS-HECKE-THREE-DIGIT-NEAR-TOP-BARRIER.md) left a large family of columns indistinguishable by narrow near-top tests. In the **same admissible sectors**, this checkpoint proves full column rank on a subfamily containing more than (1-10^{-15}) of those columns at the specified prime. The rank certificate uses a wide target rectangle and does not build the matrix. It is a statement about restriction to that subfamily, not elimination of those coordinates from an arbitrary vector on the whole sector.

Keep (P=p=2^{61}-1), (N=20), (n=P^5), (q=P^{20}), (U=lfloor n/(64P)floor), and the actual cutoff (h=486000). In each selected sector the even block degrees (m_i) lie in ([U,2U]); odd block degrees are at least (n-2U). Write (delta=m-a) for the complement of a column and (d=m-b) for that of a target. Set

    K = h + floor(2n/(P²−1)) + 1.

Restrict the previous family's even columns to (0ledelta_ile m_i-K), leaving the odd columns unchanged. The fraction retained in each sector is at least (1-10K/(U+1)), by the product bound for ten factors of the form (1-K/(m_i+1)). Exact integer arithmetic verifies (Kle U) and (10^{15},10K<U+1).

## Why all targets in the wide rectangle are forbidden

Use (0le d_ile m_i-K) at even letters and (0le d_i<P^4) at odd letters. These are valid target indices. At an even letter the selected exponent at the target is at least (K). The opposite exponents are at most (n) at even letters and at most (P^4) at odd letters. Using their respective cyclic weight sums as in the preceding checkpoint gives defect at least

    K − (n + P·P^4)/(P²−1) = K − 2n/(P²−1) > h.

## Why the weight and digits identify each column

Consider two columns with the same exact even entries, the same odd entries modulo (P^4), and the same weight modulo (q-1). The differences in odd entries are (P^4 x_i), with (|x_i|le P). Dividing the modular weight difference by the unit (P^5) gives a linear combination of (1,P^2,ldots,P^{18}) with coefficients (x_i). Its absolute value is at most (P(q-1)/(P^2-1)<q-1). Therefore it is zero as an integer. Reducing modulo (P^2) and repeating proves all coefficients are zero. The columns are identical.

In each weight block, the [near-top moment extraction](JS-HECKE-RANK-THREE-NEAR-TOP-PIVOTS.md) now supplies all evaluations of products of binomial functions across this rectangle. In each even coordinate the binomial matrix on exact values (0,ldots,m_i-K) is triangular with unit diagonal. In odd coordinates Lucas gives the same triangular matrix on residues (0,ldots,P^4-1). The tensor product is invertible, so any subset of its distinct columns is independent. The result follows by the preceding injectivity and by disjoint weight blocks. This is an exact column-rank certificate; 300 sampled balanced-digit combinations across three primes also replayed the weight arithmetic.

**Proof boundary:** Full rank on a restricted family does not rule out cancellation against columns outside that family. The next step is to bound the *whole* sector by moving the certificate to all retained columns or accounting for the ones not covered. The uniform Hecke estimate, the global bound, and independent RH proof remain open.
