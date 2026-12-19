# JShackleford CMIE: an adjacency gate for the common-plane assumption

This is a conditional geometry check for [the projective-interpolation fallback](JS-GENUINE-HECKE-PROJECTIVE-CAPACITY.md), not a claim about the marked fiber. It needs only ambient subspace intersections, not the Hecke matrix.

Take distinct d-planes A and B in a finite family, assuming all distinct pairs meet in dimension d−1. Write K=A∩B and S=A+B. If every member contains K, the common-core hypothesis holds. Otherwise choose C not containing K. The hyperplanes A∩C and B∩C in C are distinct (otherwise their common hyperplane would be K). Their sum is C, so C is contained in S, and C∩K has dimension d−2. The same argument puts every member not containing K inside S. If D contains K but lies outside S, then D∩S=K, so D∩C=C∩K has dimension d−2: this contradicts pairwise adjacency. Thus the entire family is contained in S when the common-core hypothesis fails.

For actual data: first reject a pair meeting in dimension < d−1, then check K against the remaining planes and bound dim(sum U)−d for the projective digit budget. If the core test fails despite pairwise adjacency, the competing planes lie in a common (d+1)-space and their annihilators there are lines. That is a distinct conditional case. The earlier selector acts on symmetric powers of the original planes, so dual parameterization alone does not yield a selector on those factors.

No marked class representatives or actual edge intersections were supplied. No new bound, block calculation, or proof is claimed.