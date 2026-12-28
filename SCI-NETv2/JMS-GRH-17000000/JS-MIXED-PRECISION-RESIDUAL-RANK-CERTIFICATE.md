# JS — mixed-precision residual rank certificate after cyclic contraction extraction

Dec 27 23:00 ET. Extends c4e3bc4a31c1482bcbe2066594c6c032b8f8c890 and pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. A general DVR lemma and conditional source-interface application. No genuine global weighted Hecke matrix or formal replay. Separate numerical benchmark remains 1048.26974 vs 2.

## 1. Exact splitting, including singular matrices and finite precision

Let R be a DVR, uniformizer p, residue field F, and H an n-by-n integral operator. Let C be the integral unitriangular cyclic-contraction basis of the preceding checkpoint. Each column of H C has guaranteed divisibility p^d_i, with d_i the sum of its contraction exponents. Define the normalized integral matrix A by H C = A D, D=diag(p^d_i). For invertible H over Frac(R), v(det H)=sum_i d_i+v(det A), without a cancellation assumption. This also identifies the precise residual certificate needed; a lower profile alone cannot be subtracted from an unrelated upper bound.

For precision J, put R_J=R/(p^J), U_J=im(D mod p^J)=direct sum_i p^d_i R_J. Write L_J(H)=length_R coker(H mod p^J)=sum of truncated Smith exponents, including J for a zero invariant factor. Exact sequence gives
  L_J(H)=sum_i min(J,d_i)+length_R(ker(A mod p^J) intersect U_J).
Indeed the image of H equals A(U_J); its length is length(U_J) minus the intersection length. This formula is true even with a singular matrix. Put residual E_J equal to the intersection term. Since p^max(d_i)R_J^n <= U_J <= p^min(d_i)R_J^n,
  L_max(0,J-max d)(A) <= E_J <= L_max(0,J-min d)(A).
This comparison uses multiplication by p^m to identify a truncated module with p^m R_J; it does not assume Smith exponents add individually.

## 2. Weighted residue-field rank rather than full high-precision elimination

Active columns are I_J={i:d_i<J}. Choose P_J a maximal subset with independent columns of A mod p, greedily processing active indices in order of increasing d_i. This is a vector matroid: the greedy choice maximizes sum_(i in P_J)(J-d_i), since these nonnegative weights decrease with d_i. Equivalently the pivot count up to each depth equals the rank of the corresponding prefix, and summation by layers proves the weighted optimum.

Independence modulo p implies the selected columns have a unit minor and form a split injection over R_J. Project the residual kernel intersect U_J onto the coordinates outside P_J. The projection is injective because a vector supported on P_J with image zero must vanish. The target has length sum_(i in I_J outside P_J)(J-d_i). Conversely any relation of the active columns modulo p gives an element of the residual kernel by multiplying its lifted vector by p^(J-1), which lies in U_J. Hence
  |I_J|-|P_J| <= E_J <= sum_(i in I_J outside P_J)(J-d_i).
In particular E_J=0 iff the active columns are independent modulo p. This is a necessary-and-sufficient residue-field saturation criterion at a chosen precision, not merely an implication. The first precision at which the guaranteed shifts cease to give the whole truncated profile is one plus the smallest depth threshold where the normalized prefix has a nontrivial dependence.

The residual upper bound can be intersected with the previous sandwich upper bound if both are available for the SAME normalized A. If the normalized residue matrix has full column rank globally, then the Smith invariants of H are exactly the explicit d_i (up to sorting); if not, do not claim this. A weighted-rank certificate at a small J needs only normalized active columns, not all columns nor all p-adic digits. In the source application this still requires exact divided edge residues, including the sum over incoming edges; computing the original H mod p alone cannot recover A on positive-depth columns.

## 3. Finite exact validation and operation-count consequence

Exhaustive 2x2 integer matrices with entries 0..p²-1, p=2 or3, shifts 0..3 per column, precision J=1..4: 436,288 cases. Direct two-by-two Smith calculation uses the minimum entry valuation and (when nonzero) the determinant valuation, with zero determinant handled separately. All mixed precision sandwiches and determinant comparisons pass (168,280 unsaturated nonzero determinant cases; 32,832 singular cases). All 436,288 weighted greedy choices equal exhaustive independent-subset maximum. The active-rank saturation equivalence holds in all cases (335,438 true equalities). Weighted residue upper bound is strictly better than the uniform residual upper bound in 53,776 cases; it is exact in 393,986. These are finite arithmetic fixtures, not a full-grid or source-data measurement. The DVR proof is general, conditional on the integral source factorization already described.

Theoretical elimination cost at one precision: with m active columns and rank r, incremental residue-field elimination takes O(n*m*r) field operations and O(n*r) pivot storage, versus dense n-by-n elimination O(n^3) ring operations and O(n²) storage. This does not price computing the divided edge residues. A single ordered scan can certify all prefixes through a chosen maximum precision; inactive columns are omitted. Reusable for delayed-column lattice matrices, mixed precision certificates, and weighted rank selection. No actual source runtime measured.

Next mode: construct residue action on the first active normalized columns via divided contractions (D_p rho(g) B_s)/p, and use exact unit-minor or all-coset separation on these weighted prefixes. The existing separator tests selected primitive residues, not every divided column. Until genuine normalized edge sums are available, no change to reconstructed 1048.26974 vs target 2 or independent RH status.
