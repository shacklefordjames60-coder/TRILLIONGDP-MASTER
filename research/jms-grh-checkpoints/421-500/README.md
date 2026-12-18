# JMS-GRH-17000000 — checkpoints 421–500
Research tracking attribution: JShackleford. Independent RH/GRH proof: UNRESOLVED. Reference-derived conditional refinement; no kernel certification. Upstream commit 7debf309b516d638efd26ab3da8f8975bae00ac5, leanprover-community/riemann-hypothesis.

421–430: ShortAndEnough.lean lines 192–225 retain A=x^99+4U+2b, U=fa*t^3, t=log b, L=fa*t^4. Under upstream scales x^99<=b and x>=t^100, A/L<=4/t+3/t^104.

431–440: LiftVolumeHeight.lean lines 776–856 and TwistedValueHeights.lean mainPairHeightBound retain single-lift signed height per target dimension 3*f*m*b*t^2+r*D+10*m*x1+k*(2*D+2*(f*m*b/k+3*x^34)+2*x1-directionAmount), D=U/(mk). LongForms.lean line 216 supplies chain scalar cost b. Sum over m yields lower error H=(2+r/k)*U+3*f*m^2*b*t^2+2*f*m^2*b+6*m*k*x^34+2*m*k*x1+10*m^2*x1+b, retaining the negative main amount.

441–450: Magnitudes.lean lines 550–568: r=k+m-1; x^5/8<=k<=21*x^5. m^2<=4x implies m/k<=16/x^4 <=t^-3 for t>=64 and x>=t^100. The three polynomial cross charges total <=376*x1^2<=b since x1>=x^1000>=2, x1^100<=b. Thus H<=3U+12fa*t^2+9fa+2b. FitTwistsExist.lean line 247 also gives the explicit pre-absorption denominator sum, a candidate for further improvement, not used here.

451–460: Actual Selmer and regular-twist inputs remain independently unresolved. TwistingTheorem.lean, FitTwistsExist.lean, LiftVolumeHeight.lean identify the simultaneous twist, denominator and comparison dependencies. No new arithmetic Galois representation construction is claimed.

461–470: Retain checkpoint 420 index bound I=B/L<=5(2+q/t)(416*t^-403+(15/3840)*t^-17/6)/(1-b^-8), q=693147181/10^9. Coverage eta>=1-4/b^2, M>=0, normalized completion<=b/L. The signed comparison d(M-H)<=n(M-mR+A)+2dB+(d-n)Q gives mR/L<=A/L+(H/L+2I+b/L)/(1-4/b^2).

471–480: Baseline manifest verified. Four exact weight-276 prime-2 multiplier-ring stages completed, defect dimensions 14,11,14,15. Cumulative index 2^428, residual discriminant valuation 1159, stage 32. 257 assertions. No maximality certificate.

481–490: For t>=64 set u=t^-1/6<=1/2. Since log t<=t/8, b^-2<=t^-16=u^96. Use b^-8<=u^384 and b/L<=u^624. The rational upper bound C(u) is increasing in u on (0,1/2]. At u=1/2 C=0.112305823215969 (decimal approximation), strictly less than 0.112306. The exact scaled remainder (C-7u^6-12u^12)/u^17 is increasing and <0.15 at u=1/2. Hence mR/L<=7/t+12/t^2+0.15/t^(17/6). Asymptotic normalized upper allowance tends to zero, but unnormalized mR bound is still positive, of order fa*t^3. No independent proof or new zero exclusions.

491–500: verify.py passed 15784 assertions in each of two byte-identical runs; 257 saturation assertions once; total 16041. Models are synthetic, not actual automorphic data. No Lean/Lake executable. Reproduce with Python 3 and SymPy: python verify.py; python resume_prime2.py. The source-port plan is not kernel checked. The 80 objectives are grouped research blocks, not 80 independently proved theorems.
