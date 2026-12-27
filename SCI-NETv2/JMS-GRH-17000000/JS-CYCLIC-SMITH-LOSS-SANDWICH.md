# JShackleford / Miles — cyclic Smith-loss sandwich
2026-12-27 07:30 ET. Independent elementary linear-algebra lemma, with a conditional application to the candidate 17-grade Hecke construction. No independent RH proof or genuine principal-level matrix.

## Lemma
Let O be a discrete valuation ring with uniformizer pi. For an integral d-by-d matrix A, put C_j(A)=length_O(O^d/(A O^d+pi^j O^d)). If its ordered Smith exponents are s_1<=...<=s_d (infinity for zero factors), then
 C_j(A)=sum_i min(j,s_i)=min_{0<=k<=d}(v(I_k(A))+(d-k)j).
Here I_k is the ideal of k-minors, I_0=O. This includes rank-deficient matrices.

For any r composable square matrices A_0,...,A_(r-1) of the same size, P=A_(r-1)...A_0, and nonnegative integral j_i, write J=sum_i j_i. Then
 C_{min j_i}(P) <= sum_i C_{j_i}(A_i) <= C_J(P).
In particular C_j(P) <= sum_i C_j(A_i) <= C_{rj}(P).

Proof of the left inequality: on the finite-length O-module (O/pi^j)^d, for two endomorphisms A,B the image quotient im(A)/im(AB) is a quotient of coker B. The exact length identity for coker AB then gives C_j(AB)<=C_j(A)+C_j(B). Induct, and use monotonicity in j. Proof of the right inequality: Cauchy-Binet gives I_k(P) subset of product_i I_k(A_i); hence v(I_k(P))>=sum_i v(I_k(A_i)). Substitute in the minimum formula for C_J, and use min_k sum_i f_i(k)>=sum_i min_k f_i(k). No assumption of invertibility or noncancellation is needed.

## Candidate grade application and exact blocker
Suppose a genuine integral operator H respects a direct-sum grading indexed by Z/17 and shifts each grade by the same nonzero class. If all grade lattices have rank d, reorder the grades cyclically, and let A_i represent the transition from grade i to the next. The Smith-loss of H is the sum of the individual losses, because the target permutation is unimodular. Its full-cycle map P on any one grade is H^17 restricted to that grade. Thus
 C_j(P) <= C_j(H) <= C_(17j)(P).
The upper bound is a sufficient certificate for a budget C_j(H)<=L: it suffices to compute C_(17j)(P)<=L. The lower bound can rule out the proposed operator/budget when C_j(P)>L. If all A_i nonsingular, the ordinary determinant valuation of P equals the total ordinary determinant valuation of H, regardless of the target permutation sign.

Do not assume equal dimensions from a character grading alone. If d_i differ, the direct-sum rank deficit is at least sum_i max(0,d_(i+1)-d_i); therefore C_j(H)>=j times that quantity. This is an independent necessary screen before any cycle-product certificate. In a ramified finite coefficient extension, the source's p^j depth corresponds to uniformizer depth e*j and lengths must be divided by e to normalize valuations. Do not silently apply a discrete valuation proof to an uninstantiated nondiscrete coefficient ring.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, New/UpperBound/Divisibility/HeckeEdges.lean, gives the actual class-representative edge sum (heckeSplit_apply_rep) and the integral-coordinate identification (range_sourceFormOfValues). Those facts do not supply the genuine classes, their integral grading ranks, edge transports or actual coefficient matrices for this candidate. Specifically the next required inputs are a finite coefficient ring, actual principal-level class representatives, their 17 grade labels/ranks, and either exact normalized blocks A_i or an independently evaluated H^17 on one grade. No automatic equality of the 17 blocks is asserted. Building P explicitly from every dense block can cost more than separate reductions; its benefit is a single block certificate if the cycle action is independently accessible, not a demonstrated 17x speedup. Higher required precision can also make the upper bound too coarse.

## Validation and benchmark
39,366 exact inequalities on all 6,561 pairs of 2x2 matrices with entries 0,1,2 over the 3-adic valuation at three depths (10,064 strict upper, 2,683 strict lower); 3,000 exact comparisons on 300 synthetic 17-cycles, five depths; 243 enumerated finite images independently matched C_j. All passed. These fixtures check the lemma, not actual principal-level Hecke matrices.

The independent reconstructed benchmark remains 1048.26974 vs 2. The 07:00 conditional source remainder bound remains unchanged. No actual source grade dimensions or cycle product evaluated. Next focus: find genuine integral grade rank equality or derive the class-permutation transport through the determinant/norm character; if insufficient, record an exact input schema and treat the certificate as an alternate finite verification method, not proof.
