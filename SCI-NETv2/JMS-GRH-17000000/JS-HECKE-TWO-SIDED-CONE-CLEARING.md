# JShackleford CMIE: two-sided degree allowance for the direct Hecke cone count

The preceding [size comparison](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/b9c121f3e8f5ac06eaa8cc69a9aadbf05905bc12/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DIRECT-CONE-SIZE-RANGE.md) ruled out always clearing the within-block defects from the left. The repair here clears each root from its nearest end. It reduces the worst degree exponent from 2(k−1) to 2 floor(k/2), without changing the coefficient injection or cells.

For the defect functional d(b,i;A) at root b and letter i, define J A by
```
(J A)[l,s] = A[k−1−l,s+1],
d(b,i;J A) = d(k−2−b,i+1;A).
```
Letter indices are cyclic, and N is even. For the equality, reversing the row index interchanges the two adjacent row entries, reversing the sign of their difference. Shifting every letter by one flips the even/odd sign, canceling that reversal, and leaves the cyclic distance unchanged. The distinguished term (upper row index at an even letter, lower at an odd letter) also maps to the distinguished term after these two operations.

Let S_b be the nonnegative even-only left shift in the [direct cone bridge](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/4bfc84e3cec04ce74ddb8ebaf9064ccb09126397/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DIRECT-ARITHMETIC-CONE-BRIDGE.md). Its defect is at most −1 at its own root and at most zero elsewhere. Its degree is P^(2(b+1))−1 per even letter. Thus J S_(k−2−b) is the right-hand shift for root b, with the same defect guarantees, and degree P^(2(k−1−b))−1 per odd letter. For each root select the cheaper of those shifts (either on a tie). Denote it by U_b. Applying h S_(r−1) + 2k sum_b U_b moves every unit cell into the zero-defect cone. The +2k perturbation budget and degree slab of width one are unchanged. The cross-root shift h S_(r−1) is still on the left since r ≤ k/2.

With m=floor(k/2), the total degree increments now satisfy
```
sum_s E_s <= Nk + (N/2) h P^(2r) + 2 Nk (25/24) P^(2m).
```
Each distance j occurs at most twice over the k−1 roots; each shift affects N/2 letters, and the geometric series is at most 25/24 of its largest term for P≥5.

Consequently the same normalized 1+theta bound follows whenever 2 floor(k/2)≤3r, n≥L^5 P^(3r), 0<theta≤1 and h≤50 Nk^2 log q, with L=Nk log(q)/theta. The earlier proof now uses (37/12 +25 L)/L^3≤1/2 for L≥8 in place of (49/24 +25 L)/L^3. This covers the previous rank-three r=1 obstruction and the balanced case k=6,r=2. It still does not cover arbitrary unbalanced ranks (for example k=4,r=1). The reflection identity was checked on 13,680 exact integer-scaled defect evaluations; the index and sign argument proves it for all even cycle lengths.

Scope: this improves the degree requirement of the direct dimension-to-volume comparison, still conditional on the published cone-volume identity. It does not establish the actual combined Hecke bound or an independent proof of RH. The remaining shortcut target is to clear the within-block defects without paying for the distance to an end, or bypass the cell translation entirely.
