# JShackleford CMIE: a one-variable majorant for the contraction-layer sum

For a fixed outside-degree sector, use the [sectorwise incidence bound](JS-HECKE-RANK-THREE-SECOND-INCIDENCE-SECTOR-SUM.md) with the degree guard satisfied on every edge. Write E=sum e_l, D0=sum D_l at zero depth, A=sum M_j(0)/w and
```
C = −P − 1/P + 1/P³ + ... + 1/P^17 .
```
The same ten signed slopes occur once per depth coordinate when summing the ten margins: the two endpoint slopes are negative. Thus sum M_j(e)/w=A+C E. Since d_j=max(0,ceil(M_j/w)), their sum is at least max(0,A+C E).

A depth tuple with a negative R_l makes no contribution. For every other tuple, its ten factors R_l+1 are positive and their sum is at most
```
U(E) = D0 + 10 − 2P E − (P²+1) max(0,A+C E).
```
This follows by summing R_l=D_l−P²d_l−d_{l−2}. By AM–GM all tuples, including those with a zero contribution, are bounded above by (max(0,U(E))/10)^10. Using only the total depth loses some cancellation; this may overestimate the true sum.

For depths in intervals [L_l,H_l], the multiplicity at E is exactly
```
sum_{S subset of odd slots} (−1)^|S|
  binom(E−sum L_l−sum_{l in S}(H_l−L_l+1)+9, 9),
```
where a binomial with upper argument below 9 is zero. This is the coefficient of a product of ten truncated geometric series, by inclusion–exclusion. Multiply by the upper bound above and sum in E. For each of the 1,024 inclusion–exclusion terms, split at its activation threshold and the breakpoints of the clipped affine factors. Each resulting integer interval is a sum of a polynomial of degree at most 19. This can be evaluated using finite differences and binomial summation without looping over individual depths or enumerating carry cells. The multiplicity formula matched 440 exact enumerated coefficients in five-dimensional regression fixtures; this checks multiplicities, not the target inequality.

**Next mode of attack:** compare this explicit majorant to the exact target, and test where the AM–GM step costs too much. No target comparison is claimed here. The full Hecke bound and independent RH proof remain open.
