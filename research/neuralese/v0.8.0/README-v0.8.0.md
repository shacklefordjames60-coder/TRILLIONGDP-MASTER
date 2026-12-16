# JS-NIP-001 v0.8.0 — JS-101–120
Research attribution: JShackleford. Offline, exact symbolic research.
101–110: variable schema, coefficient normalization, addition, multiplication, AST compilation, coefficient identity, partial derivatives, exact evaluation, direct evaluation and differential comparison.
111–120: relations, constraint compilation, satisfaction, finite domains, search budgets, differential truth, existential search, universal checking, witness verification and report.
284 tests passed (256 inherited + 28 new). 1681 finite points, 3362 expression comparisons for the binomial identity. Coefficient equality proves the supported integer-polynomial identity; finite constraint checks establish only their stated domain. No neural model training, external execution, database changes or production deployment. Graph and earlier communication modules remain unchanged.
Run: python -m unittest discover -v
