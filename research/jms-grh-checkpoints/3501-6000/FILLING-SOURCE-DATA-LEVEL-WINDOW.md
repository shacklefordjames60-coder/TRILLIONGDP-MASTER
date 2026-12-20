# Source Data: the exact level window and the class-count cancellation

The [pinned FillingAdmissible.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Unfolding/FillingAdmissible.lean#L315-L388) already proves the source-level relative index and class-count formula for its native `D : Data P`:
```
relative index = (N^k - 1)^f
C = |Hbar| (N^k - 1)^f mass(E,k).
```
The source-level index here is the lattice-preserving subgroup inside the standard level of H, not the ambient principal-level index. [The native ratio identity](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Unfolding/FillingAdmissible.lean#L556-L588), using |Rbar| = |Hbar| |Ubar|, cancels |Hbar|. With D_idx the Bessel coordinate count and G_deg the degree product, the ratio is
```
D_idx (N^k - 1)^f mass(E,k) / (G_deg mass(E,r) |Ubar|).
```
This replaces the earlier class-count interval as a test for the *two moment inequalities on native data*. It does not remove class representatives from the pairing calculation. Split residue surjectivity also already appears in that source for native data; the preceding standalone split-lift checkpoint supplies an explanatory derivation, not a new theorem unique to this project.

## Correction to the proposed N interval

[LevelAndTwists.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Reduction/Data/LevelAndTwists.lean#L215-L254) requires
```
lambda = m mean_v(log weight_v) + (m-1) log(M rd_E/(2*pi)) - (15/2) log b
lambda <= log N <= lambda + sqrt(log b)
lambda >= m log b, with m = 2 rho + 2.
```
For b≥2, the previous proposal N in (4 b^10,8 b^10] has log N≤13 log b. For m>13 (as in the actual parameter range) it is disjoint from the native window. It only addressed standalone Filling size and split-place requirements; it cannot serve as a native Data candidate. The existence of a split prime or a finite idèle at that smaller scale also does not show the source's global piN element or its other native conditions. Conversely the source already has an IsAdmissible instance for native Data, so checking its abstract fields again cannot replace producing concrete Data or extracting evaluations from it.

Next actual gate: locate the native Data constructor and its prime/provenance witnesses, and record which outputs can be concretized or retained symbolically at the prescribed level. No new prime, Lean replay, class pairing or benchmark improvement is asserted here.
