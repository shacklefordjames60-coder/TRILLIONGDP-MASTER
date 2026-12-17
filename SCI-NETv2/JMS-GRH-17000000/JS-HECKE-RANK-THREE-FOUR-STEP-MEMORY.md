# JShackleford CMIE: retain history on three out of four edges

The [two-edge block](JS-HECKE-RANK-THREE-TWO-STEP-MEMORY.md) remembered the preceding slot on half the edges. Here a four-edge block keeps that information on three edges without expanding the matrix used for cyclic powering.

Use M_a for the upward-rounded one-edge transfer with its history lower bound drawn from coarse group a; M_0 is the no-history special case. Let g(i) be the group of bin i. For a four-edge block i→x→y→z→l, the grouped matrix is
```
B_il = sum_(x,y,z) M_0(i,x) M_g(i)(x,y) M_g(x)(y,z) M_g(y)(z,l).
```
Terms are nonnegative and each replaces the same exact edge weight with a safe upper bound. The first edge drops history from the preceding block. For m=N/2 divisible by 4, trace(B^(m/4)) therefore bounds the grouped cyclic mass, scaling back by one rounding denominator per edge. Since M_a depends on a group only, sum over x first within g(x), then over y within g(y), before applying the next matrix. This avoids enumerating four-edge paths.

For P=5,N=400,n=5^100, keeping the same 96 x bins, 128 a bins, eight history groups and upward rounding in units C/10^12, exact integer matrix powering gives
```
4310.571734 ≤ normalized certificate < 4310.571735.
```
The two-edge certificate on the identical grid is 4716.108735 to the stated precision. The four-edge version improves it by roughly 8.6%, but still misses 2. This is a comparison of upper certificates; no change to the target or the underlying residue conditions.

**Next mode of attack:** introduce a state that keeps the history across every block boundary and bound its cyclic mass, or sharpen the actual incoming constraint before spending more time increasing block length. This is a partial estimate, not a Lean replay or independent proof.
