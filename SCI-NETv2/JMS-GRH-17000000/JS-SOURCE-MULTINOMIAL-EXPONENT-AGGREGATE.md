# JS — source multinomial exponent and exceptional colength aggregate

Status: source-dependent mathematical refinement, not a fresh Lean replay or an independent proof. Separate reconstructed benchmark remains 1048.26974 versus 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
- grh/src/New/UpperBound/ElementaryDivisors/Edges.lean, multinomialExponent (line 419).
- grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean, exists_colengthDvd_range_pairingMap_mul_edgeRestriction.
- grh/src/New/UpperBound/Divisibility/MarkOperator.lean, isLargeDegree_of_le_card, three_mul_divisorConstant_le.
- Earlier JS-SOURCE-EXCEPTIONAL-CONSTANT-AGGREGATE.md (244f5211bdb86ec2c4f4b8b7a9594ce12f6b9e12) and JS-SOURCE-TRUNCATED-SMITH-BUDGET.md (c70b98af2f34ff454fa67337cc8b88341534f5cf).

## Exact upstream exponent, no new Smith lemma needed for this improvement

Write N for the number of letters (not the level), e=o0=frobExp, P=p^e, q=P^N, k rank, a degree, r=ceilLogLifts p, theta=1/(m^2 f).
The source defines c0=k^2 e N and c2=2N c0=2 k^2 e N^2. Its actual witness exponent before padding is

 L+c2*d+j*s,

where L<=c_div*d, s<=theta*d and c_div=N a(P^(-2r)+r^2/(kP)).
The source subsequently pads c2<=2c_div to obtain (3 c_div+theta j)d. We can retain the original witness and sharpen that scalar comparison. This does NOT require the previous proposed truncated-Smith lemma (which could yield additional savings).

The actual IsLargeDegree hypothesis gives a >= (N k log q/theta)^5 P^(3r). Since c_div>=N a/P^(2r) and log q=eN log p,
 c2/c_div <= 2 k^2 e N P^(2r)/a
             <= 2 theta^5/(N^9 k^3 e^4 (log p)^5 P^r).

In the actual exceptional branch N is even and >=2, k>=2, e>=1, p>=13, r>=1, theta<=1. log p>2 (exp(2)<9<13). Therefore denominator >=2^9*2^3*2^5*13=1703936 and c2/c_div <= 1/851968 < 1/800000. Consequently c_div+c2 <= (1+1/800000)c_div. The original witness yields a bound [(1+1/800000)c_div+theta j]d, rather than (3c_div+theta j)d. The c_div component drops by about two thirds; the theta j component is unchanged. This is a scalar improvement in the stated source-dependent argument, not a computed Hecke matrix. To integrate it, retain the witness instead of padding in ElementaryDivisorTheorem and pass the stronger exponent through the existing map and HeckeEdges interface.

## Aggregate

The 22:00 checkpoint bounded the aggregate of exceptional colength per fa by 3/640 plus three positive residual terms each <=10^-6, under its source scale assumptions. The first two terms were from 3c_div, the latter two from theta j. Multiply the first two by (1+1/800000)/3, leaving the remaining terms unchanged. A conservative aggregate is
 (1+1/800000)/640 + 3*10^-6 = 0.001565501953125 < 157/100000.
Thus replace the earlier rounded cap 47/10000 with 157/100000, at least a 66.59% reduction of that component. Combining with the same centered translate bound 32B/15+13, B=log b, and retaining the other earlier conditional terms gives
 { (5.140593+10048/1500000)/B + (16+4082/100000)/B^2 } / (1-4/B^2)
 <= 5.148e-12 for B>=10^12.
At B=10^12, approximately 5.14729166668e-12. Positive terms are decreasing thereafter. This is a small improvement to the overall source-derived ceiling because the first-factor/gluing term dominates; do not confuse it with the independent reconstruction or proof completion.

Validation: 580 exact integer comparisons, including 576 denominator scale cases, universal denominator lower bound, the rational aggregate, and the endpoint inequality. The general inequality above follows symbolically from IsLargeDegree, not from samples. Formal replay and independent Hecke witness still absent.

Next: check whether the independent rank-three reconstruction actually has the same source hypotheses (especially degree, residue-field scale and origin/coset freeness). If not, catalogue precisely which missing hypothesis prevents importing this bound. An operational reuse is preserving exact valuation budgets and avoiding needless padding in a verified symbolic certificate.
