# JS — homogeneous deep-order interpolation obstruction

Dec 28 08:00 ET. Continues 6e1169e0f7832c7a3c51070d8828587d5b622ff1 (exact parity mean). New impossibility theorem for a RESTRICTED alternative source interpolation chart, not an obstruction to RH, the complete source theorem, or arbitrary deep forms. Reconstructed benchmark remains 1048.26974 vs 2. No fresh Lean replay.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, Depth.lean: prod_deepOrder_le, entryCoeff, lowPowerForms, mem_lowPowerForms, exists_le_weight_of_mem_deepForms. The source uses a rectangular cross-block unipotent chart with matched pairs and extra dense columns. It requires the low-power linear forms at EVERY target letter to span the chart coordinates; the product of the orders cannot exceed the point count. We ask whether raising all cheap orders uniformly, using a different support graph, can improve the depth bound.

## 1. Universal rank loss from overlapping row and column stars

Let first block size r and second block size b=k-r. Let G be any nonempty bipartite graph of allowed chart entries between them, e=|G|. There are q^e chart points over the residue field, q=P^N. Set a homogeneous deep order P^h_e on EVERY even-letter deep variable (there are b), and P^h_o on EVERY odd-letter deep variable (there are r); h_e,h_o positive integers. Shallow order 1. The source point-count condition is
 b h_e + r h_o <= 2e
 because half the N letters have each parity.

At a target letter i, write a_i for the number of low-power offsets j<h_e with i-j even, and c_i for the number j<h_o with i-j odd. Then a_even=ceil(h_e/2), a_odd=floor(h_e/2); c_even=floor(h_o/2), c_odd=ceil(h_o/2). The translated coefficient vectors from one even offset consist of column stars with a common row-coefficient vector u=(u_a) (Frobenius powers of generic shallow variables). Those from an odd offset consist of row stars with a common column-coefficient vector v=(v_c), including the irrelevant sign. All u_a,v_c are nonzero in the source fraction field.

If both a_i,c_i are positive, select one column-star vector family and one row-star vector family. Their spans intersect in the NONZERO vector supported on G with entry u_a v_c: take coefficients v_c on the column stars and u_a on the row stars. This uses the source factorized entryCoeff structure, not generic arbitrary unrelated coefficients per edge. Thus the rank at letter i is at most
 R_i <= b a_i + r c_i - 1_(a_i>0 and c_i>0).
This upper bound also holds for a sparse graph, and isolated vertices cannot invalidate it. It is a rank bound on the selected homogeneous family, not on arbitrary source row modules.

## 2. Cardinal budget makes every nontrivial homogeneous enhancement impossible

Summing over the two target parities gives
 R_even+R_odd <= b h_e + r h_o - J <= 2e-J,
 where J counts the parities in which both kinds of stars appear.
If h_e,h_o>=1 and either exceeds 1, then J>=1: for h_e>=2 and h_o>=1 both appear at odd target letters; for h_o>=2 and h_e>=1 both appear at even target letters. Therefore at least one target parity has rank strictly less than e. It fails the required full-span condition no matter what support graph is chosen. The argument applies even if some Frobenius coefficient vectors are linearly dependent.

If h_e=h_o=1, full span at even and odd letters requires e<=b and e<=r; product budget gives e>=(r+b)/2. Since r<=b this forces r=b=e. Full spans further require each row and column nonisolated, so G is a perfect matching. This is the trivial matched chart, not an improvement to the source's expensive-column/cheap-pair split.

For a complete bipartite chart a stronger exact identity holds. If U is the span of the even-offset coefficient vectors in K^r, V the span of odd-offset coefficient vectors in K^b, then the row space is U tensor K^b + K^r tensor V, with dimension rb-(r-dim U)(b-dim V). The common subspace is U tensor V. This gives an explicit deficit, e.g. r=b=18,h_e=h_o=18 at the full budget: both a_i,c_i=9, so rank <=324-81=243 at each parity, not 324. The balanced complete-chart uniform reallocation fails by at least 81 dimensions.

## 3. Validation and next direction

380,780 positive-order rectangular budget cases (r=2..18, r<=b<=50), all fail full spanning for both parities; 8,973 uniform pairs included. 770 finite-field tensor-rank matrix checks agree with the exact identity. Additional exhaustive nonempty support graphs for r=1..3, r<=b<=4: 17,479 graph/order budget cases; all 12,933 cases with a nontrivial exponent enhancement fail the necessary two-parity rank test. 91 trivial h_e=h_o=1 cases satisfy the crude count condition; only actual matchings have full rank. The general rank argument proves the restricted impossibility; numerical checks are algebraic fixtures, not full source operator data.

Conclusion: no homogeneous increase of both sides' strictly positive deep orders can pass this source interpolation proof, even by choosing a different sparse support graph. Preserve the actual nonuniform per-coordinate order allocation instead. Next study staggered per-coordinate order choices and their sparse chart incidence/independence, or genuinely different interpolation witnesses. Do not replace the established D_star bound with a conjectural better one. Reusable result: tensor intersection and bipartite weighted-star rank deficit under a cardinality budget.
