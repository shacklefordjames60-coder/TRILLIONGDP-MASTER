# Source-level port plan — not kernel checked
Pinned riemann-hypothesis 7debf309b516d638efd26ab3da8f8975bae00ac5; TauCeti 8da081f38942c3b2b4930ac863f772106d6ef9d8.
1. Retain the intermediate row theorem in Row/Sizes.lean before herr; preserve the existing theorem as corollary. Propagate the 78*f*m*b*log b bound through ArchimedeanSize.lean without modifying the diagram caps.
2. Retain explicit source and chain budgets from checkpoint 520. In normalization refine the logarithmic sum only, not allowedLoss or gainExponent. Prove the elementary decreasing-integral estimate. Optional BT route requires an independently verified formal Brun–Titchmarsh theorem; do not introduce an axiom as a proof.
3. Transport the new upper budget and existing H/I through MainInequality.lean and the explicit completion estimate. Verify the scale conditions, casts and quantifiers. Retain the original theorem wherever the refinement is unavailable.
4. Independent Selmer and automorphic arithmetic reconstruction remain unresolved. No upstream patch or kernel verification performed.
