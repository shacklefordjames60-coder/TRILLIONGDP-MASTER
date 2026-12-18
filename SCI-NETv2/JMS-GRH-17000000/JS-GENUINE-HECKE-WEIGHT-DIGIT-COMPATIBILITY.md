# JShackleford CMIE: forcing a usable weight digit at a marked prime

This checks the actual degree parameter in the [pencil interpolation criterion](JS-GENUINE-HECKE-PENCIL-INTERPOLATION.md). The degree there is the pinned `D.a = D.natX * D.natB`, not the smaller `D.weight τ` on parts of the field used elsewhere. The arithmetic digit test can be forced by moving the scale b by less than p allowable increments. This is a local parameter-compatibility result, not an exported admissible record.

## Pinned degree and obstruction for the canonical choice

The degree appears as [`D.a` in the marked operator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L339-L395). The [data fields](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L113-L138) require q1*x1 to divide b; [`Data.a`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L214-L215) is x*b. The pinned [existence construction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L711-L725) chooses the *least* multiple of q1*x1 above its scale threshold, a stronger requirement than divisibility. No congruence of the corresponding quotient follows from the scale inequalities alone. This note does not assert the canonical choice passes the interpolation test.

## Move the scale without touching the orbit

Fix p=535919 and positive x,x1,q1. Put B0=q1*x1, C=x*B0 and j=v_p(C). Set c=C/p^j. For b=B0*t, choose the first integer t at or above a starting integer t0 with

    t ≡ −c^(-1) (mod p).

This requires 0≤t−t0≤p−1. It makes t a unit, v_p(a)=j and the base-p digit of a at j equal p−1, because a/p^j=c*t≡−1 mod p. If t0≥p, then a>(p−1)*p^j. This also works if p divides x or x1. For the marked seed, q1 has no prime factors other than those of q0 times 2 and 3, so v_p(q1)=0. The move does not change the marked predicate or orbit, since those use the base parameters, lift count and x1 cutoff, not b.

For the canonical scale threshold E=exp(W^6), take t0=floor(E/B0)+1. The adjusted b satisfies E<b≤E+p B0. If p B0≤(e−1)E, then log b≤W^6+1, so it stays in the same logarithmic window. For fixed p and fixed scale exponent n, q1≤W^n and x1=floor(exp W) give p B0/E≤p W^n exp(W−W^6), tending to zero. This only preserves the divisibility and scale calculation; any b-dependent admissibility fields, weight relation, level and prime witnesses must be rebuilt and checked for the adjusted b. In particular it cannot be substituted into the existing theorem that packages the *least* multiple.

## Which seed was actually small?

The earlier e=5 orbit arithmetic was illustrative, not a candidate produced by the pinned large-scale construction. That construction uses log x≥100 and m≥sqrt(x) with m=2^e. Thus m≥exp(50)>2^72 and e≥73 in that construction. The lower bound exp(50)>2^72 was checked using the first 101 terms of the exponential series with exact rational arithmetic. The weight-shift argument itself is symbolic in e and does not enumerate the orbit.

Checked 696 exact modular weight examples across five primes, including p=535919, and four valuation depths. Next mode of attack: see whether the fixed edge fiber has suitable geometry, and if needed audit which b-dependent sublemmas can construct admissible data after the scale shift. No concrete admissible tuple, genuine-fiber noncancellation, new grid bound, Lean replay or independent RH proof.
