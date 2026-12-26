# Separate the source colength refinement from the composite-lift gauge

Follow [near-inverse slack refinement, 7ec4edd6](./JS-HECKE-NEAR-INVERSE-SLACK-REFINEMENT.md). Pinned [LocalDivisibility.lean L289–354](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L289-L354) actually adds the colength costs over the marked primes and m copies. For the candidate singleton full mark at p=535919, A=aT/2, f=3840T, j=ceil(2mfa/p), and ε=2/675103595328, the old normalized colength upper bound before padding was
C_old=12 A/p+j/(mf).
With the preceding source large-degree refinement it becomes
C_new=4(1+ε) A/p+j/(mf)
      ≤ (2(1+ε)T+2)a/p+1/(mf).
The exact saving in the bound is (8−4ε)A/p, and the ceiling term has not been dropped. This uses the pinned theorem's product colength argument, not a measurement of genuine weighted matrix entries.

Illustration only, m=24, a=10^6: T=2 gives C_new/C_old≈0.428572; T=48 gives ≈0.337931. Underlying source data are not established by those sample parameter choices. Exact arithmetic checks: 112 cases (T=2,4,6,12,24,48,96; m=1,24,100,10000; a=1,1000,10^6,10^15), 336 comparisons for strict improvement, exact saving, and ceiling upper bound.

**Critical propagation check:** The exceptional-prime branch of the pinned [LocalDivisibility.lean L450–463](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L450-L463) bounds colength by loss(p), then enlarges it to 2*loss(p), because the independent gauge theorem [L248–285](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L248-L285) bounds the composite-lift valuation by gain−2*loss. The final global error in exists_err_gaugeLe_compositeLift uses one common err(p) for both. In general if local colength ≤C*dim and gauge loss ≤G, the valid common error is max(C,G). Thus replacing the local coefficient 12 alone cannot shrink the padded global err(p) while the 2*loss gauge remains unchanged. The coarse gauge, not the improved colength, blocks propagation in this particular source path. No legitimate new global benchmark follows merely by scaling 1048.26974.

Next sharpen the gauge independently, retaining actual per-lift transfer and low-column sums and the separate collision-exponent term, then combine the maximum only after verifying both components. The local colength result is a symbolic source-linked improvement; no independent proof or formal Lean replay claimed.
