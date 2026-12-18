# JMS-GRH-17000000 — checkpoints 401–410
Research tracking attribution: JShackleford. Independent RH/GRH proof: UNRESOLVED. Reference-derived conditional refinement, not kernel-certified. Upstream commit 7debf309b516d638efd26ab3da8f8975bae00ac5.

401–402: Full-mark symmetry: multiplication by the odd Frobenius power preserves a-places and exchanges conjugate induced primes (MarkedPrimes.lean lines 199–220). Thus each full mark meets half the a-places. With h=phi(q0), f=h*#aPlaces (PrimeSums.lean line 93), sum A_l=fa/(2h), mark cardinality <= f/(2h). Retained repeated-product cost <= 7fa/(hp)+1/(2mh), exactly the previous coarse allowance divided by 2h. Since 18480 divides q0, h>=3840. This is a bound refinement, not a measured loss.

403–404: LevelAndTwists.lean lines 229–245 gives log N<=24mt+sqrt(t), t=log b; m>=10000, m^2<=4x, a=xb imply level cost <=fa(96t+sqrt(t)/2500). Factorial divisibility and floor(n/p)>=n/(2p) imply sum_{p<=n} log(p)/p<=2log n. With x1<=a and (log x1)^6<=t, total source cost C<=fa(96t+sqrt(t)/2500+(15/3840)t^(1/6)). The original valuation allowance, normalizing factors and twist quantifiers are unchanged.

405–406: Source port remains uncompiled; see LEAN_PORT.md. TwistingTheorem.lean at line 472 uses exists_selmerData_isTorsionLevel, exists_stickelbergerSystem_ellVal_ratio_le, exists_anticyclotomic_twist and exists_mFoldTwist_of_isSmallTwist. These inputs have not been independently reconstructed. No Lean or Lake executable available.

407: Prior checkpoint manifest verified. One weight-276 p=2 multiplier-ring stage executed, relative index 2^8, cumulative 2^364, discriminant valuation 1287, stage 27. 83 assertions passed. Local maximality unresolved.

408–409: With L=fa*t^4 and unchanged reference translate bound, B/L<=5(2+q/t)(96/t^2+1/(2500*t^(5/2))+(15/3840)/t^(17/6))/(1-b^-8), q=0.693147181. LongForms.lean line 142 bounds normalized completion cost by b; x>=t^100 gives b/L<=t^-104. For t>=64, use u=t^(-1/6)<=1/2, b^-2<=u^96. The monotone rational certificate in verify.py proves mR/L<=2+1931/t^2 and <=2.471290. Asymptotic coefficient remains 2. All comparisons conditional on the actual reference arithmetic and automorphic hypotheses; no new zero exclusions.

410: verify.py passed 30375 exact assertions in each of two byte-identical executions, plus 83 saturation assertions (once), total 30458. Finite models: 1500 full marks, 1000 level budgets, 400 factorial certificates, 500 rational coefficient samples, 1000 completion comparisons. The factorial floor checks number 17470. Reproduce with Python 3 and SymPy: python verify.py; python resume_prime2.py. Full ZIP available separately; remote binary upload not established.
