# JShackleford CMIE: aggregate depth caps inside each Hecke block

The [shared-parity pad](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/bbdae155f8da39b26e8d388b304c48b2d6aa6934/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-SHARED-PARITY-ROUNDING-PAD.md) makes it useful to bound the exact count with unequal even/odd degrees. There is a necessary depth-dependent mass constraint stronger than a uniform row cap, unchanged by slack at the cross root.

In one block of length L, index rows j from 0 to L−1. Write x_j and y_j for total exponent mass over even and odd letters respectively. Let X and Y be the total exponent mass across all rows at even and odd letters; these are fixed by the degrees, including unequal padded degrees. Assume every within-block defect is nonpositive. Averaging over even cyclic rotations gives the two alternating defect formulas for x,y (the averages are x/(N/2),y/(N/2); homogeneity cancels this factor). Thus, for A_j=x_j−P y_j and B_j=y_j−P x_j,
```
A_j+P B_(j+1)>=0,       P A_j+B_(j+1)>=0.
```
Nonnegativity of x,y gives B_j+P A_j<=0 and A_j+P B_j<=0. Consequently A_j>=P² A_(j+1) and B_(j+1)>=P² B_j, implying
```
A_j <= X P^(−2j),        B_j <= Y P^(−2(L−1−j)).
```
For 1<=j<=L−2, combine the two adjacent constraints with x_j=(−A_j−P B_j)/(P²−1) and its reflected y identity:
```
x_j <= (X P^(−2(j−1)) + Y P^(−1−2(L−2−j)))/(P²−1),
y_j <= (X P^(−1−2(j−1)) + Y P^(−2(L−2−j)))/(P²−1).
```
These bounds simultaneously keep both neighbors. For example a central row in an odd block of length five has both parity totals bounded by (X+Y)/[P²(P²−1)], rather than an order-(X+Y)/P cap. The endpoint bound x_(L−1)<=Y/P+X P^(−2(L−1)) follows from −P B_(L−1)<=A_(L−2); reflection gives y_0<=X/P+Y P^(−2(L−1)), for L>=2.

This gives a direct, if relaxed, analytical count: for each row and parity with cap U, its N/2 nonnegative entries admit at most binomial(floor(U)+N/2,N/2) choices, by adding a leftover entry. One can multiply these factors for any selected rows, before imposing the exact letter degrees and the cross-root constraints. The argument applies separately to both blocks, uses no cone-volume formula, and depends only on parity degree totals. It does not yet control all required factors; dropping the letter-by-letter constraints and the cross-root condition can be expensive. Next evaluate the products against the required flag-normalized scale before investing in this relaxation.

Scope: necessary constraints on exponent arrays, not a uniform combined Hecke bound or independent RH proof.
