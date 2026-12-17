# JShackleford CMIE: exact counting of the leftover support cannot suffice

The [reverse swap bound](JS-HECKE-RANK-THREE-EVEN-SWAP-CLOSURE.md) removed the growing factor in a fixed admissible rank-three case, but left a constant above 2. This checkpoint proves that refining the count of the same leftover monomials cannot close the gap. A new rank constraint is necessary.

Keep P=p=2^61−1, N=20, n=P^5, q=P^20, and the previously used cutoff h=486000. The old pivot set covers columns if some even complement δ_s is at most m_s−K, with K=K'_e. We construct columns outside this pivot set that satisfy every boundary-defect condition on both the identity and the swapped monomial. We do not assert that any of the coordinate monomials lies in the full Levi-compatible space.

## Independent choices in each odd-to-even pair

At the odd letter j, choose the outside degree t_j in [1,floor(31n/(32P))]. Put z=δ_j, the opposite exponent in the unswapped column. Use three disjoint bands for z: [ceil(n/32),floor(n/4)], (floor(n/4),floor(n/2)], and (floor(n/2),floor(3n/4)]. Write b=1/4,1/2,3/4 for the respective upper endpoints as fractions of n.

At the following even letter s, choose the block degree m_s in [ceil(2n/P²),floor((31/32−b)n/P)]. Independently choose the selected exponent y_s in [0,floor(31n/(32P²))]. The complement is δ_s=m_s−y_s, so δ_s>m_s−K because K≥n/P². Every degree choice and exponent is valid. Under the swap the selected even exponent is δ_s, and the opposite odd exponent becomes n−t_j−z.

## Every selected column survives both support tests

At any letter the selected exponent is at most n/P under either orientation. At a target letter i, the previous letter has normalized weight slightly greater than 1/P, and all other normalized weights sum to less than 1/[P(P−1)]. Positive contributions from these other letters are therefore at most n/[P²(P−1)].

* At an odd letter, under either orientation, the previous even difference of selected minus opposite exponents is at most −n+2n/P, while the distinguished exponent is at most 31n/(32P). Thus the defect is at most −n/(32P)+2n/P²+n/[P²(P−1)]<0.
* At an even letter under the swap, the previous odd difference is at most −(1−b)n+2n/P, while the distinguished exponent is at most (31/32−b)n/P. The same negative bound follows.
* At an even letter under the identity, the previous odd difference is at most −n/32+n/P. The distinguished exponent is at most n/P², giving the same negative upper bound.

Hence neither the support tests nor the old pivots eliminate this family.

## Exact lower count

In a single pair, multiply the number of choices for the odd outside degree and even selected exponent by the sum, over the three bands, of (number of odd opposite exponents) × (number of even block degrees). The ten disjoint pairs can be chosen independently. Multiplying the resulting tenth power by q²+q+1, then dividing by binomial(n+2,2)^20, gives a normalized count strictly between 8 and 16 by exact integer arithmetic. The allowed bound is 2. This lower bound is on the number of leftover columns, not the dimension of the kernel.

**Research decision:** stop trying to squeeze the constant by exactly counting this same support after these pivots. The simplest next route is to find a shear equation that mixes and eliminates some of these specific columns. No independent RH proof or Lean certification.
