# JS-SOURCE-EXPLICIT-PRIME-WINDOW-ONSET (2026-12-26 21:00 ET)

Status: source-dependent explicit scalar certificate for a fixed base and chosen window exponents. No fresh Lean replay, actual prime generation, or independent RH proof. Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; Lib/Analytic/Primes.lean and Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean. Previous fixed-base h_near certificate f2a9920d642d133bde979db9a2b0e846b9152624 (uses classical quadratic class number formula); previous split contour b3f7bd782e278fa13b573e6d62d322b84803edde.

## Better choice of the analytic scale
Let Q=170736720, A_q=752401, A_U=607, W=X², t=log X. For q=Q^k<=W^A_q, the pinned zero-free input requires l>=10^10, q<=exp l, the real-character lower bound h_near (already supplied for this Q at every l>=10^10), and 2*l^25<=X. The source's specific choice l=(2A_q+1)*t is not required by norm_logDeriv_entireL_le. It would only meet l>=10^10 for t>=6646 if restricted to integer t. Instead choose
l=max(10^10, 2*A_q*t).
This directly ensures q<=exp l, without coupling the lower bound on l to t. For t=577, l=10^10. The exact rational inequality
(1359/500)^577 > 2*(10^10)^25
holds by integer exponent comparison. The positive Taylor sum for exp(1) through degree six equals 1957/720>1359/500, hence X=exp(t)>2*l^25 at t=577. For real t>=577, t-25log l is strictly increasing, piecewise derivative 1 or 1-25/t>0, so the same bound persists.

## Close the other contour scalar premises
For the non-prime von Mangoldt majorant in Primes.lean, C=sum_{p prime} sum_{j>=2} log p / p^(3j/4).
Since 2^(-3/4)<2/3 and log n<=4 n^(1/4), summing the geometric series and comparing the integer tail with an integral gives
C <=3*sum_{n>=2} log n/n^(3/2) <=12*sum_{n>=2} n^(-5/4) <=48.
Thus X>=200 and X>=C hold at t>=577. Also for W<=U<=W^A_U,
log(3*U*phi(q))+2 <=4+2(A_q+A_U)t.
At t=577, the stronger rational check 2^577>4*(4+2(A_q+A_U)*577) proves X/4 exceeds the right-hand logarithmic bound. The difference between exp(t)/4 and the linear bound increases thereafter. With the previously established fixed-Q h_near, these discharge the scalar inputs to the source's split contour proof and yield the same existential prime-window conclusion for t>=577 (subject to that source proof and the classical analytic results). This is not a prime or primality certificate.

## Validation and computational reality
512 exact integer power comparisons from t=577 through 1088 plus explicit contour and q-envelope checks. Monotonicity handles all real t>=577; no inference from fixtures to a proof without the symbolic argument. The integer sufficient onset t drops from 6646 to 577 for this selected analytic scale, 11.5x smaller in log(X), not a runtime speedup.

With eta=1/200, y=log x=2400t, so this illustrative onset is y=1384800. But W^6=exp(12t). At t=577 even p0>=exp(10 W^6) would have bit length at least 10 exp(6924)/log 2, approximately 10^3008 bits. The other admissible-data prerequisites can raise the onset further. This makes explicit prime enumeration under this source construction unrealistic; it supports symbolic certificates, not a promised runnable actual witness. Source-dependent prime existence alone still cannot settle weighted Hecke integrality. Independent reconstructed benchmark unchanged: 1048.26974 versus 2.

Next mode of attack: avoid chasing concrete enormous primes; audit what formal source statements consume p0,p1,N beyond congruence, norms and logarithmic size, and whether an abstract/parametric certificate suffices for the downstream pairing. No independent proof or actual principal-level matrix claimed.
