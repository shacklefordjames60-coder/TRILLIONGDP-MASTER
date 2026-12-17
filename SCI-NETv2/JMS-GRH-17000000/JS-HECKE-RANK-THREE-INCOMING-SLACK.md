# JShackleford CMIE: a local lower bound on incoming degree consumption

The [outgoing-slack calculation](JS-HECKE-RANK-THREE-EDGE-SLACK-TRANSFER.md) ignored the degree consumed by the incoming factor. A lower bound depending only on the current slot can be included without adding a state coordinate.

Apply its lower bound to the edge immediately preceding the current slot x, using predecessor data (x',t',a',e') and D'=Pa'+n−t'−Pe':
```
P² d_in ≥ D' + P² x + x' + t' + 2Pe' − P² L0
        = n + 2Pa' + Pe' + P² x − P² L0.
```
The last equality uses x'=t'+Pa'. Hence d_in≥b(x)=max(0,ceil(n/P²+x−L0)). This is nondecreasing in x. Within a source rectangle use b at its lower endpoint. Subtract it from both affine weight upper bounds, including their feasible depth limits: if either prospective dimension is nonpositive, the corresponding tuple cannot contribute. Sum the minimum over the resulting depth interval exactly as before. This estimate deliberately discards the nonnegative quantities a',e'; it does not require predecessor state.

At P=5,N=400,n=5^100, recompute with 96 x bins, 128 a bins (6,240 nonempty source rectangles), and upward rounding in units C/10^12. Exact trace powering and cross-multiplication give the following normalized certificates:
```
without the incoming correction, same finer bins: 6296.398510 ≤ bound < 6296.398511
with the incoming correction, same finer bins:    5644.199451 ≤ bound < 5644.199452.
```
The preceding coarser no-incoming certificate exceeded 36,542, so the finer bins account for most of the combined change. The incoming correction independently improves the identical-bin bound by about 10.4%. Both estimates still exceed 2.

**Next mode of attack:** bring back predecessor quantities whose lower bound was replaced by zero. Their dependence is only over a short neighborhood, so it can be represented with a two-step transfer instead of exhausting all sectors. No independent RH proof or Lean replay.
