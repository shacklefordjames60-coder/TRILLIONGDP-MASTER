# JMS-GRH-17000000 — checkpoints 501–510
Research attribution: JShackleford. Independent RH/GRH proof unresolved; no Lean kernel run. Pinned upstream: leanprover-community/riemann-hypothesis @ 7debf309b516d638efd26ab3da8f8975bae00ac5.

501–503: Retain the explicit denominator sum from FitTwistsExist.lean, lines 120–270. Put t=log b, U=fa*t^3, L=fa*t^4, h=r^8, a=xb. With log M<=22t, log((2b)!)<=3bt, 20h^6<=b and log(b+5h^3)<=2t, the crystalline defect bracket is <=26bt. Thus its weighted sum is <=104000000*f*m*b*t/k. The remaining four terms are <=2x^4000 using log G<=x^999 from the twist-error estimate, T=5r and r<=23x^5. Use D=min(U/(mk),104000000*f*m*b*t/k+2*x^4000); transport this budget through regular-family, comparison-compression and main-pair height statements. This is a source-level refinement, not an independent construction of the Selmer representations.

504: For s=log x1, factorial divisibility yields sum_{p<x1} log(p)/p<=2s. If p=jm±1, m/p<=2/j, hence the special-residue weighted sum is <=4s(1+s). Include level cost <=240fa*t to obtain S=sum allowedLoss(p)*log p<=min(U,fa*(8t^(7/3)+12t^(13/6)+240t)), using s^6<=t. Retain the original gainExponent and gauge bounds. The upper error A=x^99+2U+2S+2b satisfies A/L<=min(4/t,2/t+16/t^(5/3)+24/t^(11/6)+480/t^3)+3/t^104.

505: The lower error H=m*(r+2k)*D+3fm^2bt^2+2fm^2b+6mkx^34+2mkx1+10m^2x1+b. Since r/k<=2 and m^2<=4x, the refined denominator contribution is <=1664000000*fa*t+b (260*x^4006<=b). Use the previous polynomial charge bound. H/L<=min(3/t+12/t^2+9/t^4+2/t^104,12/t^2+1664000000/t^3+8/t^4+3/t^104).

506,508–509: Retain checkpoint 420 index I and checkpoint 500 coverage/completion comparison. For u=t^(-1/6)<=1/2, q=693147181/10^9, I<=5(2+q*u^6)(416*u^2418+(15/3840)*u^17)/(1-u^384). With A and H normalized, mR/L<=A/L+(H/L+2I+u^624)/(1-4u^96). Positive components and their minima are monotone in u. Exact rational cap at u=1/2 is <0.110231. The explicit expression has asymptotic form 2/t+16/t^(5/3)+O(t^(-11/6)); this describes the upper allowance, not the actual remainder. No zero exclusion or independent proof.

507: Prior manifest passed. Weight-276 prime-2 multiplier-ring enlargement defect dimension 18, cumulative index 2^446, discriminant valuation 1123, stage 33. 83 assertions passed; local maximality unresolved.

510: Exact verifier 16562 assertions per run, two byte-identical runs; saturation 83 once; total 16645. ZIP and SHA256 manifest verified locally. Finite models are synthetic; not actual automorphic proof verification. Full binary archive not uploaded. Lean and Lake unavailable.
