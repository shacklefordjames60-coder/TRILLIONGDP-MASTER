# JShackleford CMIE: stratify the source slot in the small-prime transfer

The [capped transfer](JS-HECKE-RANK-THREE-CAPPED-TRANSFER-BOUND.md) gives every possible a at a fixed x the best weight and loosest depth of any a. Instead, partition the a coordinate separately *inside the computation of each transfer entry*. This keeps the transfer matrix one-dimensional while incorporating most of the correlation between t and a.

Use x=t+Pa in the source slot, y in the successor, and the kept condition y+(x+t)/P²+2e/P≤L0. In source bins l≤x≤r and A≤a≤B, the exact number of pairs with t≥0 is
```
H_B(r) − H_B(l−1) − H_(A−1)(r) + H_(A−1)(l−1),
```
where H_b(R) counts x≤R and 0≤a≤b as in the previous checkpoint; negative prefix parameters give zero. The lower bound t₀=max(0,l−PB) is valid on the whole rectangle. An upper bound on x−2t is the maximum of x−2max(0,x−PB) on [l,r], attained at PB clipped to [l,r]. Use these bounds and the lower endpoint of the target y bin to obtain the rectangular cap on e from the retained inequality and e≤floor((n−t₀)/P). Multiply the sum of dimension factors over that enlarged depth interval by the exact rectangle multiplicity. The factors on the enlarged interval are nonnegative: the bound on x−2t is at least l−2t₀≥−t₀.

Sum these rectangle bounds over the a bins to get the transfer entry. The entry now counts *source* multiplicities, so remove the target multiplicity used in the preceding checkpoint; in a trace, every slot is counted once as a source. A path grouped only in x remains valid because inequalities were relaxed at both bin endpoints. Round entries upward as before and take the trace of the integer power.

At P=5,N=400,n=5^100, use 64 bins in x, 96 in a (3,136 nonempty source rectangles), and upward rounding in units C/10^9. Exact matrix powering gives a normalized upper certificate strictly between 3.29·10^15 and 3.30·10^15. The previous certificate exceeded 10^37. This is more than a 3·10^21 improvement of the upper bound, not a proof of the target 2.

**Next mode of attack:** retain the joint capacity P²d_j+d_{j−2}≤D_j and the additional positive terms it couples, instead of only refining these rectangles. The remaining gap is not numerical rounding. No Lean replay or independent RH proof.
