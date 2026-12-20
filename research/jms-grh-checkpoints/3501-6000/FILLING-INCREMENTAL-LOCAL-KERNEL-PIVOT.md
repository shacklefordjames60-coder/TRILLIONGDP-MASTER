# Incremental local kernel and pairing-image update

The preceding fast row benchmark preserved the rational constraint space; its reduced rows were not intended to certify integral minors. This one-step update preserves the integral kernel itself in the fixed local DVR presentation, assuming exact entries.

Let C give an O-basis of the integral kernel of the rows accepted so far. For a new exact row b compute a=bC. If a=0, the kernel and pairing image do not change. Otherwise factor out a uniformizer power of minimal coordinate valuation, leaving primitive row u. Dividing the row by that scalar is only for solving its exact zero equation; it does not identify kernels of the original and primitive row modulo finite precision. Choose i with u_i a unit. The columns
```
C'_j = C_j - (u_j/u_i) C_i,  j != i
```
give an O-basis of the new kernel. Each satisfies u, and any old coordinates solving u have their i-th coordinate fixed by the remaining coordinates. Therefore the update is bijective onto the integral kernel, not just a full-rank rational parametrization. The same column subtraction on the stored H C gives the new pairing image H C' without recomputing evaluations, and the same operation updates each tracked candidate constraint. Pivot ratios belong to O. A rank change is explicit: either the new row vanishes on the current kernel or the kernel rank drops by one. Only an exact zero, or a separate exact divisibility certificate, can settle that branch.

For the full-rank pairing-image colength, one may recompute its exact Smith data after a batch; no claim that the Smith data are themselves updated here. Keep the raw constraints and replay batch results independently. If pivots or divisibility are only approximate, do not certify the result from this update alone.

Exact rank-three model: initial row [1,a,b], new ambient row [1,c,d] with kernel coordinates [c-a,d-b], and tracked ambient evaluation [1,h,k] with kernel coordinates [h-a,k-b]. Enumerate a,b,c,d,h,k=0..4 and p=2,3,5. Compare with the independent primitive two-coordinate kernel generator. All 45,000 nonzero cases match up to the explicitly identified sign/unit, including 11,800 alternate pivots; 1,875 dependent cases skip elimination. This is an operation shortcut, not a measured native-pairing speedup. The actual source rows remain missing; no new bound or proof.
