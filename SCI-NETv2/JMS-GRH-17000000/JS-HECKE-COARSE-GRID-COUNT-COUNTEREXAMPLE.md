# JShackleford CMIE: raw integer counting cannot give the uniform Hecke constant

The [fixed-rank simplex limit](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/88851a636f2c9e7866a31f2d3088331bf9b623be/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-ALL-RANK-SIMPLEX-LIMIT.md) gives flag-normalized count tending to one in the fine-grid regime. In part of the published degree regime the exact raw count is instead too large. This obstructs the method itself, not just its approximations.

## An exactly admissible family on the two end rows

Fix k≥3, even N, and q=P^N. Set U=floor(n/(P+1)). Independently in each letter choose an integer v_i in [0,U]. Put n−v_i on row 0 and v_i on row k−1 at even letters, with the two interchanged at odd letters. All intermediate rows are zero.

The only potentially nonzero defects lie at roots 0 and k−2. At root 0 the signed difference is −(n−v_s) at even s and +v_s at odd s. By the [defect formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L738-L748), at an even letter the distinguished term vanishes and the defect is at most [−(n−U)+P U]/(P²−1). At an odd letter the distinguished term is at most U and the defect is at most U + [U−P(n−U)]/(P²−1). Both are nonpositive since U≤n/(P+1). The bounds use the exact sums of the even and odd powers in the cyclic weights. Row reversal with a one-letter shift proves the same for root k−2. Thus all these arrays obey the original zero cutoffs, hence also a nonnegative cross-root allowance. Checked 540,864 exact defect comparisons for endpoint choices v_i∈{0,U}; the inequalities prove the full family.

## Flag-normalized count diverges on an admissible sequence

The exact raw exponent count is at least (U+1)^N. The full flag index is at least q^(k(k−1)/2). With V=binomial(n+k−1,k−1), the flag-normalized raw count is therefore at least
```
[ P^(k(k−1)/2) (U+1)/V ]^N.
```
At fixed k,N this lower bound is asymptotically at least a positive constant times [P^((k(k−1)/2)−1)/n^(k−2)]^N. Compare with the [published size conditions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L375-L390): choose fixed theta∈(0,1], fixed even N>12r, and n=ceil((Nk log(q)/theta)^5 P^(3r)). This meets both size inequalities eventually, since the logarithmic factor grows more slowly than P^(N/4−3r). When k+1>6r the power of P in the displayed lower bound is positive, using k(k−1)/2−1=(k−2)(k+1)/2. It outgrows the log factor. For example k=6, r=1, N=16 gives a lower bound growing like a positive constant times (P²/(log P)^20)^16. The target upper bound 1+theta is bounded.

**Research decision.** An exact carry evaluation of the raw exponent count cannot, by itself, prove the degree-uniform bound via the prior flag-index coefficient injection. This does not show the actual defect space is large: the eligible exponent arrays need not yield independent Levi-compatible coefficient data. Focus on those compatibility conditions or a rigorously justified finer-grid construction such as the published packing route, rather than further optimizing raw counting. The genuine combined Hecke bound and independent RH proof remain open.
