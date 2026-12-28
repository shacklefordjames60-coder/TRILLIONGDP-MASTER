# JShackleford / Miles — explicit one-edge rational transport at exceptional p=535919

Dec 27 19:30 ET. This is a concrete algebraic transport factor for the candidate field, conditional on source-admissible level data and the prior grade certificate. It is not an instantiated full source level, a genuine global weighted pairing, fresh Lean replay, or independent RH proof. Reconstructed benchmark remains 1048.26974 vs 2.

Pinned source lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207: UpperBound/Divisibility/HeckeEdges.lean (edgeStep, HeckeEdges, nonempty_heckeEdges, h_edge); Lib/Adelic/Unitary/Defs.lean stdSpace (J=1). Predecessors 8e86420ecf5400ca79e956475b29683391b30dfc (full marked orbit, H singleton), 33aa6210880ccc54145be70173c365b6c2113d47 (17-grade descent). This constructs one rational edge factor without enumerating global classes.

## Explicit norm-one uniformizer ratio

Let p=535919, q=36960=2q0, u²=-9239, alpha=324261+133865u in F_(p²). Work in the small subfield E'=Q(u,zeta_q) of E. The existing candidate has q1=q0*T with T=2^s*3^c, s>=1. The degree [E':Q]=15360. The prime p is unramified and inert in Q(u). Since p≡18479 mod36960 and has order two modulo q, the residue degree in E' is 2. In E the full residue degree is T (from the existing -p order-T identity and p≡-1 mod q0, so p has order T for even T). Consequently both E' and E have 7680 primes above p; each E' prime has exactly one prime above it in E. This is unramified extension.

Define c=zeta_q-(324261+133865u) and z=c/bar(c). The chosen prime l' of E' has the reduction zeta_q -> alpha, u -> u; this is a single prime, since the simultaneous conjugate pair of embeddings is its Frobenius orbit. The only roots of c=0 at any prime above p have exactly these two conjugate residue embeddings, since zeta_q is fixed by the image of u. Thus c is a unit at every other prime over p. In particular bar(c) at l' reduces to alpha^(-1)-(324261-133865u)=2alpha^(-1), because alpha^p=-alpha^(-1). It is a unit and l' differs from bar(l').

Exact arithmetic mod p²=287209174561:
  alpha^36960 = 199908505381 + 170562652778 u
              = 1 + p*(373020+318262u).
This is not 1 mod p². The order of alpha modulo p is exactly 36960 (power and all five distinct prime-divisor exclusions checked). The derivative of X^q-1 is a unit, so Hensel lifting gives zeta_q under this place as
  alpha + p*delta mod p²,
  delta=227194+456699u.
Direct multiplication confirms this lift has qth power 1 mod p². Therefore v_l'(c)=1, not merely >=1. The normalized z/p residue is
  delta * alpha / 2 = 23499+353243u (nonzero).
So z*bar(z)=1 exactly, v_l(z)=1, v_bar(l)(z)=-1, and v_w(z)=0 for every other w|p in the full E. No approximation at other rational primes is required; rational elements are allowed to have finitely many nonintegral components away from p.

## Construct an edge factor with only two named classes

Source stdSpace has Gram matrix identity. For the source Hecke index r<k set gamma=diag(z I_r,I_(k-r)). It is a rational point of that exact unitary group. Take terminus x=[1], representative rho_x=1 and use the identity coset representative beta=1 at l. Put d=diag(p I_r,I_(k-r)) and h=ofSplitPlace(l,d), then y=[h] and rho_y=gamma^(-1) h. At l the first block of rho_y is p/z, an integral unit; at bar(l) it is its conjugate inverse. At every other w|p gamma is integral invertible and h is identity. Thus rho_y is integralAbove p, as required in HeckeEdges. The exact source factorisation is
  rho_x * ofSplitPlace(edgeStep(1,1)) = gamma * rho_y * 1.
The origin basis-change is g=diag((p/z) I_r,I_(k-r)), integral invertible at l; rationalPart_inv is g d^(-1) for beta=1. If the quotient's arbitrary representative of the identity coset is beta in the parahoric, h_beta=h*ofSplitPlace(d^(-1) beta d); the extra factor is in maxCompactAt l subset K, so the same rational part and representative work, with that K-factor and the corresponding origin-basis change.

The prior 17-grade argument ensures x != y when r not divisible by 17 and the grade-transfer certificate applies (all p primes in the degree-eight field are conjugate, hence the nonzero projection at one transfers to every one). Thus we may fix these two representatives consistently and extend to arbitrary representatives of all remaining classes, provided the source K really satisfies admissibility. This is a symbolic choice of two class points, not a global class list or claimed actual numerical K. The actual source full mark is one of the two conjugate primes; if it picks the other, exchange z for its inverse.

## Weighted coefficient consequence

With H singleton from the full-mark arithmetic, the edge contribution in the identity-coset gauge is diagonal in monomial indices: the rational part is diagonal and the symmetric powers act diagonally. If h_t is the number of variables among the first r at the t-th marked place in a degree-a monomial, then the scaled coefficient has valuation
  a T/2 - sum_even h_t + sum_odd h_t
= sum_even (a-h_t) + sum_odd h_t.
This follows from v_l(z)=1, v_bar(l)(z)=-1, the conjugate embedding in h_edge and scaling aT/2; each even letter contributes a-h_t and each odd letter contributes h_t. It is the exact depth profile of THIS edge. It guarantees a unit coefficient for each degree-zero choice, e.g. put all even degrees in the first block and all odd degrees in the second block. Other edges into this same class can still cancel or mix this contribution. No unit claim for the full Hecke matrix or global Gram determinant follows.

Verification: eight exact root, Frobenius and order checks plus explicit p² Hensel reconstruction and nonzero normalized unit. All pass, in two-coordinate modular arithmetic. An element of the small field and a rank-r diagonal matrix replace a search over arbitrary rational unitary matrices for this one edge. No actual elapsed-time or whole-matrix speedup is claimed. This construction is reusable for norm-one prime-local transport with explicit residue-degree and Hensel certificates.

Next: preserve the same two class representatives and examine a second edge (or its reverse) and its interference in depth-zero coordinates; use a compatible weighted sum, not a sum of independent nonzero terms. Need genuine admissible K, class representative/transport data for the other edges, and formal replay before any independent RH claim.
