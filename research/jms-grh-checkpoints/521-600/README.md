# JMS-GRH-17000000 — checkpoints 521–600
Research attribution: JShackleford. Conditional source-derived refinements; independent RH/GRH proof unresolved. Pinned upstream leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5 and TauCetiProject/TauCeti 8da081f38942c3b2b4930ac863f772106d6ef9d8.

521–530: Retain the explicit row budget 78*f*m*b*log b from TauCeti Row/Sizes.lean, blob 11ebda57ae00e413b903e9ab74f9cf9e556612c8. With t=log b, s=log x1, L=fa*t^4, a=xb, m<=2sqrt(x), x>=t^100, its normalized cost is <=156/t^53 rather than 1/(2t). The row caps and automorphic construction are unchanged.

531–540: For C>=0 and r<=min(B,q+h), the jet cost F(r)=log(r!)+r*C is <=F(q)+h*(log B+C), by the factorial quotient and monotonicity. The diagram slack sum is <=u+n*v. Exact integer finite models exponentiate the inequality at C=log(c).

541–550: For p=jm+-1, m>=10000 gives m/p<=c/j, c=2001/2000. Set K=floor((x1+1)/m), A=log(m+1)>=2. Integrate the decreasing function (A+log y)/y: its sum through K is <=(A+log K)^2/2. Both residue classes cost <=c*(s+2/m)^2<=1.001*s^2. Including ordinary primes and level term gives S<=fa*(t^2*(2.002*s^2+2*s+4)+193*t). With s^6<=t and retained row cost, normalized upper budget A3=4.004/t^(5/3)+4/t^(11/6)+8/t^2+420/t^3+1/t^(23/6)+156/t^53+3/t^104.

551–560: Optional external classical Brun–Titchmarsh theorem (https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem) gives for power-of-two m a two-class count <=8y/(m log(y/m)). At most three candidates p<=2m contribute <=6s. Partial summation from 2m gives <=8s/(s-log m)+8s+8 log m*log(s/log2). With log m<=s/1000 this yields total <=(30+0.008 log(2s))*s. Alternative upper A4=(124+0.032 log(2*t^(1/6)))/t^(11/6)+8/t^2+420/t^3+1/t^(23/6)+156/t^53+3/t^104. External theorem not independently proved or kernel-ported; finite samples do not certify it.

561–570: H=min(3/t+12/t^2+9/t^4+2/t^104,12/t^2+1600000000/t^3+8/t^4+3/t^104). For u=t^(-1/6), I=5(2+0.693147181*u^6)(416*u^2418+(15/3840)*u^17)/(1-u^384). Completion gives mR/L<=A+(H+2I+u^624)/(1-4u^96), with A the minimum of old and new upper budgets. Monotonic rational evaluation at u=1/2 gives elementary uniform cap 0.059224522. Elementary normalized order O(t^(-5/3)); BT route O(t^(-11/6) log t). Unnormalized orders O(fa*t^(7/3)) and O(fa*t^(13/6)*log t). Actual source hierarchy log t>=100*constantBound>=6400; t=64 samples are envelope evaluations, not admissible instances.

571–580: Prior manifest verified. Four weight-276 p=2 saturation stages: 35 defect 18, index 2^480, valuation 1055; 36 defect 16, index 2^496, valuation 1023; 37 defect 6, index 2^502, valuation 1011; 38 defect 6, index 2^508, valuation 999. 83 assertions each, 332 total. Not locally maximal. Separate illustrative Hecke order computation.

581–590: Actual crystalline representations, simultaneous twists, Stickelberger systems, and genuine automorphic arithmetic bounds remain independently unresolved. Preserve all original valuation and twist quantifiers. A normalized limit zero does not imply a vanishing remainder.

591–600: Exact verifier passed 40877 assertions in each of two byte-identical runs; saturation 332 checks once, total 41209. ZIP and SHA256 manifest verified locally. Replay script packaged but not rerun as a whole. No Lean or Lake, no upstream modification, no kernel certification or new zero exclusions. Full binary archive not uploaded.
