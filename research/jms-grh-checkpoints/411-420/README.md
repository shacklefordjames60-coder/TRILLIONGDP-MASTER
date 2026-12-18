# JMS-GRH-17000000 — checkpoints 411–420
Research tracking attribution: JShackleford. Independent RH/GRH proof: UNRESOLVED. Reference-derived conditional refinement, not kernel certified. Upstream: leanprover-community/riemann-hypothesis @ 7debf309b516d638efd26ab3da8f8975bae00ac5.

411–413: ColengthAtLevel.lean lines 68, 237, 262 retain e = sumDegreeOf(last)*(m/2+1), with k*sumDegreeOf(last) <= d_X*f*a. Magnitudes.lean line 558 gives k >= exp(-2)*x^5 > x^5/8. With m>=10000, m^2<=4x, log N<=24mt+sqrt(t), t=log b>=64, (m/2+1)*(24mt+sqrt(t))<=13m^2*t. Thus weighted level colength per source dimension <=416fa*t/x^4 <=416fa*t^(-399) since x>=t^100. Preserve original level operator, normalization and valuation loss.

414: Previous full-mark cost and factorial prime-harmonic bound give exceptional contribution <=fa*(15/3840)*t^(1/6). Total C<=fa*(416*t^(-399)+(15/3840)*t^(1/6)).

415–416: TwistingTheorem.lean line 312 constructs a common coefficient ring using eventual crystalline Selmer data and frequently large residue fields. c=(4f+3)r*v_l(chosenGroupOrder), beta<=c, beta+1<c+2, threshold 2r(c+2)e+1 where e=v_O(l). LValueSystems.lean line 443 gives the conditional ratio bound 4*v_l(w.q-1)+c' from group-ring evaluation bounded by beta+c'. Actual crystalline data and Stickelberger-system construction not independently reproduced. Numerical margin checks only.

417: Previous manifest verified. One new weight-276 prime-2 multiplier-ring stage: relative index 2^10, cumulative index 2^374, discriminant valuation 1267, stage 28. 83 assertions passed. Local maximality unresolved.

418–419: With L=fa*t^4, B/L<=5(2+q/t)*(416*t^(-403)+(15/3840)*t^(-17/6))/(1-b^-8), q=693147181/10^9. Using the original explicit completion theorem, b/L<=t^-104, coverage n/d>=1-4/b^2, and mainAmount>=0, the normalized coefficient is bounded by 1+(1+2B/L+2t^-104)/(1-4b^-2). Rational monotone certificate u=t^(-1/6)<=1/2, b^-2<=u^96 gives mR/L<=2+0.079*t^(-17/6) and <=2.000000600 for t>=64. Actual reference hypotheses remain necessary; no new zero exclusions or independent proof.

420: verify.py passed 11335 exact assertions on two byte-identical runs; resume_prime2.py passed 83 once; total 11418. 1500 level arithmetic models, 120 symmetric degree models, 750 preimage index comparisons (160 strict savings), 1000 torsion-margin models, 80 rational coefficient samples. Run python verify.py and python resume_prime2.py with Python 3 and SymPy. No Lean/Lake executable available. Binary ZIP not uploaded remotely.
