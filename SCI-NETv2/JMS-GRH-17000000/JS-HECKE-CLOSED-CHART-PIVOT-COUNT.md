# JShackleford CMIE: closed product for the Hecke chart pivot count

This evaluates the [distinct-row leading-pivot certificate](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/d25d5abb92fe32b0b01f3e0fccce484b3460be90/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DISTINCT-ROW-CHART-PIVOTS.md) without enumerating any source monomials, residues, or leading terms.

Let d be the block rank, t the number of selected earlier letters, M the distinguished degree, and A_s their degrees. Put L_s=P^(d_s). For each selected letter define
```
U_s = binom(A_s+d−1,d−1),
V_s = U_s − binom(A_s−L_s+d−1,d−1)
```
with the second binomial zero when A_s<L_s. Then the certificate is exactly
```
[z^M] (1−z)^(-(d−t)) prod_s (U_s+V_s z/(1−z)).
```
Equivalently, compute coefficients c_j of prod_s(U_s+V_s X). The leading-pivot count is sum over j=0,...,t of c_j binom(M+d−t−1,d−t+j−1), using zero for invalid bottom indices. Only the t-factor small product and binomial evaluations are needed; the coefficient product uses O(t²) arithmetic operations apart from computing the binomials. This is still a lower bound on rank in general.

## Proof

Fix one letter's exponents off the two chosen rows and the remaining degree b. In the previous count, summing the constant cost-zero term t_s+1 over residues counts each possible row-1 exponent 0,...,b exactly once. Summing the positive-cost term z/(1−z) counts the distinct residues, which are min(L_s,b+1). When the off-row exponents also vary, the first count is simply U_s, since that chooses a full degree-A_s monomial. In the second count each residue is represented by its smallest nonnegative member, so it counts exactly the degree-A_s monomials whose row-1 exponent is less than L_s. Translating the row-1 exponent by L_s counts the excluded monomials and gives V_s. The rest of the original coefficient extraction (the unassigned distinguished rows and its dehomogenized coordinate) is unchanged. Expanding the product gives the finite sum by the binomial theorem.

## Single-letter exactness and scale

For t=1 the leading count divided by the unrestricted two-letter dimension is
```
(d−1)/(M+d−1) + (V_s/U_s) M/(M+d−1).
```
This is the full chart rank for one earlier letter: the single incidence kernel is the multiples of F with degree costs L_s and 1, by the chart argument (or by primitiveness and polynomial division on the algebraic chart). Thus the closed formula agrees with subtracting the dimension of that principal ideal. Also
```
V_s/U_s ≤ min(1, L_s(d−1)/(A_s+d−1)),
```
by counting the first L_s allowed exponents and bounding each multiplicity by the zero-exponent one. This exhibits the limitation of counting only the closest letter: for fixed rank and A_s≫P, M≫1, its relative rank can be small. It is a statement about one chart, not the combined operator.

Exact evaluations reproduce 270 and 1,740 leading pivots from the two earlier fixtures. The formula makes it possible to compare sector costs at admissible degrees without building a chart matrix. Next: combine it with the actual defect trigger and check the index-normalized total. No uniform Hecke bound or independent RH proof follows.
