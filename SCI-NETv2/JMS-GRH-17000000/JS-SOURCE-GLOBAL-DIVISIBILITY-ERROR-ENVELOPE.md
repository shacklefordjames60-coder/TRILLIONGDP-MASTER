# Source-wide unpadded divisibility-error envelope, retaining level N

The previous all-exceptional checkpoint bounded the local common error by (6+4ε13+b^(-1/2))*fa/p <7fa/p, using source magnitudes. Now handle the remaining branches.

For small nonsplit nonexceptional p the [JetExponent.lean L167–184](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L167-L184) proof establishes, before logB² padding, m*collisionSum(p,empty)≤2 w(p) fa/p, where w(p)=m if p≡±1 mod m, else 1. In the latter case every collision exponent exceeds ceilLogLifts and m≤p^ceilLogLifts; in the former the exponent is positive. The direct unmarked gauge with the retained five-unit jet loss is therefore at most (5+2w(p))*fa/p≤7w(p)*fa/p. This branch has zero colength because the module is all integral source forms. Exceptional p has w=1, so it fits the same envelope. In the other cases preserve the source zero loss and the source level-N error 2mfb; see [LocalDivisibility.lean L425–482](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L425-L482). Intersecting with the integral ramified source module is unchanged, by the source ColengthDvd.comap argument L510–526.

Define a **revised common error witness** e(p)=7w(p)fa/p for small nonsplit primes, e(N)=2mfb at the separate level, zero otherwise. These are nonnegative and meet the two local bounds under the pinned source hypotheses, with no change to gain.

Aggregate without the source's padded logB² or a redundant level slot. Let L1=log x1, B=log b. Use [Estimates.lean L326–387](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L326-L387): a prime with w=m serves c with p=mc±1 and m/p≤2/c, 1≤c≤floor(x1). An ordinary prime serves c=p at charge 1/c. Each c serves at most one ordinary prime and two signed primes. Since log p≤L1,
 sum_small e(p) log p ≤7fa L1*(1+2+2)*sum_{c≤floor(x1)}1/c
 ≤35fa L1(1+L1) ≤70fa B^(1/3)
using the source L1≥1 and L1^6≤B. The separate level [LevelAndTwists.lean L233–240](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L233-L240) gives log N≤30mB, while source m≤2√x, a=xb. Therefore e(N)log N≤60m²fbB≤240faB.

Combining gives, for any finite prime set,
 sum e(p) log p ≤ fa(240B+70 B^(1/3)) ≤310faB.
The original source errorUnit is faB³. Ratio of these guaranteed envelopes is ≤310/B². This is a source-wide symbolic improvement to the divisibility-error term only. It relies on the existing source theorem's local colength and gauge arguments, including the refined near-inverse and marked transfer estimates; none has been formally replayed in Lean. It is not an independent RH proof, and it does not by itself improve the earlier, different benchmark 1048.26974 versus 2.

Finite checks of the charging assignment: m in {3,4,5,7,10,24,100,10000}, cutoff in {20,100,1000,10000,25000}. Treating every integer ≥2 as a candidate (overcounting primes), 288,920 exact integer range/charge/injectivity checks and 40 aggregate harmonic comparisons passed. The proof of the aggregate bound is symbolic via serving multiplicities and harmonic inequality; the finite grid is an implementation check rather than a source instance.

Next locate the exact use of errorUnit in the pinned downstream global inequality and assess which terms can actually be replaced without changing required definitions, and which still dominate. Do not relabel this improvement as a completed independently reproduced theorem.
