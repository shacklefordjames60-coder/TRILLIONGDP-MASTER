# JMS-GRH-17000000 — checkpoints 511–520
Research attribution: JShackleford. Conditional source-derived refinements; independent RH/GRH proof unresolved. Pinned upstream leanprover-community/riemann-hypothesis commit 7debf309b516d638efd26ab3da8f8975bae00ac5.

511: t=log b, s=log x1, U=fa*t^3, L=fa*t^4. Factorial divisibility and Chebyshev theta(n)<=n log4 give sum log(p)/p<=log n+log4. For p=jm±1, m>=10000 gives m/p<=2001/(2000j). The two-class sum is <=2.001s(1+s). Level normalization <=193fa*t. Thus S<=min(U,fa*(t^2*(4.002s^2+6.002s+4)+193t)). Original gainExponent and gauges unchanged.

512: h=r^8, log M<=22t, log((2b)!)<=2bt+2b, 20h^6*t<=b from the scale hierarchy. The crystalline bracket is <=24bt+3b<=25bt, and the weighted defect bound is <=100000000*f*m*b*t/k. Retain the remaining denominator bound 2x^4000.

513: ShortColumns.lean lines 840–872 supplies E_source=f log4+6f(k+a)log(6q1*d*(fk)^2). Magnitudes.lean gives q0,d<=C, 100C<=log t, towerDeg<=x^11*t^(1/5), f<=exp(C)*x^11*t^(1/5). With x>=t^100, q1*d,f<=x^12, k<=21x^5<=x^10 and k<=a, E_source<=710fa log x<=fa*s, since x1>=x^1000. Thus E_source/L<=t^(-23/6).

514: ArchimedeanSize.lean lines 382–415 retains raw chain overhead x^70+f*m*h*log N+2(m*x^30+x^60+m*x^50)+32fa*t. Since m<=x, polynomial terms <=7x^70<=b; log N<=25mt, m^2<=4x, and 100h<=b, total overhead <=34fa*t. Keep the existing row slack U/2.

515–519: Refined upper A2/L<=1/(2t)+8.004/t^(5/3)+12.004/t^(11/6)+8/t^2+420/t^3+1/t^(23/6)+3/t^104. Lower H2/L<=12/t^2+1600000000/t^3+8/t^4+3/t^104. Use minima with earlier valid budgets. For u=t^(-1/6), index I=5(2+0.693147181*u^6)(416*u^2418+(15/3840)*u^17)/(1-u^384). Combine via A+(H+2I+u^624)/(1-4u^96). Monotonicity and exact rational evaluation at u=1/2 certify cap 0.074851475. Explicit upper allowance 1/(2t)+8.004/t^(5/3)+O(t^(-11/6)); not an equality for actual remainder. The row allowance is the remaining leading term. Crystalline representations, simultaneous twists and Stickelberger systems remain independently unresolved.

517: Prior manifest verified. One weight-276 p=2 enlargement, radical dimension 20, defect dimension 16, cumulative index 2^462, residual valuation 1091, stage 34. 83 checks passed. Not locally maximal; separate illustrative Hecke calculation.

520: 31458 exact arithmetic assertions per run, two byte-identical runs; plus 83 saturation assertions once = 31541. SHA256 manifest and 11-file ZIP verified. No Lean/Lake, no upstream source modification or new zero exclusions. Complete binary archive not uploaded.
