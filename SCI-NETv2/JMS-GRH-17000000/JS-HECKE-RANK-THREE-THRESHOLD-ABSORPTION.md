# JShackleford CMIE: absorbing the rank-three defect threshold into the upstream degree condition

The extra condition in [the even-length triangular bound](JS-HECKE-RANK-THREE-EVEN-N-THETA.md) can be weakened from P≥100N(h+4)/theta to P≥500N/theta on the upstream degree range. The original hypotheses do not imply this weaker large-P condition; an explicit admissible small-P example is given below.

In that argument, the estimates for K and L, and hence all later estimates, use h only through h P²/n. They remain valid with δ=h P²/n+4/P in place of (h+4)/P, as long as δ≤theta/(100N): K uses P²K/n≤1+hP²/n+2/P, and L uses PL/n≤1+hP²/n+3/P+2/P². Every later use of δ also only needs δ≥4/P. See the [residue-module comparison](JS-HECKE-RANK-THREE-RESIDUE-MODULE-BRIDGE.md) for the range and scope of that model.

The [upstream size condition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L464-L498) is n≥(3N log(q)/theta)^5 P³ for k=3,r=1. Write P=p^f and h=1215 f N². Since log(q)=f N log(p)≥(2/3) f N, it implies
```
h P²/n ≤ 1215 theta^5/(32 f^4 N^8 P) ≤ 1/P
```
for N≥12. Therefore δ≤5/P, so P≥500N/theta suffices with the same proof. The parameter restriction no longer scales with h.

It cannot be deduced only from admissibility. Take f=1, P=5, N=400, theta=1, n=5^100. Then n⁴=q, and log(q)<800. The exact inequality (3·400·800)^5·5³<5^100 verifies the lower degree requirement, but P<500N. This example refutes the proposed implication, not the target Hecke inequality.

**Next mode of attack:** strengthen the triangular count for small P without inflating its geometric constants; use constraints from neighboring edges together rather than assuming the degree hypothesis removes the small-prime regime. No Lean replay or independent RH proof.
