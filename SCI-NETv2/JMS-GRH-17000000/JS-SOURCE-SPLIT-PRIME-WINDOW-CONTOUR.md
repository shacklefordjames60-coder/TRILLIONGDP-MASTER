# JS-SOURCE-SPLIT-PRIME-WINDOW-CONTOUR (2026-12-26 20:00 ET)

Source-dependent proposal, not a Lean replay or completed independent proof. Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. Previous checkpoint 30e934125477497dad44e7a7056015914cf94418 separated geometric and modulus exponents. This checkpoint studies actual prime-window existence in Lib/Analytic/Primes.lean.

## Decoupled contour estimate
The final theorem exists_prime_modEq_one_log_mem uses one A for both q=M^k<=W^A and W<=U<=W^A. With X=sqrt(W), the near-one zero-free and log-derivative input is eventually_norm_logDeriv_entireL_le_near_one (2A). But that input only uses q<=X^(2A). The upper endpoint U enters the separate maximum-modulus contradiction 3*U*phi(q)*exp(2)<exp(X/4); thus separate A_q and A_U suffice:
q <= W^A_q, U <= W^A_U;
3 exp(2) X^(2(A_q+A_U)) < exp(X/4).
For fixed M, A_q and A_U, the same asymptotic dominance holds. In the source proof select the near-one estimate with 2*A_q, the exponential/power comparison with 2*(A_q+A_U), and replace the two uses of the shared A by the corresponding bounds. The rest of the contour argument uses X^2<=U, not its upper exponent. No claim of a newly proven zero-free region.

## Actual ranks sharpen q; direct bound on U
Use m<=2 sqrt(x) and 2^s=m^22. From log 2 > 11/16 (e.g. log 2 = 2*sum_{j>=0}(1/3)^(2j+1)/(2j+1) > 56/81 > 11/16),
s<=16 y+22, y=log x. Consequently 2(s+6)<=32y+56<=33y for y>=100.
log(q₂²)<=33y log(Q), Q=q₀d.
With log Q<19 (exact certificate in JS-SOURCE-LOGARITHMIC-MODULUS-SCALE.md), eta=1/200, W=exp(y/1200), the chosen ranks allow A_q=752401, instead of the earlier 1,482,001 from the looser all-s bound. This is for the selected s, not every s<=32y.
From U<=24mL, L<=W^6+1 and m<=2sqrt(x), U<=96 sqrt(x) W^6. For W>=96 and eta=1/200, sqrt(x)=W^600, so U<=W^607. A_U=607, independent of d. All other lower bound conditions and the same prime/norm construction remain.

Combined contour power exponent is 2(A_q+A_U)=1,506,016 versus 5,928,032 for the prior shared A=1,482,008. A near-one parameter 2A_q=1,504,802 is smaller too. These are sufficient symbolic exponents, not a runtime measurement.

## Conservative scalar checks
For eta=1/200, let y=2400 t, X=exp(t)>2^t. The contour inequality follows from 2^t>4*(2t(A_q+A_U)+4), since log 3+2<4. At positive integer t:
- old-shared, A_q+A_U=2964016, sufficient t=30, y=72000: 1073741824>711363856.
- split-only, A_q+A_U=1482608, sufficient t=29, y=69600: 536870912>343965072.
- rank-tightened-split, A_q+A_U=753008, sufficient t=28, y=67200: 268435456>168673808.
1769 exact integer regression checks: 1001 rank-scale comparisons and 768 contour dominance comparisons. This checks only the scalar dominance condition, NOT the eventual zero-free or prime-window thresholds; those may be much larger. M=Q still varies with the auxiliary prime; the source theorem's fixed-M onset is nonuniform and no numerical near-one certificate was obtained.

## Remaining work
This reduces construction padding but does not provide primes p0,p1,N, integrality or weighted Hecke entries. The source zero-density subfamily route permits d-dependent onset, but an actual independently certified family is still missing. Independent reconstructed benchmark 1048.26974 vs 2. Next examine the precise role of the fixed-base quadratic-character lower bound in Primes.lean and whether its required data are finite and certifiable for a chosen d; don't assume it establishes a uniform family or an independent proof.
