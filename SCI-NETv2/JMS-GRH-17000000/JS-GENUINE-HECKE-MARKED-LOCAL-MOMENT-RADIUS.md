# JShackleford CMIE: a local moment radius for the marked scalar correspondence

Extends the [same-prime marked product trace argument](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/commit/ff17515f65ad018fd2407d89597e2002dba21cd9). Source-matched mathematical deduction, not Lean-checked.

Fix a root lattice L at each marked place over the same rational prime p. Prescribe a word of u forward (contracting) and v reverse (expanding) elementary Hecke steps, and use the same direction at each marked pair for each letter. At the end the actual local lattice L' at any one marked place lies in
    p^u L ⊂ L' ⊂ p^(−v) L.
This follows by induction: a forward step puts the next lattice between p times the current one and itself, a reverse step between the current one and p^(−1) times it. In particular, for two terminal local lattice tuples, a transporter h between them satisfies
    p^(u+v) h L ⊂ L  and  p^(u+v) h⁻¹ L ⊂ L
at each marked place. Indeed if L₁,L₂ are local terminals and hL₁=L₂, then h(p^u L) ⊂ hL₁=L₂ ⊂ p^(−v)L; reverse the indices for h⁻¹. At conjugate places the second inclusion ensures integrality of the corresponding first action. Outside the marked pairs all steps have trivial component.

Retain the chosen-level prime P=D.levelPrime 0. If two terminal tuples represent the same global class, the rational transporter γ has p^(u+v) tr(γ−I) integral at all finite places and divisible by P at all places over P, by exactly the chosen-level argument for one step. The nonzero norm obstruction now needs P>2 k p^(u+v). Then γ=I and the terminal tuples are equal. This is injectivity of **endpoints**, not of paths: locally distinct paths can and do end at the same lattice. The initial tuple itself belongs to the same interval, so the quotient path returns to its start exactly when the lifted local path returns.

In the [admissible scale hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Reduction/Data/AdmissibleData.lean#L112-L159) we can use P≥b^10, b≥x₁^100, k<x₁, p<x₁ and x₁>2. For u+v≤998 one has 2 k p^(u+v) < 2 x₁^999 < x₁^1000 ≤ b^10 ≤ P. This is a conservative lower bound on the injectivity radius in word length, not the largest possible radius. At a free level the rooted walk lifts step-by-step via the local coset choices; reversal is the transpose for unweighted counts. Consequently, for the scalar incidence C for one marked product step, the diagonal entries of (C C^T)^j, j≤499, are the local closed-walk counts. They do not depend on the global class of the root; for disjoint marked pairs the local counts factor.

The resulting exact scalar moments do not by themselves control the integral, weighted operator or determine its colength. No actual pairing determinant, improved project bound, or independent Riemann proof.
