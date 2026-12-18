# Source-level formalization plan (not kernel checked)
Pinned upstream 7debf309b516d638efd26ab3da8f8975bae00ac5.
1. Retain exact factorization mass in FitTwistsExist.lean; prove the factorial AM-GM bound and sharper interval product scale inequality. Keep the original clearingBound and regular-family quantifiers.
2. Propagate the explicit denominator budget through comparison operator compression, twisted Hecke values, and LongForms.lean. Use r=k+m-1 and the exact m^2/x factor; preserve signed main terms.
3. In MainInequality.lean retain checkpoint-1000 coverage and index and the revised normalization/height budgets only after their proofs. Verify the rational endpoint certificate and casts.
4. Treat sublinear support as an open theorem: prove genuine local denominator control for all excluded primes, including both principal-level primes. Do not infer it from a truncated proxy or twist coprimality. Preserve all embeddings and admissible twists. Even a support theorem leaves other linear-log costs.
5. Compile with Lean, inspect imported axioms, and reproduce genuine automorphic hypotheses. No kernel run performed and no new zero exclusion.
