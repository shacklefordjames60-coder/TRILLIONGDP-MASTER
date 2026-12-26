# Replace the exceptional-prime harmonic estimate with a factorial bound — 2026-12-26 15:30 ET

Status: conditional symbolic refinement, not a new Lean replay or independent RH proof. Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; extends 13a8d1febb82dc1602cbe3ca7bffa317383599f8.

LocalDivisibility.lean L449–462 isolates exceptional small nonsplit primes p<x1 in the index. Earlier source-derived product estimate C_p<=7fa/p (distinct from gauge) was aggregated using log(x1)*(1+log(x1))<=2B^(1/3). No need to enumerate exceptional primes or invoke an asymptotic prime-number theorem. Here B=log b.

For integer n>=2 let theta(n)=sum_{p<=n} log p. In the dyadic interval 2^(j-1)<p<=2^j, each such prime divides binomial(2^j,2^(j-1)); their product divides it since primes are distinct. The binomial coefficient is at most 2^(2^j). Summing these dyadic inequalities up to J=ceil(log_2 n) gives
  theta(n)<2^(J+1) log 2 <=4n log 2 <3n.
The last inequality uses log 2<3/4, since 1+3/4+(3/4)^2/2+(3/4)^3/6>2. Also floor(n/p)>=n/p-1, and v_p(n!)>=floor(n/p). Consequently
  n*sum_{p<=n}(log p)/p <= log(n!)+theta(n) <= n log n+3n.
For n=floor x1 this bounds any exceptional subset with p<x1 by log x1+3. Sizes.lean L57–60 gives (log x1)^6<=B, so the entire per-source-dimension exceptional colength budget is <=7fa(B^(1/6)+3). The level term and gauge estimates remain separate and unchanged. The previous uniform 14faB^(1/3) estimate was significantly padded, not a measured loss. This first-principles finite prime bound avoids additional analytic assumptions.

Combine with the earlier centered translate count (32B/15+13)D_T. The exceptional index term after doubling and dividing by faB^2 is at most
  (448/15)/B^(5/6) + (448/5)/B + 182/B^(11/6) +546/B^2.
Retain the earlier conditional height, level and rank slack estimates from 13a8d1febb82dc1602cbe3ca7bffa317383599f8. The revised conditional remainder bound is
  [(48223+448/5)/B + (448/15)/B^(5/6) +182/B^(11/6)+562/B^2]/(1-4/B^2)
  <=0.0000000513
for B>=10^12 (sixth root 100), by monotonicity and exact rational cross multiplication at the left endpoint. Previous 0.000000646 -> 0.0000000513, 92.06% smaller. This is a conditional source normalization, not the separate reconstructed benchmark of 1048.26974 versus target 2.

Validation: 97,155 exact integer checks on dyadic prime-product divisibility, binomial upper bounds, floor multiplicities, factorial divisibility for n=2..1024, and one rational endpoint. Arithmetic lemma is symbolic for every n; the fixtures are not genuine exceptional-prime operator data. No new Lean proof, actual principal-level weighted Hecke matrix or independent RH proof. Next: dominant conditional cost is now the remaining linear height term; evaluate that from the actual source parameters or formally check dependency chain rather than refining the exceptional prime count without new evidence. Reusable exact technique: summing p-adic index budgets without enumerating large prime ranges or appealing to asymptotics.