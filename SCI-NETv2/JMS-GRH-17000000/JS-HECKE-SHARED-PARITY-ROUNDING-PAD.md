# JShackleford CMIE: one cross-root rounding pad for both parities

The [joint even-letter bound](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/96fe56578866f1cd784f5b763693063ce39dd658/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-MULTI-LETTER-ROUNDING-CHARGE.md) allowed all even letters at a fixed root, but reflecting its padding for odd letters could incur a degree cost exponential in the larger block. The same smaller-block construction can supply an odd-letter reservoir for one additional power of P.

Fix root b=r−1, integer M≥1, and d=2M. Set C=d(P²−1). For every odd letter take the vector y with y_(b+1)=M and all other entries zero. For every even letter take x defined by
```
x_(b+1)=PM,
x_b=C+P(P²−1)M,
x_j=P^(2(b−j)) x_b for j<b,
x_j=0 for j>b+1.
```
The added degree is exactly M(P+2)P^(2r)−2M on each even letter and M on each odd letter.

Using the [alternating defect formula](https://github.com/shacklefordjames60-coder/TRILLIONGDP-MASTER/blob/273fc5ede77f92d63378bfe7f30130ab3433f22e/SCI-NETv2/JMS-GRH-17000000/JS-HECKE-SHARP-UNIFORM-SHIFT-EXPONENT.md), write A_j=x_j−P y_j and B_j=y_j−P x_j. At root b, A_b+P B_(b+1)=C, and P A_b+B_(b+1)=PC+(P²−1)²M≥C. To the left the recurrence x_j=P²x_(j+1) gives nonnegative expressions; at b+1 the needed A_(b+1) and B_(b+2) are zero, if that root exists; farther right everything is zero. Thus the pad clears at least d at the target root at every letter and does not increase any other root defect. It supplies at least M units of the nondistinguished entry at b in both parities: x_b on even letters and y_(b+1) on odd ones.

For P≥5, the full same-root response to increasing the distinguished entry in letter j is 1_(i=j)+2P^((j−i) mod N)/(q−1); the off-identity row sum is at most 2/(P−1) regardless of how parities are mixed. The fiber diameter and volume-multiplicity argument in the previous checkpoint therefore works for any subset S of the N letters, not just even ones. If E_relax relaxes all constraints at this root from ≤H to <H+1, E_exact is the original count, and A_M is the exact count at the advertised padded degrees, then
```
E_relax − E_exact <= ((1+2/M)^N−1) A_M.
```
All other roots stay exact. The cost scales as M P^(2r+1), with 2r+1≤3r for every r≥1, rather than M P^(2(k−r)) on the odd side. This controls the nominal exponent of the padding, not the resulting count A_M or the final operator bound.

Checked 30,780 exact defects in the displayed pad. Next: estimate A_M without adding another all-roots buffer. No independent RH proof is established.
