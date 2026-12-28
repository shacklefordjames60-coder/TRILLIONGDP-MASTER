# JShackleford CMIE — inverse-free principal-level denominator certificate

Dec 28 10:30 ET. Returns to the unresolved pairing/denominator interface after the exceptional-prime index aggregate. Source-dependent algebraic reduction, not genuine numerical twist data, independent RH proof, or fresh Lean replay. Separate reconstructed benchmark 1048.26974 versus target 2 is unchanged.

## Source interface and scope

Read src/New/OneLift/LiftVolumeHeight.lean lines 141–183 at leanprover-community/riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5 (same reference as TWIST-NUMERATOR-TRANSPORT.md, enumerating the comparison operator and its norm-ratio relation). In transported good-form bases, the compressed comparison matrix is H_theta^{-1} N_theta, with Gram H_theta and N_theta=rho_theta N_1 under the source comparison identity. This does not establish that the transported basis is integral: for actual clearing, both the target lattice and the coordinates of the actual numerator must be supplied consistently. No assumption that there is a common integral lattice across twists.

## Inverse-free exact clearing criterion

Over a discretely valued coefficient field K with valuation ring R, uniformizer pi, and v(pi)=1, let H be an invertible d-by-d Gram matrix, N a d-by-d numerator matrix, both in the actual relevant compatible lattice coordinates. Multiply BOTH matrices by the same pi^s to make H',N' integral (preserves H^{-1}N). Let t=v(det H'), known exactly. For integer e>=0 form the full-rank integral column module

 L_e = H'R^d + pi^e N'R^d.

Define delta_e=t-v(I_d([H' | pi^e N'])), where v(I_d) is the minimum valuation of all maximal minors (including det H'). Because H'R^d is contained in L_e, delta_e is exactly length_R(L_e/H'R^d), not a surrogate for determinant comparison. Consequently:
 - pi^e H^{-1}N integral iff delta_e=0.
 - If the Smith slopes of H^{-1}N are s_i (allow +infinity for zero directions), then delta_e=sum_i max(0,-s_i-e).
 - delta_e-delta_(e+1) counts slopes below -e. The smallest clearing exponent is min{e>=0: delta_e=0}; it is at most delta_0 and at most t once H',N' are integral.

Proof: applying (H')^{-1} sends L_e/H'R^d to (R^d+pi^e H^{-1}N R^d)/R^d; integral invertible row/column transformations in the Smith decomposition identify the length as the sum. For the independent index expression, the maximal-minor determinantal ideal of the full-row-rank matrix generates the determinant ideal of L_e by Smith normal form. Additivity of lengths gives the difference. No need to compute H^{-1}, trust numeric inverse residuals, or evaluate separate inverse matrices for every twist.

For the actual local problem this certifies only the stated scalar clearing of the compressed matrix; any additional integrality, projection, or basis transport obligations in the source must separately be verified. If valuation is normalized by v(p)=1 rather than v(pi)=1, convert by the ramification index.

## Smaller exact witness

If t is already certified, the inclusion test requires only checking that the augmented maximal-minor ideal vanishes mod pi^t, not determining every higher valuation: det H' has valuation t. (For t=0 integrality follows immediately.) Finite H' and N' residues mod pi^t suffice for this test, provided the exact t and the common lattice basis are independently established. The needed ideal can be found by valuation-aware row/column elimination on the d-by-2d augmented matrix instead of enumerating binom(2d,d) minors; standard dense elimination takes O(d^3) ring operations, with coefficient precision and bit complexity still relevant. Because the predicate is monotone, a binary search uses at most ceil(log2(t+1)) decisions in [0,t]. A single Smith calculation on the correctly represented quotient may be cheaper for the entire profile. This is an alternative certificate route, not a claim of speedup over an already optimized genuine local solver.

For each allowed twist, use the paired conjugate valuation of rho_theta from the earlier note to transport N_1; a unit scalar is immaterial to the generated column module, but the twist-specific H_theta and certified basis remain necessary. Negative valuations must be accommodated in the common scalar s before testing.

## Model validation

17,360 exact integer-matrix examples (positive-definite symmetric 2x2 H, p=2,3,5,7, varied integral N), 46,080 determinant-ideal comparisons. 12,770 examples had a nonzero clearing exponent. Direct adjugate formula e=max(0,v(det H)-min v(adj(H)N)) and first zero deficit agreed in every case; deficit bounds also passed. Zero violations. These are local model fixtures, NOT actual Hecke or twist values.

Next concrete request remains one lift index j, a principal-level prime, an admissible twist, an integral lattice basis, exact t for its suitably scaled Gram matrix, and compatible numerator residues mod pi^t. This narrows the data requirement compared with an exact inverse or full characteristic polynomial of the compressed map. Without those artifacts there is no genuine pairing result; do not confuse synthetic checks or the pinned theorem with an independent proof.