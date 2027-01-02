# JMS-GRH-17000000 — Checkpoints 55001–60000
JShackleford project attribution | NOT_CERTIFIED
Separate research ledger. Exact simultaneous spectra of the existing standalone trivial-weight definite U(2) operators over Q(i), at inert principal level 7. Not an instantiated marked master Hecke operator.

## Reproduction
Run node verify.cjs, using the preceding u2_2027_35001_55000/results.json (optional explicit input path), and compare parsed JSON with results.json. Input read at commit 06f84fd2c58b2bc8c56ef3c5f2a1f5ca2b51d619, blob 62246032450f6b1017efde6660c4320a1bd20cbc. Exact BigInt arithmetic; initial exploratory floating-point eigenvalues were used only to select candidate polynomial roots, not as certificates. Executed in a JavaScript runtime before commit; no independent CI or Lean replay.

## Exact spectral method
Let T_p be the chosen split-place operator and T_p^t the conjugate-place operator, for p=5,13,17. Verify normality and pairwise commutation including adjoints, then form S_p=T_p T_p^t and B_p=(T_p+T_p^t)^2. For each symmetric generator verify an annihilating polynomial with distinct integer roots and construct rational spectral projectors by Lagrange interpolation. Verify each projector's idempotence, eigenvalue identity, positive integer trace/rank and resolution of identity. Products of these commuting projectors yield joint rational blocks; verify vanishing of empty intersections, mutual orthogonality, symmetry, idempotence, joint eigenvalue identities and completeness.
On each of the seven nonzero joint blocks P, find an anchor T_a with (T_a)^2 P=h P for nonzero rational h and trace(T_a P)=0, and verify exact proportionality T_j P=r_j T_a P. Thus each block splits over C into equal-dimensional eigenspaces with eigenvalue triples ±sqrt(h)*(r_5,r_13,r_17). Explicit complex projectors are (P ± T_a P/sqrt(h))/2. This gives exact simultaneous spectra, not just singular values. All rational projector numerator matrices and their primitive common denominators are preserved.

| One eigenvalue triple (T5,T13,T17) | Multiplicity of each of the two opposite triples | Rational block denominator |
|---|---:|---:|
| (0,4i,6i) | 7 | 6 |
| (i sqrt(2),-3i sqrt(2),i sqrt(2)) | 6 | 14 |
| (sqrt(2),3 sqrt(2),sqrt(2)) | 6 | 42 |
| (2 sqrt(2),0,-sqrt(2)) | 6 | 42 |
| (3i,-2i,3i) | 8 | 42 |
| (3,2,3) | 8 | 42 |
| (6,14,18) | 1 | 42 |

The 14 simultaneous complex eigenspaces account for all 84 dimensions.

## Character obstruction and normalized bound
For a level representative g in U(2,F_49/F_7), chi(g)=det(g)^4 in {+1,-1} (identify residue 6 with -1). It descends to the left cosets because the Gaussian monomial stabilizer has determinant a fourth root of unity. Exact verification on all 84 classes gives sum chi=0 and T_p chi=-(p+1)chi, while the constant vector has eigenvalue +(p+1). The rational projector on this two-dimensional character block is (11^t+chi chi^t)/84, where 1 denotes the all-ones column. In particular removing only the constant vector leaves exact operator norms 6,14,18 on the 83-dimensional complement, contradicting a blanket unnormalized bound 2 in this standalone model.
On the 82-dimensional orthogonal complement of both characters the exact squared operator norms are 9,18,36, respectively. Thus unnormalized norms 3,sqrt(18),6 still exceed 2, whereas norms after division by sqrt(p) are 3/sqrt(5),sqrt(18/13),6/sqrt(17), each below 2 (certified by integer comparisons). This is a finite standalone normalized bound, NOT a universal Ramanujan theorem or an equivalence to the historical master bound. The level-3 matrices were also replayed exactly.

## Recorded work
5000 consecutive checkpoint blocks partition 2018812 actual scalar assertions (including repeated matrix entry identities and zero-intersection certificates), all passed. Cumulative recorded checks 1065146+2018812=3083958. Counts overlap earlier phases and are not independent theorems or a proof-completion metric. See results.json for category counts, exact projectors, determinant-character values and checkpoint assertion ranges.

## Remaining master obligations
The authentic marked arithmetic record D, its Hecke polynomial operator, projected-input and full pairing lattices, coefficient field and norm normalization remain uninstantiated. The original historical benchmark 1048.26974 versus 2 has not been reproduced or reduced. Standalone spectra cannot be transferred without the missing correspondence. No new arithmetic marked scalar, independent RH/GRH proof, gate change, deployment, CI or Lean replay, or main-branch merge.
