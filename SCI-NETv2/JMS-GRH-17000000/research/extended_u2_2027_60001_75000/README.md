# JMS-GRH-17000000 — Checkpoints 60001–75000
JShackleford project attribution | 2027-01-02 | NOT_CERTIFIED

## Reproduction and scope
Run node verify.cjs and compare parsed output with results.json. It consumes the previous standalone level-7 matrices (commit 06f84fd2c58b2bc8c56ef3c5f2a1f5ca2b51d619, blob 62246032450f6b1017efde6660c4320a1bd20cbc) and joint rational projectors (commit 73f4a3ffe7be4839b712c3859fc9222ce8675855, blob 4720dbfe1c734d462ff844df82dcb829ab02a00e). Executed before commit in JavaScript, not CI/Lean. Bounded Gaussian integer enumeration is exact using safe integer coordinates, Hensel root lifting and matrix certificates use BigInt where required. The numeric maxSquared fields are floating-point displays, not the proof. The exact values below follow from rational coefficients.

## Arithmetic expansion
Definite U(2) over Q(i), trivial weight, inert principal level 7, 84 classes. Eight further split rational primes 29,37,41,53,61,73,89,97; both places above each. Enumerate all norm-p^2 Gaussian columns, pair orthogonal eligible columns, check the local determinant valuation and image line. Every p+1 neighbor line has 32 global witnesses; reduction modulo 7 is independent of witness choice up to Gamma. Count lines, not witnesses. Each full matrix is independently checked by finite group membership, and adjoint and normality checks pass. 16 new 84x84 matrices, 112896 entries verified, 976 total neighbor lines across both places. Together with the previous level-7 matrices, 11 split rational primes, 22 level-7 matrices; plus 6 level-3 matrices = 28 standalone matrices across levels.

## Exact joint spectral extension
For each previous rational block P, its anchor A has A^2 P=hP and trace(AP)=0. Test T_p P=aP+bAP using exact rational trace-derived coefficients, then certify the identity entrywise. Every new operator satisfies this on all seven blocks, hence acts scalarly on the same 14 complex eigenspaces. This also implies pairwise commutation of all new operators. All a,b pairs here have at least one zero component. Thus squared eigenvalue magnitudes are exactly a^2+|h|b^2. The character modes have eigenvalues p+1 and chi(p+1), where the recorded sign varies with p.
Independently, with S=T_p T_p^t and P_char=(11^t+chi chi^t)/84, certify positive definiteness of
84*(4p I - S + (p+1)^2 P_char)
by exact Bareiss leading principal minors. All 84 leading minors are positive for each of the eight new primes. Thus on the character-free subspace, ||T_p/sqrt(p)||<2. This certificate does not depend on the exploratory numeric squared norms.
| p | det-character eigenvalue | exact character-free squared norm | normalized squared norm |
|---:|---:|---:|---:|
|29|30|64|64/29|
|37|38|100|100/37|
|41|-42|98|98/41|
|53|54|100|100/53|
|61|-62|64|64/61|
|73|-74|50|50/73|
|89|-90|225|225/89|
|97|-98|100|100/97|

All 56 rational block scalar identities passed (395136 entry comparisons). 672 positive leading minors and 1552432 exact Bareiss divisibility assertions. Total 2664241 recorded assertions partitioned into 15000 consecutive checkpoint blocks. Previous cumulative 3083958+2664241=5748199. These are repeated scalar matrix checks, not independent mathematical theorems, proof percentage, or independently certified master results.

## Source-admissibility gate
Re-read MARKED-PAIRING-INPUT-GATES.md from project commit 4afae4bfac33892f0129a9aff9fccc1c9d1fd1ca and upstream src/New/Reduction/Data/Existence.lean lines 694-733 at 7debf309b516d638efd26ab3da8f8975bae00ac5. The eventual existence theorem requires explicit Parameters P, arithmetic scales x,x1,b, ranks m,r and s with 2^s=m^22, sparse infinite places of E=K(zeta_q1), two distinct prescribed level primes and norm witness alpha, auxiliary N and norm witness beta, with the stated size and residue conditions. The theorem as read is not an instantiated numeric record. Our fixed rank-two, trivial-weight level-7 system is not a certified instance of these hypotheses. No actual marked arithmetic D, master coefficient field/basis, all-place pairing or master operator correspondence obtained.
The historical benchmark 1048.26974 versus 2 has not been reproduced or reduced. No independent RH/GRH proof, Lean replay, gate opening, deployment or main-branch merge. Next work should prioritize explicit admissible source input or a certified export from the source implementation over additional standalone prime samples.
