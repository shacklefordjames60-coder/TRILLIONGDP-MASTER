# JShackleford CMIE: preserve the canonical least scale while forcing the Hecke weight digit

The [preceding checkpoint](JS-GENUINE-HECKE-WEIGHT-DIGIT-COMPATIBILITY.md) forced the useful digit by skipping a few multiples of q1*x1, but that did not preserve the upstream use of the **least** multiple. We can preserve it by varying the real scale W inside a single floor cell. For each sufficiently large integer x (fixed 0<ε<1/100), this gives a symbolic existence argument for a marked-prime seed whose admissible data pass the pencil interpolation's arithmetic weight condition. It uses upstream admissible-data and prime-window statements; it is neither a concrete record nor an independent reproduction.

## A floor cell sweeps many modular periods

Let W*=x^(ε/6), C=floor(exp W*)+1, u=log C, v=log(C+1). On [u,v), x1=floor(exp W)=C and W≥W*. The pinned ranks are decided by x and the tower exponent by the lift count, so q1 is independent of W. Put B=q1*C. At W* the pinned large-scale bounds give q1≤(W*)^n for a fixed n eventually.

Define E(W)=exp(W^6). For all large x, `v-u = log(1+1/C) ≥ 1/(C+1)`, and the derivative is increasing for W≥1. Therefore

    E(v)−E(u) ≥ 6 u^5 exp(u^6)/(C+1).

The ratio of this lower bound to pB tends to infinity: C≤exp(W*)+1, u≥W*, and q1 grows at most polynomially in W*. Hence the open range (E(u),E(v)) contains a threshold of the form `B*(t−1/2)` for an arbitrarily large t with the desired residue class modulo p (successive midpoints in that class are spaced pB apart; here t grows with x). More precisely, take the first such midpoint strictly above E(u); it falls below E(v) for all large x. Let W∈(u,v) be its unique inverse under E. The least multiple of B strictly exceeding E(W) is **exactly** b=B*t. If j=v_p(xB) and c=xB/p^j, use `t≡−c^(-1) mod p`. Then a=x*b has digit p−1 at j and exceeds (p−1)p^j.

Also 0≤W−W*≤log(1+2 exp(−W*))≤2 exp(−W*). Thus W^6−(W*)^6 tends to zero. The midpoint rounding contributes `log(b/E(W))=log(t/(t−1/2))→0`, so eventually log b still lies in [x^ε,x^ε+1]. We do **not** claim x1 equals floor(exp W*); it is one larger, and stays fixed during the chosen perturbation.

## Audit of the hypotheses needed to package D

* The [pinned large-scale inequalities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L618-L674) all persist: lower inequalities in W or log W are monotone, n is unchanged, and the upper inequality `100*(6 log W+1)≤log x` retains asymptotic slack because 100ε<1 and log W−log W* tends to zero.
* [The pinned existence proof uses an eventually-universal prime-window statement in W](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L907-L916) with exponent n+7 and the fixed q0*d. Since the perturbed W tends to infinity, apply that statement at the perturbed W, not the original W*. Use [`IsLargeScale.exists_isAdmissibleData`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L812-L846) there; its least-multiple field forces exactly the b constructed above. Rebuild the primes, level and norms through this existence statement, not by reusing old witnesses.
* Apply the [general-W data packing lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L729-L740) to obtain D. The conditional arithmetic seed q0=18480, d=9239, p=535919 retains its marked status for large x (m large and x1>p); the prior orbit argument is unaffected.

Checked 7,200 exact integer instances of the strict midpoint choice, least-multiple rule, and digit congruence; these are arithmetic checks, not Lean replay or evaluations of the asymptotic parameter record. This addresses the existence of suitable weight data **using pinned upstream results**, not whether the genuine edge fiber lies in a pencil. Next mode of attack: derive actual fiber geometry or a projection that works beyond a pencil. No new grid bound or independent RH proof.
