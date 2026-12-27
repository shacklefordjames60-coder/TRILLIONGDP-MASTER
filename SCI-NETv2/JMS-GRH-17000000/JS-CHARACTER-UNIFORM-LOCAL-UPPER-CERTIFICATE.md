# JShackleford / Miles — character-uniform local upper certificate
2026-12-27 11:30 ET. Genuine source structural reduction under its admissible-level hypotheses; no independent global bound or RH proof.

Predecessor 8a7058394d038fbbfc877cdff21a15c48406c60e. Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: HeckeEdges.lean (HeckeEdges.rep_mul_edgeStep_eq, rationalPart_inv, eq_of_origin_eq_of_mem_parahoric); ElementaryDivisorTheorem.lean (EdgeCoordinates.surjective_origin_originBasisChange, exists_colengthDvd_range_pairingMap_mul_edgeRestriction and elementary_divisors).

## The quotient is itself a valid local edge-coordinate problem
Let z be the free central level scalar of order L=32 modulo the fine level K from 11:00. Set X0=X/<z>, choose rho_x integral above p for each orbit, and use rho_x z^i for its lifts i mod L. At p the z component is identity; z^L in K handles the wrap. For every terminus orbit x and parahoric flag b, the source edge factorization at layer zero has a unique origin (y,h) with y an orbit and h mod L:
 rho_x * edgeStep_b = gamma_e * rho_y z^h * u_e, u_e in K.
Commuting z^i with every factor gives the edge into (x,i) with origin (y,i+h), the *same* gamma_e, and a level factor differing at a wrap by z^L. Thus origin basis change g_e and rational-part inverse gamma_e^-1=g_e d^-1 beta_b^-1 from the source are unchanged along the orbit. This is stronger than global commutation of the sum; it is edgewise equivariance. The origin flag c(e) is also unchanged since it is the parahoric coset of the inverse transpose of g_e.

The source's origin/flag map on X×B is a bijection. It is equivariant for the free cyclic action on X and fixed flags B. Consequently the induced map
 (x,b) -> (y,c(e))
 on X0×B is a bijection: equality of two images lets us translate one edge by a unique power of z to make the original images equal; injectivity upstairs forces the quotient edges equal. Finite equal cardinality gives surjectivity. The terminus/flag map is the identity in the given coordinates.

Let a coefficient vector in the j-th character sector obey F(y,i)=chi_j(z)^i v_y. Restrict to terminus layer 0:
 (A_j v)_x = sum_{b∈B} chi_j(z)^h * A_e v_y,
where A_e is the actual local matrix with depth scaling and integral endpoint letter representations. The preceding checkpoint eliminated residual H for this p field family. The new multiplicative factor chi_j(z)^h is a unit of the integral coefficient ring and may be put directly into the transition component on singleton H. It does not change the origin/flag bijection or any local basis-change requirement. Changing orbit section by z^{t_x} replaces h by h+t_x−t_y, and gives integral diagonal conjugation by chi_j(z)^{t_x}. Therefore Smith loss is independent of the chosen section.

## A single local certificate suffices for all characters
The upstream ElementaryDivisorTheorem accepts *arbitrary invertible* edge transitions u_e on H and arbitrary valid endpoint coordinate bijections. Every quotient character operator just constructed is such an EdgeCoordinates instance, with H singleton and u_e=chi_j(z)^h. The same local certificate (C,S,Av and b,b' pairing weights of exists_isEdgeCondition, plus both endpoint deepForms bounds) is independent of j. For each sector the same source upper bound holds:
 C_J(A_j) <= (3*c_div + theta*J) dim(A_j)
 in the discrete p-normalized length realization under all source large-degree hypotheses. Summation recovers the full bound, without needing 32 separate local proofs. In fact the argument transfers to an independently established uniform improvement of that local certificate: prove it once, then use it for every sector, rather than reconstructing all weighted class matrices. This is the new proof-work reduction, not a new numerical upper constant. Matrix blocks can still differ: a character-specific computation alone does not certify the others.

## Replay and limitations
144 synthetic free cyclic graph covers (lengths 2,4,8,16; 2,3,5 base vertices; 2,3,4 flags); 1,440 base edges and 10,800 lifted edges checked for origin-flag bijection, 40,800 exact finite-field character-action comparisons, and 3,600 section-change conjugation comparisons, all consistent. These validate the abstract quotient identities only. The source-level argument avoids assuming any genuine class transport values, and the local upper certificate still depends on the pinned upstream result. No actual global admissible level, new independent local averaging certificate, proof of RH, or fresh Lean replay. Separate reconstructed benchmark stays 1048.26974 versus 2. Next mode of attack: identify the minimum remaining *local* certificate needed for a sharper uniform upper bound (exact deepForms distribution or local near-inverse/defect count), using genuine large-rank source parameters, without repeatedly checking all characters.
