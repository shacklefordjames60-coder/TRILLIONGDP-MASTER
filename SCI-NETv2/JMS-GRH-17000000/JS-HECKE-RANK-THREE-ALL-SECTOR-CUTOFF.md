# JShackleford CMIE: whole-sector vanishing and an all-sector bound in rank three

This extends the [selected-sector argument](JS-HECKE-RANK-THREE-OBSTRUCTION-SECTOR-BOUND.md) to **every** sector at the fixed admissible example (P=p=2^{61}-1), (N=20), (n=P^5), (q=P^{20}), (h=486000). The upper bound is still far above the target. This is not a counterexample to the actual defect-space bound.

As before, m_i is the total degree inside the two-row block; the outside degree is n−m_i. Use all odd probes (0le d_i< P^4), truncated at (m_i) in each letter. Truncation loses no ability to separate residues: if m_i<P^4 all its actual odd-column entries are exactly the residues 0 through m_i and their evaluation matrix is triangular with diagonal 1. Otherwise all (P^4) residue rows are available. As before, an exact even vector and an odd residue tuple determine at most one column in each weight block by balanced base-(P^2) uniqueness.

## Vanishing and dimension

Set
```
K_e = h + floor(2n/(P²−1)) + 1
K_o = h + floor((P n + P⁴)/(P²−1)) + 1.
```
At an odd letter (i), the distinguished exponent is the fixed outside degree (n-m_i). In the negative part of the defect formula, opposite exponents at even letters are bounded by (n) and those at odd letters by (P^4). With origin at odd (i), the respective cyclic power sums divided by (q-1) are (P/(P^2-1)) and (1/(P^2-1)). Thus the entire probe rectangle, with **all** even complements allowed, is forbidden as soon as any one odd outside degree is at least (K_o). Odd residue interpolation and the full even triangular matrix then give full column rank, so the sector is zero.

In each sector not eliminated this way the even-letter triangular argument still works: a column is a pivot if any even complement is at most (m_i-K_e); combine over odd probes to isolate its odd residue tuple. Hence the surviving dimension is at most
```
product_{i even} min(K_e,m_i+1) · product_{i odd} (m_i+1).
```
The displayed formula also applies when an even block has degree smaller than (K_e); that letter merely provides no pivots.

## Sum without enumerating sectors

The choices of the degree tuple factor when summing this upper bound. Define V = binomial(n+2,2),
```
A = K_e(n+1) − K_e(K_e−1)/2
B = K_o(n+1) − K_o(K_o−1)/2.
```
Here (A=sum_{m=0}^n min(K_e,m+1)), while (B=sum_{t=0}^{K_o-1}(n-t+1)) sums over allowed odd outside degrees. The full normalized bound is therefore
```
(q²+q+1) (A B)^10 / V^20.
```
Exact integer comparison puts this upper bound strictly between (2^{639}) and (2^{640}) at the fixed prime. The vanishing cutoff improves the same calculation without the odd-sector restriction by a factor greater than (2^{599}), but does not reach the required (1+	heta=2). In leading powers this reduces the deficit from order (P^{20}) to order (P^{10}) along (n=P^5), fixed (N).

**Next fastest route:** use coupled odd-letter equations inside the surviving sectors to remove another factor of order (P) per odd letter, rather than merely sharpening constants in these independent cutoffs. No Lean replay or independent Riemann hypothesis proof is claimed.
