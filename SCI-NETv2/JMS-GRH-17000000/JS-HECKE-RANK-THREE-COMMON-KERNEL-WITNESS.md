# JShackleford CMIE: an explicit common-kernel vector for the current probe families

Full rank on selected columns and independence among residual rows do not rule out a jointly surviving vector. This checkpoint constructs one in the genuine retained monomial support of the fixed admissible rank-three example. It vanishes on both the [old sparse probes](JS-HECKE-RANK-THREE-SPARSE-ODD-PROBES.md) and the [new frozen-pair probes and residuals](JS-HECKE-RANK-THREE-OFF-FIBER-RESIDUAL.md). It is a kernel vector of these **restricted** equations, not of the full Levi action.

## Construct an exact-weight finite difference

Use P=p=2^61−1, N=20, n=P^5, and U=floor(P²/8). For every neighboring odd-to-even pair (j,s) take outside degree 1 at j and block degree m_s=P²U at s. Set C=floor(n/2). Independently choose x_s in [0,U] and use complement exponents
```
δ_s=P² x_s,      δ_j=C−P³ x_s.
```
All columns have the same weight modulo q−1: each pair change cancels, also across the cyclic wrap. All selected columns survive the identity and swap. In either orientation their selected exponents are at most n/(8P), and their opposite exponents at least n/4 (P³U≤n/8). The cyclic defect is then at most n/(8P)−n/[8(P−1)]<0.

In the sign-rescaled column basis assign coefficient product_s [(-1)^(U−x_s) binomial(U,x_s)]. This vector is nonzero since the column at all x_s=U has coefficient 1. Summing against binomial(x,k) in one coordinate annihilates k<U. Summing against x binomial(x,k) annihilates k+1<U, by x binomial(x,k)=k binomial(x,k)+(k+1)binomial(x,k+1). Both identities follow from finite differences and hold modulo P. A finite exact replay checked 464 pairs of these identities.

## Vanishing on both kinds of probes

* **Old sparse probes.** One even target has d_s≤m_s−K. All odd targets are below P³ except possibly one whose complement is P³+a with 0≤a<P³. The odd residues modulo P³ are fixed on the vector. At the possible special odd letter the additional digit factor is affine in its paired x_s modulo P. At the restricted even coordinate the coefficient is zero unless d_s is a multiple of P², by Lucas. Otherwise it is binomial(x_s,k) with k≤U−2, since K>P². The finite difference kills that product even when it also carries the affine odd digit factor. This proves vanishing on each full extracted weight-block moment. The exact global weight may change by a multiple of q−1 across the wrap pair, but the zero bucket is absent: the old targets require odd complements below 2P³, whereas every odd δ_j is at least 3n/8. Thus on the support any nonzero entry has strictly positive parameter exponent. All entries come from a single positive exponent class per target, so the weighted cancellation applies to every original bucket equation.
* **New frozen-pair probes and their compensating rows.** For the addressed pair the new probe has d_s=0 and d_j=P l<P⁴; its odd binomial depends on x_s modulo P and is a polynomial of degree at most P−1 in that residue by Lucas. All other probes in the row are independent of x_s. As U≥P, the finite difference kills it. A compensating row with d_s≤l<P³ has a zero even factor or binomial(x_s,k) with k≤P−1, and d_j=0, so it is also killed. For these targets d_j< P⁴<3n/8≤δ_j on the support, hence any nonzero entry has positive parameter exponent and no separate zero bucket arises. Their residual differences are killed too.

The next faster probe must resolve at least another odd digit or use a genuinely different operator constraint. This witness proves only that the restricted row family leaves a nonzero vector; it does not show that its kernel is bigger than the target dimension. No Lean verification or independent RH proof.
