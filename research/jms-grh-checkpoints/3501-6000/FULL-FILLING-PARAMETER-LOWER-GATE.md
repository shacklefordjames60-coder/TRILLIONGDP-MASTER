# Full Filling parameter lower gate

Status: exact consequences of the pinned source hypotheses, not construction of a Filling instance, a concrete pairing, a new bound on the model grid, or an independent RH proof.

The [pinned Filling structure](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Unfolding/Setup.lean#L97-L146) distinguishes an arbitrary local example from one admitting the full Filling data. Let ρ be its hyperbolic-plane count, k the rank of the definite piece, f its number of infinite places, and rd its root discriminant. The fields of Filling require ρ≥10^5, k≥1000(2ρ+2)^9, f≥k, b≥(200fk·rd)^1000, and each level prime p_i≥b^10. A number field has rd≥1 since its absolute discriminant is a nonzero integer.

Consequently,
    k ≥ 512046081843243008645126451243008184320460800512000 > 5·10^50,
    f ≥ k,
    p_i ≥ (200 k²)^10000 > (5·10^103)^10000.
The last integer has 1,036,990 decimal digits: 5^10000 has 6,990 digits, followed by 1,030,000 zeroes. The lower gate therefore applies to **each** prime in a complete Filling record. Each prime must also have f chosen places, and the field degree is 2f since E is CM. A literal list of all chosen places, or a fully materialized matrix indexed by the complete data, is not a viable first reproduction target.

Arithmetic check: exact powers give the k integer displayed above and the decimal length of 5^10000. The result follows from the source inequalities; the exact lower endpoint need not be prime and no prime search was done.

Implication for the work: retain the smaller split examples as component or theorem tests. They cannot instantiate this full Filling structure, regardless of how well their determinant checks run. This does not bound the sizes of standalone local identities or all alternate RH approaches. For a source-matched replay, use a symbolic family with proofs of the Filling assumptions or a compressed data record plus selected certified local residues; state explicitly what remains conditional. A finite local replay would still not prove the full statement.
