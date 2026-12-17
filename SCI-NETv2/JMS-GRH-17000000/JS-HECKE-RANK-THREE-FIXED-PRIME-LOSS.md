# JShackleford CMIE: the separable triangle certificate has a fixed-prime loss

The [threshold absorption](JS-HECKE-RANK-THREE-THRESHOLD-ABSORPTION.md) showed that the upstream degree hypothesis cannot remove the extra prime restriction by implication alone. Here the current explicit certificate is shown to grow exponentially on a fixed-prime admissible family. This does not imply any growth of the actual compatible space.

Fix P=p and let N tend to infinity through multiples of four with n=P^(N/4), h=1215N² and theta=1. These parameters eventually satisfy the lower degree bound because the right side is polynomial in N whereas n grows exponentially. Write M=(q²+q+1)(HU)^(N/2)/binomial(n+2,2)^N for the current separable triangle certificate. The geometric sums and h/n→0 give
```
K/n → 1/[P(P−1)],
L/n → (P+1)/[P(P−1)],
T/n → 1/P.
```
From the exact H and U formulas, H/n²→(L/n)^2/(2P) with L/n replaced by its limit, and U/n²→(1/P)(1/2+1/(P−1)). Also (q²+q+1)^(2/N)→P^4 and binomial(n+2,2)/n²→1/2. Consequently
```
M^(2/N) → ((P+1)/(P−1))^3 > 1.
```
So the current certificate cannot reach 1+theta uniformly at fixed P merely by making rounding exact. At the admissible integer example P=5,N=400,n=5^100, equality-free integer cross-multiplication gives 10^105 < M < 10^106.

**Next mode of attack:** keep neighboring capacities coupled and compare their joint restriction to this exact per-pair loss. The displayed growth is for an upper bound that discarded information, not a counterexample to the Hecke inequality or an independent proof. No Lean replay.
