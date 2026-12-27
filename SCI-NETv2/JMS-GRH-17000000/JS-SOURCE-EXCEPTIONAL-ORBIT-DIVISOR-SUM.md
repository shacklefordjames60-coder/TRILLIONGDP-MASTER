# JS-SOURCE-EXCEPTIONAL-ORBIT-DIVISOR-SUM (2026-12-26 21:30 ET)

Source-derived aggregate refinement, not independent RH, not a genuine matrix or fresh Lean replay. Upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
- New/UpperBound/Divisibility/MarkedPrimes.lean:94-105, 266-309, 450-480.
- New/UpperBound/Divisibility/MarkOperator.lean:109-141, 350-414.
- New/UpperBound/Divisibility/LocalDivisibility.lean:294-355.
- New/Reduction/Data/Existence.lean: chosen m power of 2.

Prior concrete principal-level prime enumeration barrier: c2472409657b58e609dbad906b86d2145f295c1f. This is a parametric local bound using the actual source aggregate theorem rather than attempting to generate those primes.

## Exact orbit size sharpened
In MarkOperator the actual cycle size N satisfies o=o0*N, where m|o, o0 odd and m is a power of 2. Hence gcd(m,o0)=1, so m|N (stronger than m<=o0*N used in the source). Alternating parity gives exactly N/2 a-places over each marked l. Thus each marked prime consumes at least m/2 distinct a-places. With U=#(aPlaces intersect placesInducing Lambda), sum_l A_l=aU and #Lambda<=2U/m. Since twice U<=T=f/3840 (previous source marked-place audit), #Lambda<=f/(3840m).

## Unpadded divisor cost
MarkOperator first obtains local truncated colength per complex dimension <=3c+j0/(m²f) with c=N*a*(P^(-2r)+r²/(kP)), P=p^o0, r=ceilLogLifts p. The usual 12 A_l/(mp) pads the two terms separately. But 3c=6 A_l*(P^(-2r)+r²/(kP)), and P^r>=max(m,p). Keeping the precise coefficient and using the product/power theorem gives the following conditional per-prime normalized cost:
C_p <= 6 a m U / max(m,p)^2 + 6 a m U r²/(kp) + (2U/m)*j_p/(mf),
j_p=ceil(2mfa/p).
Consequently
C_p <= (fa/1280)*m/max(m,p)^2
       +(fa/1280)*m*l0²/(kp)
       +fa/(1920*m*p)+1/(3840*m²).
This is conditional on the actual source edge colength theorem and the same integral module; no arbitrary matrix entries are inferred. It does not use concrete p0,p1,N. Note that the source's maxCompactAt_le_levelX uses the effective coprimality of p with the level norms and the level containment, rather than enumerating their values; the full source form representation is still a nontrivial dependency.

## New aggregate for first divisor term
Using the elementary Chebyshev bound theta(t)=sum_{p<=t} log p <=3t (earlier factorial/dyadic checkpoint), nonnegative summation gives
sum_p log p / max(m,p)^2 = integral_m^infty 2 theta(t)/t³ dt <=6/m.
So the first term's entire weighted prime sum is <= (fa/1280)*6 = 3fa/640. This bound applies even without using exceptional-prime sparsity. For a finite subset, the bound follows immediately by restricting the sum. The other three terms are separate: the two reciprocal-prime terms can use the previous sum log p/p<=log(x1)+3, and the last term <=3*x1/(3840*m²) from theta(x1). These are not yet substituted into the complete global normalization witness.

Actual candidate example p=535919 (o0=1 on q0=18480), illustrative m=2^40 and r=3: p^(2r)/(m p) is about 4.02e16. The first-term modulus bracket 1/p^(2r) is accordingly far smaller than 1/(mp), without requiring any concrete principal-level primes. This is a numerical rank illustration only, not a complete admissible Data instance or an actual weighted operator.

Validation: 4096 exact divisibility/parity orbit fixtures and 373 exact denominator inequalities; the universal coprimality and integral identities are symbolic. No new Lean replay or genuine Hecke calculations. The refinement bounds the source's local cost, not the independent reconstructed benchmark, which stays 1048.26974 versus 2.

Next: use the source scale inequalities to bound all three remaining aggregate terms and identify the exact replacement to the global exceptional-loss normalization. Keep actual upstream pairing and independent proof gaps explicit.
