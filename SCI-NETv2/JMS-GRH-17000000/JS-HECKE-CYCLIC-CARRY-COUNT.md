# JShackleford CMIE: exact cyclic carry count without degree inflation

The [uniform-shift obstruction](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/5c3a9447c091af88faa41a9a789a6636a9e14d68/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-UNIFORM-SHIFT-LOWER-BOUND.md) motivated a discrete alternative. This is an exact representation of the integer exponent count, not an asymptotic estimate.

## Carry reduction

Fix even N, integer P≥2, q=P^N, and rank k. In each letter i choose a nonnegative integer k-vector alpha_i of sum n. At a given adjacent root b put
```
e_i = (−1)^i (alpha[b+1,i]−alpha[b,i]),
v_i = alpha[b+1,i] for even i, alpha[b,i] for odd i,
C_i = sum_s P^((s−i) mod N) e_s /(q−1).
```
By the [defect definition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/DefectCount.lean#L738-L748), the local constraint is v_i+C_i≤H_b, with integer H_b=0 within a block and H_b=h at the cross root. Rotating the weighted sum proves P C_(i+1)=C_i+e_i. Set c_i=floor(C_i) and f_i=C_i−c_i. Then
```
c_(i+1) = floor((c_i+e_i)/P),
d_i = c_i+e_i−P c_(i+1) in {0,...,P−1},
P f_(i+1)=f_i+d_i.
```
Each c_i lies in [−ceil(n/(P−1)), ceil(n/(P−1))], by summing the geometric series. Conversely a cyclic integer path for these transitions gives a unique real cyclic solution for f via the affine contractions (f+d_i)/P. It lies in [0,1] and is identically one exactly when every digit is P−1. Discard that path. Every remaining path has f_i<1 and yields C_i=c_i+f_i by uniqueness of the cyclic affine recurrence for C. In particular each fixed exponent array has exactly one retained path per root. If all digits are zero then all f_i are zero; otherwise every f_i is positive. Therefore the original inequalities are equivalent to
```
v_i+c_i <= H_b       in the all-zero digit case,
v_i+c_i <= H_b−1     in the mixed case (at least one digit >0 and one <P−1).
```
Simply rounding C_i down and using the first inequality in both modes is incorrect.

## Exact trace computation

Use the vector of k−1 carries as state. In letter i, enumerate the degree-n composition alpha_i and compute all next carries and digits from that same composition. Choose zero or mixed mode separately for each root. Impose the displayed local inequalities and record with two flags whether a nonzero and a nonmaximal digit have occurred for a mixed root. Count only paths that return to the starting carry vector and meet the flags. Sum over states and modes; weight by the multiplicities of compositions giving the same transition. This counts precisely the eligible exponents at the original n. There is no degree inflation, and the carry-state range does not explicitly grow with q at fixed n and P. The method is not claimed efficient in large rank or degree.

Using exact integers, compared the digit conditions against the original defect inequalities on 2,454 root checks across 1,429 arrays. Also verified uniqueness of the accepted carry after excluding all-maximal digits, including negative carries. Example counts (cross root b=0) are 54 for (P,N,k,n,h)=(2,4,2,3,1), 3 for (5,2,3,4,1), and 7 for (2,2,4,3,1).

**Next analytic target:** bound the cyclic trace directly, or find a local comparison that composes around the cycle. Through the prior coefficient injection this would bound the Hecke defect-space dimension without the uniform shift. No general trace bound, actual combined Hecke estimate, or independent RH proof is established here.
