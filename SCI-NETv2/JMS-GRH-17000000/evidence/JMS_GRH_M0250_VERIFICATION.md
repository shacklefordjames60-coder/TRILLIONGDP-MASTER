# JMS-GRH-17000000 | M0.250 verification and release evidence
Project originator: James Marcelle Shackelford | TrillionGDP.
Verification date: December 2, 2026. Project status: NOT_CERTIFIED.

## Observed repository replay
- Source: [TRILLIONGDP-MASTER at 27e2d682](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/27e2d682d956580d4b067915a69146936a08b692), SCI-NETv2/JMS-GRH-17000000.
- Python 3.12.16, Linux: `python -m unittest discover -s tests -v` on the exact GitHub snapshot ran 596 cases: 594 ordinary passes, 2 expected failures, 0 unexpected failures or errors.
- The five M0.225 fixture blobs matched their declared pins; the eight provenance tests and nine M0.191 tests passed. Both M0.250 suites ran.
- Tested existing `patches/M0238_LEGACY_COUNT_VALIDATION.patch` in a separate copy. This branch contains the tested change. All 596 tests then passed with no expected or unexpected failures. This patch checks count types and multiplicities, not mathematical completeness. The default branch was not modified.
- Master structural audit: PASS, 8 gates, 40 requirements, 16 obligations, 0 approved gates, 0 certified artifacts, authorization disabled.

## Separate upstream formal proof
The [pinned external Lean release](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207), credited to Levent Alpöge with Claude, includes classical RH for zeta and the zero-line result in the critical strip for Dirichlet L-functions across all positive moduli and characters. It also states right-half nonvanishing with the principal-character pole exception and a primitive-character corollary. Its five theorem declarations do not cover arbitrary Hecke or automorphic L-functions.

- [Andrew Sutherland's MIT verification](https://klein.mit.edu/~drew/shortgrh/) reports fresh builds, statement and axiom comparison, and acceptance by multiple kernels on Lean 4.35.0 with Mathlib at 56a005855ea17e0b0958f73ec801ae140b0a1679.
- [Michael Rubinstein's Waterloo verification](https://mrubinst.github.io/grh-lean-compact-check/) reports 794/794 compact modules compiled and replayed, plus comparator acceptance.
- [Carlos Toledo's independent audit](https://github.com/leanprover-community/riemann-hypothesis/issues/8747) reports independent statement comparison and a machine-checked bridge to Dirichlet-series definitions. The checks trust the kernel, Mathlib, and propext, Classical.choice, and Quot.sound.
- The [Clay Mathematics Institute](https://www.claymath.org/millennium/riemann-hypothesis/) still lists RH as active. Independent machine checking and Clay recognition are separate.
- The project fixture bytes were verified and the theorem scope was compared with the public replay records. No local Lean build or replay was performed. This does not establish the project's own cumulant proof path, universal GRH, or project certification.

## What remains
Review the M0.238 patch as a separate change; keep the upstream proof credited and separate from project evidence. Obtain an independent project reviewer and the required authenticated release approvals. No production workload, gate opening, Xi evaluation, or certification was performed here.

## Evidence hashes (SHA-256)
9e4f41fe5a365f85df024ebee3e77178e7b4160576e964843e2311cf8da98a69  remote-anchor/repo.tgz
a7b2cad9256cac5862eefa3624c50b3dc7056658d0528359a616da0ce061b228  m0250_github_exact.log
f65e4c71184abcc84d17b6f9671881cae09a185094f3434eaa52cfcc4c561349  m0250_patch_candidate.log
c47d00bda89c1681d920c12a7da0219fa41e92f4b8e858191bf1d61a473a884e  m0250_patch_audit.json
b1820b0458558e6ee068b2310730faecbd594c275671cc33d9fe658d072bb2c0  patches/M0238_LEGACY_COUNT_VALIDATION.patch
