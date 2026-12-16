# JShackleford CMIE: sharp degree exponent for uniform cone clearance

The [uniform-shift obstruction](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/5c3a9447c091af88faa41a9a789a6636a9e14d68/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-UNIFORM-SHIFT-LOWER-BOUND.md) left one power of P unresolved. The sharp exponent for a nonnegative shift giving defect at most −d at every root and letter is k−1, at fixed rank k≥2 and d>0.

## Matching construction

Let m=floor(k/2). Use the same vector x on every even letter and its row reversal y on every odd letter. For b<m set x_b=d(P^(k−1−2b)−1), and set the remaining coordinates to zero. Set C=d(P²−1), A_b=x_b−P y_b and B_b=y_b−P x_b. The required inequalities are A_b+P B_(b+1)≥C and P A_b+B_(b+1)≥C, as derived in the obstruction.

Inside the left half, y vanishes and x_b=C+P² x_(b+1), giving the first inequality with equality; the second is P(x_b−x_(b+1))≥C. Reflection gives the analogous right-half checks. If k is even there is one central root: A_(m−1)=B_m=d(P−1), so both inequalities are equalities. If k is odd the middle row is zero and the two flanking roots have pairs (A_b,B_(b+1))=(C,0) and (0,C), respectively. Hence every root is covered. The sum of row coordinates in each letter is at most d P^(k−1)/(1−P^−2). Integral P and d give an integral shift.

## Matching lower bound

For even k the earlier middle-root obstruction gives d(P−1)P^(k−2), of order d P^(k−1). For odd k=2m+1 first average by even cyclic translations as before. If A_m≥0 then B_m≤0, so the inequality at root m−1 forces A_(m−1)≥C. Propagate to row zero via A_j≥C+P²A_(j+1), giving A_0≥CP^(2m−2). If A_m<0 then the root m inequality P A_m+B_(m+1)≥C forces B_(m+1)≥C. Propagating right gives B_(k−1)≥CP^(2m−2). In both cases some letter of the original shift must have degree at least CP^(2m−2), of order d P^(k−1). This proves the claimed exponent even if nonnegative real shifts are allowed.

## Consequence for CMIE's direct unit-cell route

Apply this construction with d=2k, together with the existing cross-root shift h S_(r−1). For P≥5 the summed degree increment is at most Nk+(N/2)hP^(2r)+(25/12)NkP^(k−1). The [same size comparison](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/b9c121f3e8f5ac06eaa8cc69a9aadbf05905bc12/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-DIRECT-CONE-SIZE-RANGE.md) now works whenever k−1≤3r under its other hypotheses (replace 49/24 by 37/12 in the final bound). This recovers k=4,r=1. For k−1>3r the lower bound rules out resolving the mismatch by optimizing a uniform slack shift alone. The remaining useful route there is the discrete paired count or a counting argument that adds slack only where needed.

The explicit construction satisfied 1,836 exact adjacent-root checks. The proof compares the degree overhead, not the genuine combined Hecke operator or the global arithmetic bound. No independent RH proof is established.
