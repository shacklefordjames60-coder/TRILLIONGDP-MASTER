# JMS-GRH-17000000 — CERT-50 to CERT-200 Decillion, Revision B

Research attribution: JShackleford. Checkpoint range: 5e34–2e35. Checkpoint labels are research progression identifiers, not counts of executed artifacts.

**Status: NOT RH/GRH CERTIFIED.** No new zero exclusion. Independent gates 0/8. Inherited level-110 closure remains unresolved.

## Revision B
- JS-LEW-001: replaces triangular endpoint difference tables with two linear coefficient recurrences.
- JS-NRG-001: nested resonance guards and deterministic candidate-count upper bounds.
- JS-EIC-001: explicit endpoint-input conditioning bound; up to 695 binary bits of absolute input accuracy under the conservative model.

For S = sum z^k f_k, k=0,...,L-1, q<L, set c=z/(1-z), C=c^q, D=(1-z)^(-q). The endpoint approximation is sum_{k<q}(l_k f_k - z^L r_k f_{L-1-k}), with the same omitted remainder as Revision A.

Left: l_0=1-(-1)^q C; l_k=z l_{k-1}-C(-1)^(q-k) binom(q,k).

Right: r_{q-1}=-D(-1)^q; r_{k-1}=z r_k-D(-1)^k binom(q,k).

For nested guards with C0 blocks, rejection bounds B_i and tier costs u_i, a sufficient upper proxy is C0*u_1 + sum_i B_i max(0,u_{i+1}-u_i).

For exact weights and phases, weight amplification <= 2(2/g)^q. With g=2^-e, endpoint error <= 2^-(57+q(e+1)) suffices for the inherited 2^-48 global input-error allocation.

## Recorded local verification
| Metric | Result |
|---|---:|
| Parent manifest hashes | 8/8 |
| Parent arithmetic assertions replayed | 4,192 |
| New exact arithmetic assertions | 64,853 |
| New interval assertions | 64 |
| Parameter evaluations | 24,104 |
| Direct-reference terms | 6,144 |
| Largest block cross-checked | 8,589,934,592 indices |
| New archive manifest | 7/7 |
| Revision A workload proxy | 3,588,023,503 |
| Revision B workload proxy | 2,197,390,847 |
| Endpoint upper count | 43,413,974 |
| Required global nonlinear sample count | 14,932,746,366,249 (not evaluated) |

The model counts arithmetic units, not measured execution time. Largest block checks compare two forms of the same truncated identity, not direct enumeration. Low-precision near-resonance tests failed width qualification at 100, 180 and 190 decimal digits; 200, 220 and 260 passed. The global rounding qualification remains incomplete.

## Reproduction and provenance
The original local archive is JShackleford_CERT_200000000Oc_REV_B.zip (SHA-256 9e94403deff52ffde200009dd95ee1483bf0dda1a2c8f026f6c895ba37582496). Its archived SHA256SUMS is recorded separately; it refers to the original ZIP contents, not to this GitHub publication summary. The arithmetic verifier requires the Revision A ZIP in its parent directory. The interval regression uses mpmath. No claim of formal or independent certification. The target condition Q=integral |zeta(.94+it) exp(-A_N(.94+it))-1|^2 dmu < 1.9985e-12 remains unverified; N=2^40.

Classical background: NIST DLMF 2.10 (https://dlmf.nist.gov/2.10). Project naming does not imply historical priority over classical mathematics.
