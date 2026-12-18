# Source-level port plan — not kernel checked

Pinned upstream leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5.

1. In JetExponent.lean retain h_sum, h_count and h_predicted before h_losses. Prove the strengthened valuation lemma with loss 5fa/(mp). Keep original theorem as corollary if useful.
2. In MarkedPrimes.lean strengthen the transfer plus low-column estimate to 2fa/(mp) plus the existing valuation credit. Verify the polynomial scale bounds in Magnitudes.lean rather than assuming them in a formal proof.
3. In LocalDivisibility.lean use the stronger single-lift loss, separate the two collision cases, and repeat the full-mark and prime-power source argument with new epsilon_p. Keep the previously refined independent source-colength bound; the two budgets are not interchangeable. Leave the level-prime branch unchanged.
4. Define the revised finite-support gain exponent floor(G_p-epsilon_p) and rational scalar. Prove its p-adic valuation and archimedean log estimates. Reprove normalizedPoincare integrality for all allowed twists and embeddings; transport source restriction, index and complex range results. No use of the old scalar's integrality result as if it applied to the new scalar.
5. Establish the elementary weighted prime bound and combine the retained row, source and lower-height budgets with the completion-sensitive comparison. Verify the endpoint rational certificates and the monotonicity of the scaled positive expressions.
6. Audit all imported arithmetic hypotheses and axioms. Selmer representation and simultaneous twist constructions remain independently unresolved. No Lean/Lake run or upstream patch was performed.
