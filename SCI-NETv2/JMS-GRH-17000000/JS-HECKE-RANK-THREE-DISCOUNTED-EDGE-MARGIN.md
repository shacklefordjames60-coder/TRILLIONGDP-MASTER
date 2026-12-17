# JShackleford CMIE: exact one-scalar recurrence for the omitted edge terms

The [incoming-slack certificate](JS-HECKE-RANK-THREE-INCOMING-SLACK.md) still drops the effects of nearby slots. The full corner numerator need not be represented as a high-dimensional state. All omitted odd/even terms combine into a single geometric convolution with an exact one-step recurrence.

Index the m=N/2 odd slots cyclically by j and take the edge j→k=j+1 in this indexing. Use x_j=t_j+Pa_j, D_j=Pa_j+n−t_j−Pe_j, z_j=2t_j+Pa_j+2Pe_j, and L0=[n(S−w)+hV]/w. Write B_i for the exact joint-corner minimum at the even letter after k and r=P^−2. Then
```
P²(B_i−hV)/w
   = D_j + P²(x_k−L0) + Z_j − r^(m−1)(2t_k+Pe_k),
Z_j = sum_{u=0}^{m−1} r^u z_(j−u),
Z_j = r Z_(j−1) + (1−r^m) z_j.
```
To derive this, keep both corner terms in the defect formula. The noncorner odd slot l contributes its ordinary weight times 2t_l+Pe_l−n, while its following even slot contributes P times that weight multiplied by a_l+e_l−n. Together their variable contribution is exactly that ordinary weight times z_l. At the source corner, subtraction of D_j gives z_j after canceling the constant −n with the omitted source weight in the geometric sum. At the target corner the even weight wraps to one instead of multiplying by P. This changes the would-be last convolution term r^(m−1) z_k into r^(m−1) P(a_k+e_k), producing the correction shown. The recurrence subtracts the single term that wraps around.

This is exact on the finite cycle. To get a certified short-memory lower bound, keep the first b+1 terms of Z_j and retain the terminal subtraction exactly (or upper-bound what is subtracted). The omitted tail is nonnegative and at most (2n+PK) r^(b+1)/(1−r), since t_j+Pe_j≤n and a_j≤K. The exact dependence can alternatively be tracked by an interval for Z with outward rounding at each step; the linear update contracts previous rounding width by r before new interval error is added.

Exact integer evaluation checked 3,960 edge cases across three primes and four lengths, testing both the formula and the cyclic update separately. There is no new comparison with 2 in this checkpoint; the last computed certificate remains 5,644.20 in the fixed small-prime test. The next mode of attack is to use the recurrence to retain neighboring capacities without keeping each old slot in the state. No Lean replay or independent RH proof.
