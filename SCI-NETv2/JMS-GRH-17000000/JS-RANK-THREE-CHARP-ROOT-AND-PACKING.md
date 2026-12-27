# JS — characteristic-p root lemma and rank-three packing reconstruction

Status: source-inspired mathematical derivation on paper of the characteristic-p local dimension bridge for the abstract fixed rank-three defect space. The argument below does not invoke the upstream root/packing/dimension theorems as black boxes. It is not a fresh Lean replay, not a new genuine characteristic-zero Hecke witness, not an independently completed RH proof. Independent *numerical transfer* benchmark remains 1048.26974 vs 2.

Route identified from pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, RootLemma.lean and DefectCount.lean. Geometry reconstructed in JS-RANK-THREE-FLAG-VOLUME-ELEMENTARY-RECONSTRUCTION.md (58cae54ce1ba271914b49a169215522a096c6a41).

## 1. Elementary root lemma in a field

Work in K=F_q, q=P^N, P a power of p at least 5, N even. Fix two rows a,a' and a letter i. Write X_s for the root variable at lower height and Y_s for the one one unit higher (swap rows in odd letters); all other variables have arbitrary fixed heights. Let R_s=P^((s-i) mod N). A nonzero coefficient f_alpha of f is of minimum height H among every translate by the root SL2(F_q). Define A=sum_s R_s alpha(X_s), B=q alpha(Y_i)+sum_{s!=i} R_s alpha(Y_s). The defect is (B-A)/(q-1), directly from its defining weights.

Let t be an indeterminate, eps_s=-1 for parity matching i, +1 otherwise. Define a substitution U_t:
 at i: X_i -> t^q X_i, Y_i -> X_i;
 at s!=i: X_s -> t^(q R_s) X_s - eps_s t^R_s Y_s,
           Y_s -> Y_s - eps_s X_s;
 other variables fixed.
Take Phi(t) to be the coefficient of the monomial alpha with Y_i merged into X_i in U_t f.

Infinity weights: t has weight -1/q, X_s has original height plus R_s, Y_s retains original height. The main terms preserve heights (including the merge at i). For s!=i the two cross terms strictly raise height: X_s cross gains 1-R_s/q>0 and Y_s cross gains R_s-1>0. Thus the chosen merged coefficient has degree <=q A. Its coefficient at t^(q A) is f_alpha: the merge plus pole degree determines alpha, while any cross term would raise height above H. Hence Phi is nonzero.

At a finite field point t0, write t=t0+u and r_s=t0^R_s. Choose r in F_q with its i-th embedding equal to t0. The root matrix [[0,1],[-1,-r]] if i is even, or [[0,1],[-1,r]] if i is odd, acts with signs mu_X,mu_Y=+/-1 by X_s->mu_X Y_s and Y_s->mu_Y (X_s+eps_s r_s Y_s). For the shifted substitution composed with this matrix, the X_s image for s!=i is mu_X(Y_s-eps_s X_s); the Y_s image is mu_Y(u^(q R_s)X_s - eps_s u^R_s Y_s), because r_s^q=r_s. At i, the images are mu_X X_i, mu_Y u^q X_i. Give u weight 1/q, Y_s height minus R_s/q for s!=i, Y_i height minus 1, and X_s their original heights. Each resulting term has weight at least its input height: at s!=i, 1-R_s/q>=0 and R_s>=1; at i, the u^q factor restores the lost unit. Apply this substitution to the inverse root translate of f, whose minimum height is still >=H, to conclude that Phi(t0+u) has no term u^j for j<B. (The weight of the merged monomial times u^j is H-B/q+j/q.)

Phi has q distinct roots with multiplicity at least B. Elementary factor divisibility in K[t] gives qB<=deg Phi<=qA. Thus B<=A. This proves the desired nonpositive defect for every letter i. No general mixed-characteristic Gauss-filtration root theorem is required for this specialization.

## 2. Packing and coefficient injection for rank 3

Let S be the multihomogeneous degree-n subspace all of whose translates under L=GL1(F_q) x GL2(F_q) have boundary-root (0,1) defect <=3t0 at every letter, where t0>=8 is an integer (distinct from polynomial indeterminate t above). Put m=q^j. For each residue vector u in {0,...,m-1}^{3N}, let F_u be an arbitrary element of S. Pack
 G(x)=sum_u F_u(x^m) x^gamma(u),
 gamma_(b,s)=u_(b,s)+[b=0] m(3-floor(sum_b u_(b,s)/m)).
The exponents m beta+gamma(u) determine u by reduction mod m, then beta by subtraction. Hence the linear map is injective, with source dimension m^(3N) dim S. Each letter's gamma-degree is between 3m and 4m. Substitution x->x^m commutes with L because all matrix entries lie in F_q and m is a power of q, by the characteristic-p power identity. Thus every term of any translate of G has exponent m beta+eta where beta occurs in a translate of some F_u, and eta has degree between 3m and 4m per letter. The absolute defect of eta is <=8m from the explicit geometric sum of weights: local term <=4m, the weighted difference contributes at most 4m sum_{d=0}^{N-1}P^d/(q-1)=4m/(P-1) <=m. So (m beta+eta)/m has boundary defect <=3t0+8<=4t0 and its block degrees lie in [n+3,n+4].

Among all L translates of nonzero G choose a nonzero term of least height, height(b,s)=b for even s and -b for odd s. The preceding root lemma on rows (1,2) applies to the translate attaining this global minimum, so all its internal-root defects are <=0. The lower triangular subgroup of L acts on any variable by a nonzero multiple of itself plus terms of strictly higher height. Consequently a minimum-height coefficient in any translate is a nonzero multiple of the same coefficient in a translate by a representative of a left-coset decomposition L=B_L R. There are q+1 representatives, the projective-line count for the GL2 block. Thus that nonzero coefficient occurs at one of the q+1 representatives.

Shift sigma has row 0 equal to P^2-1 at even letters and zero elsewhere. From the defect formula its boundary defect equals -1 at even letters and -P at odd letters; internal-root defects are zero. It is nonnegative integral. Adding 4t0 sigma to the exponent divided by m makes it lie in the zero-defect cone in the nonnegative slab with upper block degrees D_s=n+4+4t0 sum_b sigma_(b,s). Since t0>=8, D_s<=n+4t0 P^2. Its coordinates are in m^-1 Z.

Read off each coefficient at the exponent m(y-4t0 sigma) for every such lattice point y and every one of the q+1 flag representatives (setting coordinates to zero if it is not an integer nonnegative exponent). The resulting linear coefficient map is injective: any nonzero family has the preceding nonzero coefficient, and y lies in the specified lattice point set. Therefore
 m^(3N) dim S <= (q+1) #[(m^-1 Z)^(3N) intersect cone intersect slab].
Take m=q^j -> infinity. The bounded polyhedron has boundary of measure zero (even if lower-dimensional), so normalized lattice point count converges to volume by Riemann sums. The independently reconstructed geometric identity cancels (q+1)(q^2+q+1). Since the parahoric index for rank 3 block 1 is q^2+q+1, and each 3-variable slab has volume <=(n+4t0 P^2)^2/2, conclude
  (q^2+q+1) dim S / binom(n+2,2)^N
   <= ((n+4t0 P^2)^2/(2 binom(n+2,2)))^N.

With P=5, N=400, n=5^100, t0=64800000, the preceding exact scalar checkpoint bounds the excess over 1 by 658*10^-60. The local abstract characteristic-p target <2 is thus reconstructible on paper by this source-inspired route. Independent formal review of the substitutions, coefficient map, and orientation is still necessary; no fresh proof-checker replay. No claim that it is the genuine characteristic-zero principal-level Hecke operator or that this settles RH.

Validation: 110272 exact finite comparisons, including 72576 residue-tag exponent uniqueness checks and scaled weight/shift identities at P=5,7,11,13 and even N=2..20. These are algebraic fixtures, not verification of the full polynomial-space dimension.

Next: check the characteristic-zero lifting interface and, separately, seek an independent version of the weighted near-inverse/pairing proof. The reusable result is a coefficient-selection and root-counting certificate for finite-field tensor representations, not a completed global theorem.
