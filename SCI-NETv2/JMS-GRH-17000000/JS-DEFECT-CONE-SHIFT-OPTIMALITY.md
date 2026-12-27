# JShackleford / Miles — optimal mean defect-cone shift and balanced exception
2026-12-27 1:30 ET. Exact independent linear inequality within the pinned defect-volume approach; does not prove actual defect dimension or RH.

Pinned DefectCount.lean at lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: defectWeight_dotProduct_permStep, exists_mem_defectCone_sum_le, smul_add_mem_defectCone_inter_degreeSlab, exists_finrank_defectConditions_le_volume. Predecessor a05fcbe09d39f7cc8c7f7ecfc78e7bd8ba3db182.

## Minimize total shift rather than uniform per-letter bound
For P>1, even N, block size r with k>=2r, seek any nonnegative real sigma in defectCone at bound -1 on cut r-1 and 0 elsewhere. All constraints and total coordinate sum are invariant under shifting letters by two. Average over this cyclic group: remains feasible and preserves total, so one may take period two. Write sigma as permStep(nu), which is an invertible linear transformation since P>1 (cyclic recurrence), with nu even x_b and odd y_b after period-two averaging. Then
 E_b=Py_b-x_b>=0, O_b=y_b-Px_b>=0;
 x_b-Py_(b+1)>=delta_b, P x_b-y_(b+1)>=delta_b,
where delta_b=1 if b=r-1, else 0. These inequalities follow by the exact telescoping defect formula in the source.

Let X=max(0,x_(r-1)), Y=max(0,-y_r). At the cut X+PY>=1, PX+Y>=1. For X>0, moving left gives x_b>=P² x_(b+1) because y>=Px, hence E_b>= (P²-1)x_b. For Y>0, moving right gives y_(b+1)<=P² y_b because x<=Py, hence O_b>=-(P²-1)y_b. Summing the two disjoint portions gives the lower bound per even/odd pair:
 sum_b(E_b+O_b) >= L X + R Y,
 L=P^(2r)-1, R=P^(2(k-r))-1.
For k>=2r+1, R>=P L, hence L X+R Y>=L(X+P Y)>=L. The source's one-sided geometric shift E_b=(P²-1)P^(2(r-1-b)) for b<r, zero elsewhere, O=0 attains L. Thus the source choice is globally optimal for total additive shift, even among real non-periodic nonnegative shifts, at any candidate unbalanced rank. This does not imply optimality for the exact nonlinear slab-volume objective.

## A new exactly balanced exception
If k=2r, R=L, adding the two cut constraints gives X+Y>=2/(P+1), so the optimal mass is 2L/(P+1). An integral feasible shift attaining it is
 E_b=(P-1)P^(2(r-1-b)) for b<r, else 0;
 O_b=(P-1)P^(2(b-r)) for b>=r, else 0.
It comes from x_(r-1)=1/(P+1), y_r=-1/(P+1) and the left/right geometric recurrences; both cut constraints are equalities. Both halves now have equal degree shift L/(P+1). The total shift is 2/(P+1) times the source shift, and the exact first-order slab-degree inflation likewise decreases by that factor in the balanced case. This qualifies the original monotone approach, but does not improve the actual rank-large k>>2r family or the earlier k=3,r=1 grid.

## Reproducibility
192 exact constructed shift profiles (P=2,3,5,13, r=1..4, k=2r..2r+3, N=2,4,6), 4,224 direct rational defect inequalities using denominator P^N-1, and 60,928 feasible cut-constraint grid comparisons, all pass. The analytical lower bound and constructions establish the exact optima beyond finite tests. At the actual candidate h=18, k>>2r so no reduction is available in the linear shift objective: do not keep tuning it. A next meaningful step is optimize/use the nonlinear volume of the actual shifted slab, or seek a different defect counting certificate that avoids translation of the whole cone entirely. Separate reconstructed benchmark 1048.26974 versus 2, unchanged. No actual admissible level or global pairing instantiated, no fresh Lean replay, no independent RH proof.
