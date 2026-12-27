# JShackleford / Miles — obstruction to uniformly increasing local deep orders
2026-12-27 noon ET. Independent elementary obstruction to a particular local interpolation shortcut in the pinned source, not an obstruction to RH.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, Depth.lean: entryRow/entryCol, entryCoeff, lowPowerForms, mem_lowPowerForms, prod_deepOrder_le, exists_le_weight_of_mem_deepForms. Predecessor c298c793c1ce5a2cb9aa390eaa86ff038b4506cb.

## Rank/cardinality test for a proposed extension
The source uses a square-zero shear A supported on positions in r rows and k-r columns. Its finite parameters y live in F_q at each of E positions, q=P^N. In the generic shallow-variable field, and at a fixed target Frobenius letter i, the low-power evaluation rows are formed by taking each deep variable v in letter s and 0<=j<e_v with s+j=i modulo N, where the proposed order of v is P^e_v. Write R_i for the number of such rows, retaining even repeated or zero rows in this count. Then
 sum_i R_i = sum_v e_v.
The source interpolation template requires two simultaneous facts: these rows span all E parameter coordinates at each i, and product_v P^e_v <= q^E. The first implies R_i>=E; the second gives sum_i R_i<=NE. Thus R_i=E for every i and the selected rows must actually be independent at every target letter. Adding redundant rows is not harmless: doing so spends the point-count budget before proving the vanishing-ideal step.

## A universal column/row dependence
At a given target letter i, suppose the selected rows contain one complete family from a fixed even source letter s_e and power j_e, and one complete family from a fixed odd source letter s_o and power j_o, with both s+j=i. For support S⊆{1..r}×{1..k-r}, the even family (indexed by columns b) has coefficients
 (C_b)_(a,c) = 1_{c=b} U_a,
where U_a is the powered generic shallow row variable. The odd family (indexed by rows a) has
 (R_a)_(c,b) = -1_{c=a} V_b,
where V_b is the powered generic shallow column variable. Signs can be absorbed if desired. Independently of S, in the generic coefficient field:
 sum_b V_b C_b + sum_a U_a R_a = 0.
The relation is nontrivial because U,V consist of nonzero variables. It holds for every support pattern, not just full rectangles. Therefore the selected families cannot be independent. In particular **all deep variable orders >=P² cannot work uniformly** in this one-shear, cardinality-tight template: for each target i the current letter (j=0) and previous letter (j=1) supply the two full parity families, since N is even. This remains true with the full r by (k-r) matrix support and arbitrary n. It rules out the tempting shortcut of replacing the source's small orders P on all special variables by larger uniform powers while retaining its span and point-cardinality proof.

The existing source uses a diagonal matching in the first 2r variables plus complete high-column supports, with deep orders P or P^(2r). The low orders exclude one parity's full family when needed, so this argument does not contradict the source. It does NOT rule out unequal orders, different point sets, a different multiplicity interpolation lemma, or a different approach to the actual weighted pairing. We have not identified a new certified upper constant. A useful next attempt is formulate sparse support/order choices as a rank-constrained allocation, where each target i has exactly E rows and no complete parity-family dependency, or abandon this template for another independently proved local bound.

Verification: exact generic relation above, independently checked on 864 finite sparse supports with nonzero coefficient fixtures and 11,652 coordinate equalities over F_101. These fixtures are tests of the symbolic relation, not a rank computation on actual source matrices. The no-uniform-improvement result applies to the proof architecture over the actual generic field. No enumerating massive q^E point sets is needed to reject this shortcut. Separate reconstructed benchmark 1048.26974 vs 2, unchanged; genuine local averaging/defect certificate and admissible global pairing remain unresolved, and no fresh Lean replay or independent RH proof.
