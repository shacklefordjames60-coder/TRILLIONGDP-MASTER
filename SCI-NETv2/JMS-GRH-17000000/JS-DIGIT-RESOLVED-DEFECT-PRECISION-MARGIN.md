# JS — digit-resolved defect constraints within the source precision margin

Dec 28 02:00 ET. Extends e6b25f80debfe98f6625dbac8ba54ba5ca01a2f1 (Teichmueller torus splitting and first-order principal units), 2764a64826441e8e3eb03eb29e2eac2b66cc1dc3 (forbidden-row quotient), dea3d8e560315bf5785a19dfbf3350af1461f160 (layer-resolved colength). Exact symbolic result conditional on the candidate source setup. No actual full local ranks, fresh Lean replay or independent RH proof. Separate benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, TwistingData.lean letterMatrix, polyAction, translatesIn, defectConditions; ElementaryDivisorTheorem.lean congruencePrecision, multinomialExponent, exists_isEdgeCondition, primitive near-inverse. Use candidate p=535919, N=T, P=p, unramified coefficient W with q=p^T then w=sqrt p. This specializes the source abstract valuation-ring argument.

## 1. Recover each letter's exponent digit by a Moore inverse

Choose an F_p basis omega_1,...,omega_T of the residue field F_q, with integral lifts. Let D_(i,j) denote the diagonal action of 1+p omega_j at coordinate i inside the Levi. On monomial alpha, its eigenvalue is
  1+p sum_s epsilon_s alpha_(i,s) omega_j^(p^s) mod p².
The Moore matrix M_(j,s)=omega_j^(p^s) is invertible over F_q. If its kernel were nonzero, a nonzero linearized polynomial of degree <=p^(T-1) would vanish on an F_p basis, hence on all q field elements, impossible. Let C=M^-1 and choose integral lifts of its entries. Define commuting diagonal matrices
  L_(i,s)=sum_j lift(C_(s,j))*(D_(i,j)-I).
Each L_(i,s) is coefficientwise divisible by p, and L_(i,s)/p mod p has eigenvalue epsilon_s alpha_(i,s) mod p, now in the PRIME field, not all F_q. This replaces an F_q-sized first-order character-class projection with a p-sized digit projection. N is the lifted compressed defect row module from 01:00; it is stable under every D_(i,j) and hence L_(i,s). Dividing by p itself need not preserve N, so do not assume cost-free splitting.

For digit tau in F_p use the integral polynomial product_(v in F_p, v!=tau)(L_(i,s)-p v I). It preserves N, has every entry divisible by p^(p-1), and after division its residue acts as -1 on the chosen digit and 0 on every other digit by derivative of X^p-X. Products of all chosen digit projectors therefore preserve N before division and recover the joint digit projection up to a fixed unit after division. Arbitrary higher-order errors in L do not affect the normalized projection.

## 2. Save two coordinates per letter, obey the actual source precision margin

Levi GL_r x GL_(k-r) preserves the degree in each block at each letter, an exact integral weight-space decomposition independent of the Teichmueller torus. In each fixed block-multidegree and torus character, one exponent digit per nonempty block is determined by the others and its degree. Thus at most (k-2)T digit projectors suffice. The cost in p-units is L=(k-2)T(p-1), or in w-units 2L.

The pinned source defines c0=multinomialExponent(k)=k²*T for P=p, c=5 T*c0=5 k² T², near scalar e=4 T*c0=4 k² T² in w-units. Hence c-e=k² T² and
  2L/(c-e)=2(k-2)(p-1)/(k² T) <= p/T.
In the explicit candidate T=2^7216*3^13, p<2^20, so this ratio is <2^-7196. For k>=2 all digit projections fit strictly within the source congruence margin, by an enormous factor. This is an actual symbolic comparison with the candidate scales; it does not price the computation of the Moore inverse or prove the remaining profile. For k=2 no coordinate digits need separating because the two block degrees already specify the exponents.

## 3. New stronger aggregate rank bound for every charged layer

Write U=bar N for the reduction of the compressed local row module; it already decomposes by exact Levi block multidegrees and Teichmueller character. Within each such block let P_tau be the normalized simultaneous residue digit projection from section 1. Define
  U_digit = direct sum_tau P_tau(U),
and sum independently across the existing exact blocks. U subset U_digit since the projections sum to identity; the dimension of U_digit is the SUM of ranks of the coordinate projections, not rank of their intersection. It is computable from the ordinary residue row module and digit labels if these can be represented.

For any lifting layer j<=e, and any h satisfying the source C-edge condition at remaining precision w^(c-j), every integral row in N pairs with h into w^(c-j). Apply the unnormalized product digit projector to a lifted row v of N; the result is still in N. Divide by p^L=w^(2L), whose valuation is strictly less than c-j (section 2). The resulting residue must pair to zero with bar h. Its residue is the chosen P_tau(bar v) up to a fixed unit. Therefore
  d_j <= |G| - dim_F U_digit, for every 0<=j<=e.
This improves the ordinary residue estimate |G|-dim U whenever projection rank increases, and applies over precisely the range of j entering the weighted primitive colength bound. It uses only the mod-p compressed row span, not the full w^c local constraint Smith matrix or all global class transitions. It is a rigorous sufficient rank upper certificate, not an assertion that U_digit has large enough actual rank. It does not require cost-free projection of an integral lattice or falsely equate different residue classes.

## 4. Finite checks and next acceleration target

In unramified degree-two models p=3,5,7 modulo p², 790 exact Moore-inverse digit coefficient checks and 14,491 normalized joint digit projector checks. Another 3,107 exact lifted-projector evaluations at higher precision with arbitrary p² errors all agree. In 3,300 prime-field row-space/label fixtures, sum of projected ranks never falls below ordinary rank, and strictly exceeds it in 2,686 cases. Five candidate-scale integer precision inequalities checked, T bit length 7237. These models do not produce the actual source modulo-p row space, nor a numerical benchmark improvement. The algebraic digit projection, degree conservation and source budget proofs are symbolic.

Next: derive an actual lower bound on dim U_digit from projected forbidden-to-good transvection rows. In characteristic p their coefficients obey the digitwise Lucas nonvanishing rule; fixed block degrees and first-order exponent labels may permit a counting argument. This is a much smaller target than a full weighted Hecke determinant. No measured actual runtime. Reuse: Moore interpolation, integral valuation-budgeted digit projections, compressed modular constraint ranks.
