# JShackleford CMIE: first independent off-fiber residual pivots

The [off-fiber residual formula](JS-HECKE-RANK-THREE-OFF-FIBER-RESIDUAL.md) gives actual equations connecting different fibers. This checkpoint proves a rank lower bound for these residual rows using their first nonzero fiber. It does not add that number to the rank of the old rows.

Use the same rank-three admissible case, j=1, s=2 and a sector with m_s≥3P³. Fix a weight block and an anchor outside complement vector u corresponding to a column in the block. Write T=floor((δ_1+Pδ_2)/P) for its pair total. The residual rows vanish on the anchor fiber and on outside vectors not componentwise above u. Consider only row indices l=P b with 1≤b<P.

## The unique possible first successor is u+e_3

If the outside vector is u+e_r, the pair total A=δ_1+Pδ_2 changes, modulo q−1, by −P^((r−1) mod N). Both the old and new A are in [0,2n]. For r=0 or r large enough that the power exceeds 2n there is no column on that successor, since neither the power nor its complement modulo q−1 can be that small. For the other possible coordinates, r≥3 and the actual change in A is the negative of that power. Thus the first successor T' equals T−P at r=3 and differs from T by a multiple of P² at r≥4.

For l=P b, the coefficient binomial(z,P b) modulo P depends only on z modulo P², including for negative upper arguments by the formal power-series identity (1+t)^(P²)=1+t^(P²) modulo P. Hence all height-one successors other than r=3 contribute zero to these residual rows. At r=3 the bracket in the off-fiber formula is
```
binomial(Y,b) − binomial(Y+1,b) = −binomial(Y,b−1)  mod P,
Y = floor((T'−δ'_2)/P).
```
This uses Lucas and Pascal. The outside multiplier is u_3+1. For u_3 not congruent to −1 modulo P, the first-successor rank is therefore exactly min(P−1,R), where R is the number of distinct Y mod P on the chosen successor columns. The polynomials binomial(Y,k), 0≤k≤P−2, have consecutive degrees and nonzero leading coefficients, so this rank follows by polynomial interpolation. The digit identity was replayed on 712 exact small cases.

## Assemble distinct first successors

Select a minor of the stated rank on each distinct successor fiber v=u+e_3. Order the chosen fibers by total outside-coordinate sum. The corresponding rows vanish at every earlier height and on other fibers at their first height. Thus the minors combine block-triangularly, and the sum of their ranks is a certified lower bound for this family of residual equations. It requires only the distinct-digit counts on the successors, not the full matrix.

**Limit:** this does not count how many sectors have enough admissible successors or prove the residual rows are independent modulo the full old row space. The next check is to quantify admissible first successors and compare their leading columns with the old pivots. There is no independent Riemann hypothesis proof.
