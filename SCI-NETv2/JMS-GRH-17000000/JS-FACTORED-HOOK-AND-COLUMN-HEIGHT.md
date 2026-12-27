# JShackleford / Miles — retain the individual determinant factorials and column lengths
2026-12-27 03:30 ET. Source-dependent symbolic refinement; no independent RH proof, genuine matrix, or fresh Lean replay.

Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: grh/src/Lib/GLn/SchurModule/WeylKernel.lean (fockPairing_tableauPoly_le, hookNumber_le, lines 87–134); New/OneLift/ComparisonOperator/LineCoordinates.lean (prod_sum_norm_sq_le_M_pow, exists_isHomogeneousOverEntries_smul_stackedDetProdCoords); FirstFactors.lean (firstFactorSize_sq_le_exp and its class-sum wrapper). Predecessor b8cf4803e016cd9a2037d5feee256404c4f0e4e0.

## Exact hook expansion bound
Let h_i be the column heights of the complementary diagram, d'=sum h_i<=d (d is the exact determinant degree in LineCoordinates). H is not an arbitrary denominator: its actual source definition is the Fock norm squared of the highest polynomial. The existing proof expands the product of minors into T=prod_i h_i! signed monomials. It bounds each Fock pairing of two monomials by d'! and then pads T<=d'! twice. Retain T instead:
  0<H<=d'! T² <= d^d h_max^(2d),
where h_max=max(1,max h_i), using h_i!<=h_max^h_i and d'<=d. This is an elementary consequence of the actual source expansion, not an appeal to an unverified hook-length identity. Empty degree gives H=1.
For the complementary diagram in LineCoordinates, h_max<=10m+1, from its own h_factor inequality for nonzero column counts. Thus 2log H<=2d log d+4d log(10m+1), removing the two inflated degree-factorial contributions. At x>=10^28, 10m+1<=21 sqrt(x)<=x. Use log(10m+1)<=log x<=B/10^12 <=10^-6 B and the prior log d<=1.001B. With d<=(10.001)m q_j, the hook contribution <=20.022042004 m q_j B, compared to the previous 60.066... bound.

## Retain column length instead of padding by M
The cleared matrix for a column of height h has R=r+11m+1 rows and (posRank(j)-h)+card(AddedIndex j) columns = N-h+2m, N=card(FirstFactorIndex j). Existing nonzero entries are bounded by M^4. Each squared column length is <=R M^8; the source then pads R<=M to bound it by M^9. Keep R. The existing determinant-to-Weyl norm inequality and the product norm argument can use the actual number of columns, with total d+2m q_j. In particular d+2m q_j<=(12.001)m q_j, and R<=x^6 from r<=3x^5, m<=2sqrt(x), x>=10^28. Thus log R+8log M<=176.001B, where log M<=22B and log x<=B/10^12 as before. Coordinate exponent <=2112.188001 m q_j B. No change to the set of small points or the kernel bound is asserted.

With q_j<=fb/3839, the existing other first-factor terms <=0.002fmbB and gluing <=0.04fmbB, the two revised contributions give
  first-factor + gluing <= [(20.022042004+2112.188001)/3839 + 0.002+0.04]fmbB
  <0.60 fmbB.
The prior cap was 0.68. Retain m²<=4x and the previous conditional paired-adjoint interface: replace 2.72faB by 2.40faB; separate +fa unchanged. With A=21/100000000 from the 02:30 checkpoint, the propagated conditional envelope becomes
  [(2.540593+(64/15)*A)/B+(16+26*A)/B²]/(1-4/B²) <= 2.541e-12
for B>=10^12 (monotonicity and endpoint cross multiplication). Former cap 2.861e-12: 11.18% tighter. Independent reconstructed benchmark unchanged, 1048.26974 vs target 2.

## Verification and next mode
Expanded the actual polynomial in finite small diagrams (heights 1..3, 0..4 copies each), combined signed monomials, computed exact Fock self-pairing sum c_alpha² prod alpha_i!, compared to both factorial caps and h_max bound: 125 diagrams, 10,325 collected terms, 375 inequality checks; 121 strict tighter factorial caps. Example columns two each of heights 1,2,3: d=12, T=144, H=179200. Improved bound 9932577177600 versus original (12!)³=109903340320478724096000000; these are loose upper bounds, not actual H. 304 additional exact scale and envelope comparisons. Symbolic derivation is not a finite proof of the full source; revised interfaces need formal replay and a new common integral witness selected with the refined estimate. The method is reusable for products of small determinants in exact coordinate certification. No genuine principal-level Hecke matrix available. Next: examine the actual degree distribution over lifts and the scale of the kernel's small-point set; any reduction in M^4 must preserve the source norm_map_le hypothesis rather than merely choose a smaller radius.
