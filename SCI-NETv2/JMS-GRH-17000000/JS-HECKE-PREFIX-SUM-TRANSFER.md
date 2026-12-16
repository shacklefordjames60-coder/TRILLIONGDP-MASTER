# JShackleford CMIE: prefix-sum entries for the exact Hecke carry transfer

The [cyclic carry count](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/9393274b410502991f9be3eb5df18f7aeb88e568/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-CYCLIC-CARRY-COUNT.md) need not enumerate all degree-n compositions at each transition. Each transfer entry reduces to a bounded path with a fixed sum. This gives a polynomial arithmetic-operation count per entry, not for the whole trace.

## Local constraints

Fix a letter i, starting carries c_b, ending carries c'_b, zero or mixed mode for each root b, and the exact digit category at this transition: zero, strictly between zero and P−1, or maximal. An impossible category (such as the interior for P=2) has zero weight. The chosen category is an interval [a_b,z_b] of integers, so
```
a_b <= c_b + (−1)^i (x_(b+1)−x_b) − P c'_b <= z_b
```
is an interval [L_b,U_b] for x_(b+1)−x_b. The defect condition v_b+c_b≤H_b−delta_b, with delta_b=0 for zero mode and 1 for mixed mode, simply gives an upper cap for one row x_j. Combine all caps on that row by taking the minimum with n. Negative caps make the entry zero. Each category uniquely sets the two flags for a mixed mode, so category splitting does not double count.

## Exact path count

Let F_j(t,x) count assignments of rows 0 through j with sum t and row j equal to x. Initialize F_0(t,x) to one exactly when t=x and 0≤x≤cap_0. Then for 0≤x≤cap_j and x≤t≤n,
```
F_j(t,x) = sum_{max(0,x−U_(j−1)) <= y <= min(n,x−L_(j−1))}
                F_(j−1)(t−x,y).
```
The interval follows by rearranging the difference constraint. Deleting the last row gives a bijection proving the recursion. The entry is sum_x F_(k−1)(n,x). Build one prefix sum in y for each fixed previous total; each range sum then takes at most one subtraction. For each fixed transition and category vector this uses O(k n²) additions/subtractions and O(n²) stored integers. It replaces enumeration of binomial(n+k−1,k−1) compositions per entry, a saving in large degree at fixed rank ≥4. Neither the number of carry states nor big-integer bit complexity is included in that comparison.

**Useful pruning without approximation.** Any admissible starting state has c_b≤H_b−delta_b, since v_b≥0. Combined with the geometric lower bound this restricts each component to a short interval relative to the full row degree. Where H_b=0 and the mode is mixed, c_b=0 is impossible; this must not be pruned in zero mode.

**Verification.** Compared the prefix-sum rule with literal composition enumeration on 1,800 deterministic cases (ranks 2–6, degrees through 14, varied caps and signed difference intervals), with exact agreement. The experiments check the local entry algorithm, not a positive operator or a uniform bound on the trace. The asymptotic defect dimension, actual combined Hecke bound and independent RH proof remain open. The faster next analytic test is whether the local caps and differences admit a composition-stable majorant across one even/odd pair; raw enumeration is not the proof target.
