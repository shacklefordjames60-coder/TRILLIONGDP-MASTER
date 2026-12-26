# Source obstruction: whole-edge matching cannot supply the required loss budget

Continue the positive-cycle block-minor certificate. The pinned [HeckeEdges.lean L505–579](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L505-L579) factors each marked edge into invertible letter representations, diagonal depth power and invertible letter representations. Deep coordinates number k-r at even letters and r at odd letters. Off-mark transitions are invertible integral matrices.

For one letter of degree a with d deep coordinates out of k, the multiplicity of depth h is C(h+d-1,d-1) C(a-h+k-d-1,k-d-1). Reversing h→a-h replaces d by k-d. With N/2 even and N/2 odd letters, the total depth generating polynomial is the product of paired reversed polynomials, hence symmetric about Na/2. Its total dimension is C(a+k-1,k-1)^N, and the mean Smith slope of a whole edge is exactly A=Na/2. The off-mark factor repeats each slope dim(H) times. This assumes the integral unramified realization used for the prior determinant certificate, with valuation v_p(p)=1.

For any truncation j>0, paired slopes h and Na-h obey min(h,j)+min(Na-h,j)≥min(Na,j). Thus the mean truncated colength of a single full edge is at least min(Na,j)/2.

Now use the candidate singleton-mark arithmetic p=535919, N=T, f=3840T, m,a≥1, N even ≥2. The pinned MarkOperator loss coefficient is c=12A/(mp)+j/(m²f), with j=ceil(2mfa/p) ([MarkOperator.lean L339–349](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L339-L349), LocalDivisibility collisionExponent).
Since j≥2mfa/p, c/j≤(3N+1)/(m² f)≤3.5/3840=0.000911459.
Since j≤2mfa/p+1, c/A≤(12+4/N)/(mp)+2/(m² fNa)≤14/535919+1/7680=0.000156332.
If j≤Na, the average full-edge truncated loss is at least j/2, more than 548 times the allowed coefficient upper bound. If j≥Na, the full-edge loss equals A, more than 6395 times the allowed coefficient upper bound. This eliminates the whole-edge block-diagonal matching strategy: even a valid positive-cycle determinant certificate returning the sum of full-edge determinant valuations is quantitatively far too weak. It does not rule out a better certificate using partial rows, summed edges, or the true operator, whose cancellations and rank improvements are not constrained by this isolated-edge loss.

Finite check: k=2..9, r=1..k-1, a=1..8, N=2,4,6,8. Exact integer convolution verified dimensions in 1,152 configurations, 27,072 symmetry checks, 1,152 mean checks and 28,224 truncated lower-bound comparisons. This validates the formula; the inequality above is symbolic conditional on the source candidate parameters, not genuine matrix measurement.

Next prioritize mixed-edge low-depth coverage and a certificate accounting for aggregate rank, rather than attempting whole-block selection. Benchmark 1048.26974 versus target 2 unchanged; independent proof unresolved.
