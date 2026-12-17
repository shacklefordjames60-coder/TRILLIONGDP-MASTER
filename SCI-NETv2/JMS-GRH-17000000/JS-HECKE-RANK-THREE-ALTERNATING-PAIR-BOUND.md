# JShackleford CMIE: retain the neighboring margin on alternating edges

The [adjacent depth bound](JS-HECKE-RANK-THREE-NEIGHBOR-DEPTH-COUPLING.md) gives x_k + 2 e_j/P ≤ L0 after discarding a positive term. Since 2t_j+Pa_j≥x_j, the full inequality also requires x_k+x_j/P²+2e_j/P≤L0. The following alternating-edge count keeps part of this additional condition without enumerating whole cycles.

Reindex as in the adjacent-depth checkpoint so each state comprises the nonnegative t,a at one slot and the depth e at the preceding slot. Its support is x=t+Pa≤L(e)=floor(L0−2e/P); its upper weight is W(e)=PK+n−Pe+1. Let C be the total weight of these states. For an integer X≥1, set R=floor(X/P²). Define A as the weight of states with x≥X and B as the weight of states with L(e)−R<x≤L(e). If the state immediately preceding a B-state is an A-state, then x_k+x_j/P² ≥ x_k+R > L(e_k), which violates the retained inequality since the left hand side is at least the integer L(e_k)+1 after replacing x_j/P² by R. Thus an ordered pair with the retained edge has total weight at most C²−AB.

When N is divisible by four, the N/2 odd slots can be split into N/4 consecutive disjoint ordered pairs. Dropping the other edges is valid for an upper bound, so the sector-and-layer sum is at most (C²−AB)^(N/4). Compute A and B by replacing H(L(e)) in C with H(L(e))−H(min(L(e),X−1)) or H(L(e))−H(L(e)−R), respectively, taking H=0 for negative cutoffs. All sums remain piecewise cubic on residue classes of e modulo P².

At P=5, N=400, n=5^100, with X=floor(n/10), exact summation and integer comparison give 0.028456≤AB/C²<0.028457 and 0.055744≤(C²−AB)^100/C^200<0.055745. The new bound is roughly 18 times smaller than the previous small-prime certificate, but still above the target 2. These are comparisons of upper bounds, not lower bounds on the actual space.

**Next mode of attack:** replace the excluded rectangle with the full adjacent inequality in a transfer calculation, then test whether the extra constraints suffice. No independent RH proof or Lean replay.
