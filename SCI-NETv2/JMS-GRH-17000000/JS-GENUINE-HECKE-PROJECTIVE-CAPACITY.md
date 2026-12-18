# JShackleford CMIE: capacity of projective Hecke interpolation at growing scale

The [projective interpolation checkpoint](JS-GENUINE-HECKE-PROJECTIVE-INTERPOLATION.md) established weight compatibility for fixed parameter dimension g. It holds as well for g growing almost as fast as half the number of base-p digits of the degree. This gives a quantitative target for the actual edge geometry, but does not show that geometry for the marked block.

## A growing digit run fits in the least-multiple construction

Use the [floor-cell setup](JS-GENUINE-HECKE-FLOOR-CELL-WEIGHT.md): W*=x^(ε/6), J=floor(exp W*)+1, u=log J, v=log(J+1), B=q1*J and E(W)=exp(W^6). The orbit and q1 are fixed by x. For sufficiently large x at fixed ε and p, J+1≤3 exp(W*), q1≤(W*)^n for fixed n, and B≤exp(3W*/2). The derivative lower bound already proved on the cell yields

    E(v)-E(u) ≥ 6 u^5 exp(u^6)/(J+1) ≥ exp((W*)^6-W*).

Let g≥1 vary with x subject to

    2g log p ≤ (W*)^6 − 3W*.

Then the midpoint spacing for imposing a multiplier modulo P=p^(2g) satisfies PB≤exp((W*)^6−3W*/2), less than the available threshold width. Take the first desired midpoint above E(u), fix its inverse W, and use the same pinned Data existence and packing lemmas at W. At that midpoint the selected least multiple is b=Bt. Put ν=v_p(xB), c=xB/p^ν. The residue t≡−c⁻¹ mod P forces all 2g digits of a=xb starting at ν to equal p−1. Also t>E(u)/B>P, so a>p^ν(P−1). The tiny bound on W−W* and the asymptotic b window are unchanged. No old prime or norm witness is reused.

## Size of the result and its limitation

The available family parameter dimension can therefore grow as (1−o(1)) (W*)^6/(2 log p) for this construction. Conversely, a saturated run of length 2g with the strict inequality implies p^(2g)≤a+1, so g≤log(a+1)/(2 log p); log a=(W*)^6+log x+o(1). This nearly matches the ceiling of this particular digit method. For the pinned rank scale k=r+1−m with r≥x^5 and m≤2√x, the ratio g/k still tends to zero, since (W*)^6=x^ε, ε<1/100. Thus tuning the degree cannot by itself make the projective interpolation cover full ambient-scale dimension. The required common codimension-one subspace inside each shallow plane remains an independent restriction. The useful next mode of attack is to prove a small effective dimension and common subspace for the actual fiber, or look for an approach that avoids the assumed projective geometry.

Verified 20,000 exact integer assertions on 4,000 midpoint models at p=535919, for g=1…20 and ν=0…7. The analytic inequality above explains why the same construction eventually supports growing g; the fixtures do not check an actual automorphic edge. No new grid bound, Lean replay or independent RH proof.
