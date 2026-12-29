# JS-ACTUAL-DESCENT-WEIGHT-BANDS

2026-12-28 19:00 ET. Continues JS-PLACEWISE-DUAL-GRAM-CLEARING (8fa88eeb8243e0181757493f714e276f6a9fcc23). The target descent weight is not a symmetric power. Source-derived symbolic reduction; not independent RH proof.

Pinned source 7debf309b516d638efd26ab3da8f8975bae00ac5:
- src/New/Reduction/Data/LevelAndTwists.lean, targetParameter_eq: with k even, base weight K, gap g=2H, lift weight w_j=K+jg+H, s_i=k/2-1-i for i<k-1, otherwise s_i=H-w_(i+2-k)=-K-(i+2-k)g.
- src/New/UpperBound/Objects/Rows.lean, descentPair, negCount_signsW, descentPair_step and fitsParams_descentPair. With r=k+m-1, d=r+t, T=floor(t/2), a=k+j-1, b=m-j, 1<=j<=m, the positive column count at i is max(0,s_(i-1)-max(s_i,T-w_j)-1), and the negative count at h is max(0,min(s_(r-h-1),-w_j-T)-s_(r-h)-1), using natural truncated indices in the original definitions. V_j column counts c_i are plus(i)+minus(d-i). The source proves the support limits and H>T.
- src/New/Reduction/Data/Magnitudes.lean: m>=10000, m<=r/2, k=r+1-m even, t=5r; Rows.lean uses H>=500r^3. K>=0.

Define A=K+g-k/2, C=g-1, B=H-T-1. Under the source magnitudes all three are positive. Then for 1<=i<d:
* c_(k-1)=A;
* c_i=C for k<=i<a;
* c_a=B;
* if b>0, c_(a+t)=B and c_i=C for a+t<i<d;
* all other c_i=0.
For interior positive heights i<a, s_i+w_j>=H>T, so the max selects s_i; consecutive differences are 1 in the base segment, K+g+1-k/2 at height k-1, and g in the tail. At i=a, s_(a-1)+w_j=H while s_a+w_j=-H, hence the truncated column count B. Above a the positive count vanishes by source support. Similarly the negative side interior uses tail differences g, with clipped count B at h=b since s_(r-b)+w_j=-H; above b the source support is zero. Reflecting negative heights puts the two boundary counts at a and a+t. These are disjoint even at endpoint j=m (no negative band). The omitted zero gap is exactly t-1 heights. Positive-height support contains exactly m+1 nonzero heights for every j. Total number of columns is A+(m-2)C+2B for j<m and A+(m-1)C+B for j=m.

Importantly, m<=r/2 implies k>=m+1 and even k>=10002. Thus k-1>=10001 and k-1<d-1, with positive A. This excludes both one-row and reflected one-row for every actual descent V_j in this construction. The earlier symmetric-power exact formula is correct for its restricted family but not an admissible shortcut for this target. Placewise tensor/duality bounds remain valid. The actual target support is still highly structured: five nonzero runs (or fewer) and all counts are determined by K,g,H,k,m,t,j. A run-length representation requires O(1) integer storage/operations per place and lift instead of scanning O(d) column heights; no matrix entries materialized.

Validation: directly compared the source max/min formulas (with natural truncated indices) with the band formula for 14,400 deterministic parameter tuples, 788,160 heights; all matched. Verified nonzero count and total column formulas for all 14,400 tuples. These small arithmetic fixtures are not actual admissible data instances or formal Lean replay. The algebraic derivation uses the source magnitude hypotheses to establish its general scope.

Next step: compute a compressed hook/Fock or sharper p-adic clearing bound for these actual large strip weights, rather than spending more checkpoints on symmetric powers. The concrete local K and other data still need instantiation; stabilizers, Hecke entries and gauge pairing are unresolved. Global benchmark unchanged 1048.26974 versus target 2. Reuse: exact compressed highest-weight construction for sparse nonconstant partitions and preventing invalid symmetric simplifications.
