# JShackleford CMIE: digit-budget annihilation of Hecke edge terms

The [finite-fiber criterion](JS-GENUINE-HECKE-FINITE-FIBER-NONCANCELLATION.md) separates one chosen edge from at most N competitors using N letters. In residue characteristic p and symmetric degree a>0, each letter in fact separates up to **s_p(a)** competitors, where s_p is the base-p digit sum. The same common-chart assumptions and nonempty off-orbit factor yield noncancellation for at most **1 + N s_p(a)** edges in the supported block. This is a conditional algebraic criterion, not a measurement of the actual block.

## One letter

Let V be the letter space, L the chosen shallow plane and L_1,…,L_t distinct-from-L shallow planes. Set t≤s_p(a). Write a as a sum of its s_p(a) base-p power tokens and partition them into t nonempty groups. Their sums b_1,…,b_t are positive, sum to a, and add without base-p carries. Pick linear functionals f_i vanishing on L_i and nonzero on L, possible by equal dimensions. The linear functional on Sym^a(V) is

    Φ(z) = [X_1^(b_1)…X_t^(b_t)] Sym^a(v ↦ Σ_i f_i(v) X_i)(z).

For z in Sym^a(L_i), the polynomial does not contain X_i, so Φ(z)=0. After extending scalars to an algebraic closure, choose v∈L with all f_i(v) nonzero: the finite union of their proper kernels does not exhaust L over the infinite field. Then Φ(v^a)=C ∏_i f_i(v)^(b_i). The multinomial C is nonzero modulo p: write the p-adic digits of a as a_j and expand (Σ X_i)^a=∏_j(Σ X_i^(p^j))^(a_j). For the selected no-carry exponents the coefficient is the product of the small-digit multinomials, all nonzero. Thus Φ is already nonzero on Sym^a(L) over the original field. The functional itself was defined over that field and extending scalars cannot turn a zero linear map into a nonzero one. An unused letter needs no projection.

## Block

By the preceding checkpoint, distinct edges with the fixed origin yield distinct shallow subspaces at every letter, through injective residue embeddings and annihilator duality on odd letters. Distribute competitors among the letters up to the digit-sum capacity per letter. Applying the tensor of these projections and identity on the off-orbit factor kills every competitor term and is nonzero on the chosen image. No factorial division or assumption that a<p is needed. In particular a<p permits capacity a, but a pure p-power only gives capacity 1 by this argument. A common functional may also kill several competitors whose span does not contain the chosen plane; a single digit-budget slot can then represent the whole group.

## Check and remaining gap

Compared the no-carry test with integer multinomial coefficients modulo p for all three-part compositions of 1≤a≤48 and p in {2,3,5,7,11}: 104120 exact cases (21756 nonzero; 82364 zero). Over F3 at a=5 and exponents (3,1,1), the coefficient map separates the line spanned by (1,0) from the other three lines in F3², with evaluations (1,0,0,0) on the chosen pure powers. These are checks of the formula, not genuine Hecke data or a Lean replay.

Next mode of attack: bound the number of competitors, or group enough of their shallow planes in the actual fixed common-chart block. This note does not evaluate the actual a, certify the capacity condition there, lower the fixed-grid estimate (1048.269733–1048.269736 versus 2), or establish an independent RH proof.
