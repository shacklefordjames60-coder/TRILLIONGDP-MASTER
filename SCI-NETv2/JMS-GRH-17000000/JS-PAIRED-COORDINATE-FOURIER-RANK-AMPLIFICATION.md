# JS — paired-coordinate Fourier rank amplification inside each defect digit label

Dec 28 05:30 ET. Extends bb791de72d8b61d2c57e973e04ce5e1c74648f28 (full-support extreme Levi row and central digit rank floor), d540939114574d124aa6925c9d11f416c4c4455d (digit projection within source precision margin). New conditional lower bound on local projected row rank, not a genuine complete source matrix or independent RH proof. Reconstructed benchmark 1048.26974 vs 2 remains unchanged.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: TwistingData.lean twisted letter and defect predicates, ElementaryDivisorTheorem.lean primitive pairing and defect condition. Use candidate odd p, P=p, T=2h, q=p^T, degree a, threshold H=9kc, c=5k²T², both Levi block sizes at least two.

## 1. Parametrize a whole family of full-support extreme rows

In a Levi block of size m, partition its coordinates into g_m=floor(m/2) nonempty groups, pairs and one triple when m is odd. Choose fixed nonzero coefficients v_i^0 in each group summing to zero (1,-1 for pairs, 1,1,-2 for triples). For arbitrary z_g in F_q^*, put v_i=v_i^0 z_(group i). This vector is nonzero at every coordinate and its sum is zero. Choose u=(1,...,1). The preceding checkpoint's basis-completion proof gives an invertible block g whose desired even output row is u and desired odd inverse-transpose row is v, for every choice of z.

For an eligible fixed Levi block multidegree, choose the same extreme forbidden monomial beta* as in the preceding checkpoint. Its row value on an input alpha is
  c_alpha * product_(groups g) z_g ^ B_g(alpha),
  B_g(alpha)=sum_(s odd) p^s sum_(i in g) alpha_(i,s) mod(q-1),
where c_alpha is a nonzero product of the fixed v_i^0 conjugates. The even coefficients are all one. This identity is exact because every variable factor must map to the one selected coordinate in that block. For two blocks use independent z parameters. Every such row belongs to the local forbidden-row module.

In one fixed exact multidegree/Teichmueller/first-digit label, project the row onto the good monomials as before. The rank of the family so obtained is exactly the number of distinct group-key vectors B_g on those monomials: columns with the same key are scalar multiples, and distinct multiplicative characters of (F_q^*)^(number groups) are independent over F_q by character orthogonality (q-1 is a unit). The lifted digit projection from 02:00 gives the same row constraints within the source margin; we do NOT assert integral rank beyond that precision. This strengthens the old "one row per nonempty good label" to a count of distinct grouped odd-degree residues, without enumerating all g matrices.

## 2. Construct p^(hD) distinct characters in EACH central digit label

For each block m choose a donor coordinate not the distinguished defect coordinate, in one donor group. In every other group choose a recipient coordinate also not the distinguished one (groups have size at least two). Let D_m=g_m-1 and D=D_r+D_(k-r). For a=source degree define
  Lnew = max(H+1, max_(m=r,k-r) [m(p-1)+D_m p²(p-1)]).
Take each first-block degree d_s in [Lnew,a-Lnew]. Both block totals satisfy all these slack conditions, and every multidegree is eligible by H+1. Start from any feasible first-digit label. Keep the distinguished exponents equal to their least digits in each letter, and put all remaining multiples of p on the donor coordinate, as in 05:00. Thus each initial block monomial is good and each donor has at least D_m p²(p-1) extra degree available.

For each adjacent even/odd letter pair s=2j,s+1 and each recipient group choose t_(g,j) in {0,...,p-1}. Within the block transfer from donor to that group's chosen recipient:
  even letter s: p² t_(g,j);
  odd letter s+1: p t_(g,j).
All exponents stay nonnegative by the donor slack. These changes preserve block degree and first exponent digits (multiples of p); also preserve EVERY Teichmueller character exactly, not merely modulo q-1, since the signed change is p^s*p²*t - p^(s+1)*p*t=0. Distinguished coordinates remain unchanged, hence the good defect bound still holds. Thus for each initial least-digit label all constructed monomials lie in a single common good torus refinement.

For a recipient group, the grouped odd-degree character increment is
  Delta B_g = sum_(j=0..h-1) p^(2j+2) t_(g,j) mod(q-1).
Since p^T=1 mod(q-1), this is a cyclic permutation of an ordinary base-p number whose nonzero digits occur only in EVEN positions. It lies strictly below q-1 in its canonical representative (all odd positions zero). Distinct tuples cannot collide. The keys for recipient groups record independent choices, donor-key changes being determined by their negatives. The two blocks also have independent character keys. Hence rank in that label >= p^(hD). This is valid including D_m=0.

The strengthened total local floor is therefore
  dim U_digit >= (a-2Lnew+1)^T * p^((k-2)T + hD),
assuming a>=2Lnew. In the candidate r=18 and k>=2r, D>=16, so the extra factor is at least p^(8T) relative to the previous one-row-per-label count over the same central rectangle. This factor is an algebraic amplification of a rank FLOOR, not a factor improvement of the source UPPER loss bound. The enlarged Lnew may remove other multidegrees; independently retain any earlier certified contribution only without double-counting. Compare |G|-this floor with the existing source bound by taking the minimum where compatible.

## 3. Validation and limitation

106,954 exact simultaneous transfer/key patterns across 34 small p,T,m configurations; 4,447,690 digit, fixed-coordinate and nonnegativity comparisons, all consistent. The character-key injection and row-span equality follow from the general algebraic arguments, not from extrapolation of fixtures. For actual source parameters the exponent a is extremely large, and the residual dimension may dwarf even this lower bound. No genuine numerical d_j profile, measured runtime, or independent proof exists from this result. Reuse: finite Fourier rank certificates in twisted symmetric powers, algebraic digit/torus-preserving transfers, projected defect constraints. Next try higher p-adic transfer digits with a carry-free mixed-radix schedule, or quantify the proportion of uncovered labels and compare the true source upper loss budget, rather than assume a huge absolute factor closes it.
