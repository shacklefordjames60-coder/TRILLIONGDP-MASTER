# JShackleford CMIE: grouping competitors in one separation slot

Refines the [digit-budget separation test](JS-GENUINE-HECKE-DIGIT-BUDGET-SEPARATION.md). This is an exact conditional criterion, not a count of the marked fiber.

At a usable letter let U be the retained subspace and W_i the competitor subspaces. A single slot can kill an entire group G while remaining nonzero on U if and only if U is not contained in W_G = sum_{i in G} W_i. Necessity follows because a linear form killing every W_i kills their span. For sufficiency, take a vector of U outside W_G, choose a functional taking value 1 on its image in the quotient, and pull it back. In coordinates this is the rank test

    rank([basis(W_G) | basis(U)]) > rank(basis(W_G)).

Thus the slot budgets are budgets on groups rather than individual competitors. It suffices to cover the competitors by letter-assigned groups passing this test, using at most s_p(a) groups for that letter. The previous digit-product functional then kills every competitor, including multiple underlying terms with the same non-retained image. An uncovered competitor whose image equals the retained image at every usable letter cannot be separated with this test.

Two exact extremes clarify where not to spend effort. If all competing images at one letter lie in a hyperplane not containing U, one slot handles all of them, regardless of multiplicity. Conversely, if U and the distinct W_i are hyperplanes of one common container S, any two distinct W_i span S and therefore contain U in their sum. That letter cannot group two distinct images, although duplicate images still share a slot. The common-container branch of the [adjacency gate](JS-GENUINE-HECKE-PAIRWISE-ADJACENCY-GATE.md) therefore calls for a different letter or a different functional if the distinct-image budget is exceeded.

Next genuine input: the retained and distinct competitor spans at each eligible letter. No new Hecke bound or independent proof follows without those spans and the original tensor-image hypotheses.