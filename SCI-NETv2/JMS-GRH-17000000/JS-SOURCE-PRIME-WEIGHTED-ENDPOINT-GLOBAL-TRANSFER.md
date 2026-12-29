# JS-SOURCE-PRIME-WEIGHTED-ENDPOINT-GLOBAL-TRANSFER

2026-12-29 05:00 ET. Follows JS-SOURCE-EXACT-ENDPOINT-PARITY-COST (4d05f745446df7ca012f18c2dffc4c7b41eb584e) and revisits JS-SOURCE-EXACT-COLENGTH-GLOBAL-BUDGET (87ce49440e9e07f581c74ec6a626583d918a2158). Conditional source-level propagation, not a completed formal replay, genuine pairing or independent proof.

Pinned leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5: Divisibility/LocalDivisibility.lean (actual marked-product witness; unchanged gauge); Size/Estimates.lean (scale bounds); Reduction/ShortAndEnough.lean (indexLe transfer); Reduction/Data/AdmissibleData.lean (m_mem, r_mem, log_logX1 and logX bounds). Let M=D.m, F0=D.f, a=D.a, x=D.x, X=x1, L=log b>=128, H=log X, R_target>=x^5, k=R_target+1-M, sqrt x<=M<=2sqrt x, x>=25,000,000, 100 log L<=log x, H^6<=L. As previously E=F0 a L^3, F=F0 a L^4. Avoid confusing F0 with the global error scale F.

## Explicit prime sum without enumeration or asymptotic PNT
Let Theta(y)=sum_{p<=y} log p. For any positive integer n, product_{n<p<=2n} p divides binom(2n,n)<=4^n. Sum the dyadic intervals up to 2^j>=y to obtain Theta(y)<3y for y>=2 since log4<1.5. This yields, by elementary partial summation (or exchanging a finite/nonnegative sum and the integral),
    sum_{p<Y} log p/p <=3(1+log Y) for Y>=2,
    M sum_{p>=M} log p/p^2 <= M integral_M^infty 2 Theta(t)/t^3 dt <=6.
As (1+log M)/sqrt M decreases for M>e and M>=10000, it is <=(1+log 10000)/100<0.11. The leading endpoint term from the previous checkpoint, split at p=M, therefore contributes
    sum_{exceptional p<X} (log p/p) * [M p/P^(2r)]
      <= 3(1+log M)/sqrt M + 6 < 6.33.
The actual e>=3 cases further reduce this bound but are not needed. This is an unconditional elementary summation of the conditional source endpoint coefficient, including all primes as a safe overcount.

## Small terms with actual scale x, not a fixed epsilon ceiling
For prior epsilon=theta0/(60 N^2 k^2), theta0<=1/x, N>=2, k>=x^5/2, so epsilon<=1/(60 x^11). For gamma=120 theta0^4/(N^7 k e^4 P^r), P^r>=M>=sqrt x, gamma<=2/x^9. All previous exact source assumptions retained.
The second endpoint term <=16/x^4, and 4 epsilon+2 gamma<=1/x^4. Thus the combined residual Fa/p multiplier is <=17/x^4, plus gamma/M<=2/x^9 per prime. Since H<=L^(1/6)<=x^(1/600)<=x, the weighted residual divided by F0a is <=(17/x^4)*3(1+H)+ (2/x^9)*3X/(F0a) <=102/x^3+6/x^9 <0.01. Here X<=a and F0>=1. The new proposed full exceptional colength charge is therefore <=7 F0a, independent of X. The prior gauge requirement remains exactly D.allowedLoss(p), not this smaller colength.

At the level prime, retain the actual existing witness M F0 b and log N_level<=30 M L, M^2<=4x. The weighted level charge is <=120 F0 a L; unchanged. The other branches have zero witness. Consequently the aggregate per-source-dimension weighted colength is
    J <= (120 L + 7) F0 a,
compared with 149 F0a L in the 00:30 checkpoint. This uses the conditional reparameterized endpoint witness; the elementary prime estimates themselves are proved above. It does not require a new averaging normalization.

## Propagation into the earlier source-derived global remainder bound
Retain shifted spread coverage #translates*n_source<=(4L+3)*d_target, as established in the earlier source-dependent argument. The index charge is I <= (4L+3)J; hence
    2I/F <=960/L^2+776/L^3+42/L^4.
Keeping all other previous source estimates S/F<=5/L, H_lower/F<=9/L, alpha>=1-1/L and discarding only the nonpositive main term,
    M R_remainder/F <= 5/L + [9/L+960/L^2+776/L^3+42/L^4]/(1-1/L).
All positive terms decrease for L>=128. At 128 the upper bound is 0.169356856759...<0.17, versus 0.183685062438... in the 00:30 exact-colength checkpoint. That is a 7.80% further reduction of this conservative intermediate source remainder; the weighted-index bound at L=128 is 19.43% smaller than 149L. The level prime remains the dominant cost. The original source already had an asymptotic theorem and a much looser absorbable error bound; this is not a new independent theorem about RH.

Validation: 1,024 exact central-binomial prime-product divisibility checks n=1..1024, 512 exact integer residual-envelope checks, 4,096 exact final rational coefficient comparisons L=128..4223, all strict improvements, no discrepancies. The analytical derivation is general; the numeric fixtures do not substitute for an independent replay.

Stop further marginal constant trimming on this branch until actual independent certificate work progresses. The missing source-independent bottleneck is still the real exceptional-prime principal-level pairing and its compatible Gram determinant, or an independent proof of the underlying TauCeti cost theorem in Depth.lean. Next inspect the exact weight/cost theorem and identify a tractable independent endpoint argument, or locate actual marked-place data from the pinned source rather than another synthetic integer grid. Genuine reconstructed benchmark 1048.26974 vs 2 unchanged. No main change.
