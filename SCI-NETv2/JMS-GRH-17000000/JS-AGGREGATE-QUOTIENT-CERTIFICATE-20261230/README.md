# JShackleford CMIE — direct quotient-kernel certificate verifier
Date: 2026-12-30. Status: abstract finite DVR verifier implemented and replayed. No genuine global Hecke witness; no independent RH proof; no changed benchmark.

## Pinned context
The latest branch checkpoint, https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/6fb4cb592e8cfade27f118c55304463f94e7e802 , establishes an individual-edge depth profile but explicitly lacks the common representative/transition data for an actual aggregate matrix. The prior abstract criterion is https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/6fb4cb592e8cfade27f118c55304463f94e7e802/SCI-NETv2/JMS-GRH-17000000/JS-AGGREGATE-HECKE-DEFECT-CRITERION.md . The source factorization d'ᵀ B d and endpoint bounds occur at https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L1080-L1142 . This note does not use that upstream colength theorem to claim independent proof.

## Certificate
Let R be a DVR with uniformizer p and residue F_p (implemented ring Z/p^(c+1)), B in Mat_n(R), c>=0, and s the desired upper bound on defect. Find columns of S,T of size n by j such that
    B S = p^c T (mod p^(c+1)), rank_Fp(T mod p) >= n−s.
Indeed the linear map F_p^n -> (p^c R^n + B R^n)/(B R^n + p^(c+1) R^n) sends v to p^c v. Its image is the c-th layer of the cokernel (equivalently use numerator p^c R^n+B R^n+p^(c+1)R^n). Each column of T lies in its kernel by the certificate equation. Rank-nullity yields defect <=s; diagonal Smith form identifies defect as the number of exponents >c, including zero diagonal positions. Thus a successful certificate controls exactly the relevant quotient, not merely rank of B modulo p or a single edge. For ramified coefficient rings the precision and residue model must be translated; this implementation handles only Z/p^(c+1).

This is a witness verification method, not a method to construct S,T for a genuine operator; it doesn't relieve the obligation to identify B and provenance. It does not need full Smith reduction, but matrix multiplication and rank verification remain expensive at large dimension. A compressed exact action/oracle and a verifiable basis or alternative aggregate proof are necessary for that scale. It is not an independent proof of the source near-inverse.

## Replay
Run python verify_certificate.py. Exhaustive two-dimensional models: p=2,c=0,1,2 and p=3,c=0,1. Independent enumeration of the image of each matrix identifies the exact finite quotient kernel; a basis is extracted and verified, incorrect tighter bounds and tampering checked. 11,010 matrices, 34,705 exact assertions and 11,005 tampered witnesses rejected. No genuine-source matrix was available. Example JSON format: p, c, B (rows), S and T (columns), allowed_defect. CLI returns false for provenance and RH proof even on algebraic pass.

## Next path
Request or extract exact normalized pairing action B at one required precision, with source/dual class labels, weighted transitions, endpoints and coefficient-ring normalization tied to a concrete admissible parameter record, or derive the needed aggregate quotient rank symbolically. Candidate edge generator inspected at the pinned branch is a source transformation with Lean typechecking/count proof pending, not a numerical fixture. The benchmark 1048.26974 vs target 2 remains unchanged. Do not represent this verifier as numerical progress toward a proven RH or restart redundant half-hour scans without actionable evidence.
