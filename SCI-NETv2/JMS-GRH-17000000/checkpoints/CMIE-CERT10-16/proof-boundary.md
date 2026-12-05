# CERT12–14: theorem correspondence and universal obstruction

## Finite lemma (classical proof; Lean draft uncompiled)
Given a nonzero degree-d real polynomial and d+1 ordered nonpositive rational points of alternating strict signs, continuity gives a root in each open interval. The d intervals are disjoint and negative. A degree-d complex polynomial has at most d roots with multiplicity, so these exhaust the complex root multiset, and each root is simple. `FiniteRootTheorem.lean` formalizes the same implication with a real restriction and explicit bridge to a complex polynomial. It has not been elaborated or kernel checked. `AxiomAudit.lean` requests the transitive axioms of all seven draft declarations. The exact theorem signatures were compared against published Mathlib documentation, which may not match the pinned version.

## CERT13 dependency boundary
The existing project's pinned upstream record specifies Lean v4.35.0 and Mathlib commit 56a005855ea17e0b0958f73ec801ae140b0a1679, plus eight transitive package revisions. `expected-lean-dependencies.json` copies these expected revisions. This is a proposed lock for the new proof, not a verified dependency build. `verify_lean.sh` fails on a dependency mismatch. Reviewers must inspect source, cache provenance, toolchain binaries, build logs and actual `#print axioms` output. No `sorry`, `admit` or new `axiom` declaration in the drafts is intentional; lexical checks are not transitive axiom checks. No proof that the original moment enclosures are valid follows from the finite lemma.

## CERT14: why finite tests cannot close the universal step
Write the normalized entire function as H(z)=sum gamma_k z^k/k!, and J(d,n)(z)=sum binom(d,k) gamma_(n+k) z^k. The identities

    d/dz J(d+1,n) = (d+1) J(d,n+1)

and iterated differentiation imply that real-rootedness of every unshifted J(D,0) would imply real-rootedness for every shifted J(d,n) with D=d+n. This is a valid reduction to unbounded unshifted degree, not a proof of the remaining condition. A fixed-degree eventual hyperbolicity theorem only supplies a cutoff depending on degree; it does not cover every degree and shift.

More sharply, let M exceed all indices in a finite dataset. Keep every gamma_k for k<=M unchanged. Define gamma_(M+1)=1, gamma_(M+2)=1, gamma_(M+3)=2, and gamma_k=1/k! for k>M+3. The resulting entire function has order at most 1/2, since its tail is sum z^k/(k!)^2, and it agrees with the original on all recorded finite configurations. Yet J(2,M+1)=1+2z+2z^2 has discriminant -4, and is not hyperbolic. This construction is NOT a counterexample to the Hecke kernel, because it changes the coefficient sequence; it proves that finite coefficient evidence and an order bound alone cannot imply the universal criterion. An argument using the full eta/Hecke analytic structure remains necessary.

References for theorem names and scope:
- https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Order/IntermediateValue.html
- https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Polynomial/Roots.html
- Griffin, Ono, Rolen, Zagier, Jensen polynomials for the Riemann zeta function and other sequences, https://arxiv.org/abs/1902.07321 (fixed-degree asymptotics, not a universal RH proof).
