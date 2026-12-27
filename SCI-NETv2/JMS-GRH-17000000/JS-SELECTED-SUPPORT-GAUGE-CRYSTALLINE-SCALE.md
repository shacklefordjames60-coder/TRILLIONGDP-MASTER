# JShackleford / Miles — selected-support level gauge and crystalline scale separation
2026-12-27 06:00 ET. Source-dependent symbolic refinement; no genuine Hecke matrix, fresh Lean replay, or independent RH proof.

Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: ValuationAtLevel.lean (selected character weights and direct-chain Fourier costs), CrystallineCocycles.lean 598–647 (prime branches). Predecessors: a613f2c4ce0fa80fd300c0b5d076ce5c7b3a1cc9 (gauge-only estimate), 6cf97a76e7b6f11431edbac11e67ee7385d3dd99 (crystalline split), ea9682e174daf2b5c0ae2b9f798d00690e3a8c37 (minimal support).

## Level gauge with the reselected b-place set
Let W=sum of place weights and B=log b. The 17:30 gauge-only argument has
 G_N=(m/2)(W+f*x^42)+2f sum_{j<m} n_(j+1)n_j.
For the reselected admissible witness from 05:30, W<=fb*(1.001/(3840B)+1/x). Retaining the earlier polynomial comparisons and m²<=4x, log N<=30mB yields
 E_level<=faB*(60*1.001/(3840B)+240/x)
         <=0.015641fa
at x>=B^100, B>=10^12. Previously the estimate was <=0.015626faB **including** the small-prime term. Keep the earlier certified source-derived small-prime gauge <=70fa B^(1/3) unchanged. Therefore two times the gauge allowance divided by faB² is at most
 140/B^(5/3)+0.031282/B²,
rather than the coarse 0.031252/B. This is not a colength claim; keep the separate index witness and normalization interface.

## Tighten the actual scale in the crystalline split
The prior 16:30 branch (a) and (b) normalized per-rank cost upper estimates are 4000*(288j+3)*v/(ku) and 80000*v/(ku) for m=2^j. It used j>=100 and rounded both to (1/1000)*(m/k)*v/u. But actual m>=sqrt(x)>=B^50>=10^600>2^200. At j=200 both 4000*(288j+3)*10^40<=2^j and 80000*10^40<=2^j, and they persist for all j>=200 by comparing linear and doubling growth. Thus replace the coefficient 1/1000 by 10^-40. The earlier total crystalline sum and m²<=4x then give a cheap-branch aggregate <=48*10^-40 faB.

For branch (c), keep the earlier exact restriction Y/h³<p<=Y, Y=2b, h=r^8, v=floor(Y/p). Rather than dyadic padding use partial summation with theta(t)<=3t:
 sum_{y<p<=Y} log p/p = theta(Y)/Y-theta(y)/y+integral_y^Y theta(t)/t² dt <=3+3 log(Y/y).
With y=Y/h³, h<=3^8*x^40<=x^41 (x>=10^28), this gives
 sum_branch(c) v log p <= 6b*(1+123 log x) <=744 bB/10^12
by log x<=B/10^12 and B>=10^12. Keep branch coefficient 67(m/k)*v/u and earlier 4f accumulation factor. After multiplying by mk and using m²<=4x, branch (c) contributes <=1072*744/10^12 faB = 797568/10^12 faB.

The old tame polynomial is 2454696218304000*f*x^91*B, divided by faB <=2454696218304000*x^90/b<=1/x (b>=x^5000), hence <=10^-12. Other earlier terms <=fa contribute <=10^-12 after normalization. Total H<=8*10^-7 faB/(mk), since
 48*10^-40+797568/10^12+2*10^-12 <8*10^-7.
With r/k<=1.01, m(r+k)H<=1.61*10^-6 faB, replacing 0.101faB. Preserve source tame and crystalline witness reconstruction; prior arbitrary witnesses are not automatically improved.

## Conditional budget
From 05:30, the lead coefficient 0.140593=0.101+0.031252+0.008341 (crystalline, twice gauge, short/chain). Remove the first two old terms, insert the new ones above and keep short/chain, exceptional index A=21/100000000, constant term and 0.72fa from the sparse selection. The new normalized conditional envelope:
  [(0.008341+0.00000161+(64/15)*A)/B +140/B^(5/3)+(16.72+0.031282+26*A)/B²]/(1-4/B²)
  <=8.345e-15,
B>=10^12. Exact endpoint 8.344906016751287e-15, thereafter monotonic. Former cap 1.406e-13; about 94.06% tighter. This is a source-dependent theoretical envelope under the prior refined interfaces, not a numerical bound for the genuine independent certificate.

629 exact rational/integer checks: 602 scale-branch comparisons on j=200..500, three additional scale checks, two H/crystalline cap checks, and 22 gauge/envelope comparisons over cube roots of B=10^4..10^14. Symbolic estimates apply over the stated range. The independent benchmark remains 1048.26974 vs target 2; actual principal-level weighted matrix and independent proof still missing. Reuse: separate support-dependent and polynomially negligible terms and use partial summation rather than uniform dyadic padding. Next: the remaining 0.008341 short/chain coefficient dominates; audit whether its a-place term can be tightened from the actual source expression, not by falsely replacing a-places by the sparse b-place set.
