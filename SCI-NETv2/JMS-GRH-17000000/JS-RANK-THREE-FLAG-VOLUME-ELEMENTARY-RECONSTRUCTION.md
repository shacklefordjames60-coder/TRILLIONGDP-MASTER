# JS — elementary rank-three cyclic flag-volume reconstruction

Status: source-inspired self-contained derivation of the rank-three geometric volume identity, using elementary determinant, sorting, change of variables and finite counting. Not a fresh Lean replay, not a proof of the dimension-to-volume transfer and not an independent RH proof. The independently reconstructed numerical transfer stays 1048.26974 vs 2.

Reference for the route (not an imported theorem in the derivation below): lsernau/grh-lean pinned 72fead102f663d5c7a407964a13dc0cf9d977207, grh/src/New/UpperBound/ElementaryDivisors/PieriCone.lean; preceding source specialization 4a5a34aa1a0322ed165dc15e77aabe69b3925a37.

## Definitions

Let P>1, N positive, q=P^N, and signs eps_j in {+1,-1} on a cyclic index j. Each block nu_j has three real coordinates. For a family sigma_j in S3 define
 L_sigma(nu)_(b,j)=eps_j(P*nu_(b,j+1)-nu_(sigma_j(b),j)).
Let B be the bounded nonnegative slab with each block sum in [D_j-1,D_j]. Let Omega be the image by L_id of the Pieri cone: for eps positive, P nu_(b+1,j+1)<=nu_(b,j); for eps negative, nu_(b+1,j)<=P nu_(b,j+1), for b=0,1.
We prove vol(Omega intersect B)/vol(B)=1/[(q+1)(q^2+q+1)] when vol(B)>0, or the equivalent cross-multiplied identity including zero-volume slabs.

## A. Determinants without large matrices

Drop the signs (absolute determinant unchanged). Eliminate the first N-1 block equations using coefficient P on the next block. The remaining equation at the cyclic return has matrix P I - P^(-(N-1)) H, where H permutes the three coordinates by the ordered product of the twists. The eliminated pivots contribute P^(3(N-1)), up to row permutation. Hence |det L_sigma|=|det(q I-H)|. A permutation cycle of length ell contributes q^ell-1 by expanding its cyclic determinant, so the possible absolute determinants are
 identity: (q-1)^3,
 transposition: (q-1)(q^2-1),
 3-cycle: q^3-1.
In particular all are nonzero. No enumeration of the 3N-dimensional determinant is necessary.

## B. Signed local indicator

At a point nu satisfying the required block degree intervals, define M_j(i,b)=1 if eps_j(P nu_(b,j+1)-nu_(i,j))>0, else 0. The signed sum of all families whose L_sigma(nu) is strictly positive is exactly product_j det M_j by determinant expansion.
Sort every nu_j decreasingly. The associated row and column permutation signs occur twice in the cyclic product and cancel. In the sorted coordinates the positive-step matrix (or its transpose for the plus sign) is a matrix of nested 1/0 rows comparing two decreasing triples x and y. Its determinant is 1 exactly when x_0>y_0>=x_1>y_1>=x_2>y_2, and 0 otherwise: any zero row or repeated nested row makes determinant zero, while the distinct nonzero row lengths must be 3,2,1 and give a triangular matrix with diagonal ones. Thus the local determinants test strict positive steps and the two adjacent interlacing inequalities. For eps positive choose x=P nu_(j+1), y=nu_j; for eps negative reverse their roles. This is precisely the sorted Pieri condition.
The sorted family is the unique rearrangement contributing a positive step in Omega, since strict step positivity and the Pieri condition force the coordinates of every rearranged block strictly decreasing. At ties there is no qualifying rearrangement. The same degree intervals hold under any permutation. Therefore the signed indicator sum is equal pointwise to the number of rearrangements whose identity steps lie in Omega intersect B and are strictly positive.

## C. Integrate and collapse the cyclic product

For each rearrangement the change-of-variables integral on the left is vol(Omega intersect B)/(q-1)^3. There are 6^N rearrangements. For each twist the corresponding integral on the right is vol(B)/|det L_sigma| times sign(product sigma). Coordinate-zero walls have measure zero; the slab is bounded and all maps invertible, so the finite integrals exist. Fix the ordered product H. Each H occurs 6^(N-1) times: choose all but one twist and solve for the remaining one.
Divide by the common 6^(N-1) factor:
 vol(Omega intersect B) = vol(B)*(q-1)^3/6 *
 [1/(q-1)^3 - 3/((q-1)(q^2-1)) + 2/(q^3-1)].
Exact rational simplification gives the claimed ratio. At q=5^400 this replaces a 6^400-term conceptual expansion with three conjugacy-class terms. It does not enumerate lattice points and does not bound finite-field dimension on its own.

## D. Verification and limits

42336 sorted-triple interlacing determinant comparisons, including equal coordinates and negative entries, for P=2,3,5 and each sign; 4662 direct exact Bareiss determinant comparisons for every cyclic twist sequence of N=1..4 at P=2,3,5 (including the non-alternating wrap in odd lengths, which is harmless for this identity); 101 exact rational class-sum comparisons, including q=5^400. Total 47099; zero failures in corrected final run. The first trial used reversed permutation composition and failed; the final test uses H=sigma0 composed with sigma1 ... (consistent with the recurrence). These fixtures check the algebra, not numerical quadrature of a small volume.

The geometric identity is now reconstructible on the page without invoking PieriCone's theorem, although the proof route is inspired by that source. The genuine unresolved independent step is DefectCount.lean's dimension-to-volume inequality: relating all-Levi-translate polynomial restrictions to a family of independent lattice functions, amplification, and asymptotic slab counting. Next inspect finrank_defectConditions_mul_pow_le and its prerequisites, and seek one self-contained rank-three injection or a weaker dimension estimate. No change to the independent full-grid number.
