# JMS-GRH-17000000 / CMIE-01 — M0.2001–M0.2200
Originator: James Marcelle Shackelford / TrillionGDP. Conditional producer-side research; not certified.

## Bernstein variation criterion and exact growth
Retain M0.2000's summable inverse-zero representation and support assumptions. Define P_N(z)=sum_(k=0)^N binom(N,k) D(k,N-k) z^k = sum_j x_j(1-x_j+x_j z)^N by the binomial theorem; V_N=sum_(k=0)^N binom(N,k)|D(k,N-k)|. All D are real by conjugacy. The signed sum is h_0=sum_j x_j>0. Pascal's identity and D(k,r)=D(k+1,r)+D(k,r+1) imply V_N<=V_(N+1). Thus V_N>=h_0, with equality exactly when every row entry is nonnegative. In particular arbitrarily large full nonnegative rows imply every row is nonnegative. This differs from arbitrary finite isolated determinant checks.

Put A=sup_j(|x_j|+|1-x_j|)>=1. Then V_N<=S A^N, where S=sum|x_j|. For any nonreal node A>1 and the maximum is attained because x_j accumulates only at zero. Choose a unit complex z so that x_j z aligns with 1-x_j for a maximizing node. Then max_l|1-x_l+x_l z|=A. For z!=1 the affine map x->1-x+x z is injective. Its bases accumulate only at 1. The generating function sum_N P_N(z) w^N = sum_j x_j/[1-w(1-x_j+x_j z)] has a genuine pole at the reciprocal of the maximizing base: multiplicity adds residues rather than canceling, all other terms converge locally normally after removing the pole (by absolute mass and accumulation only at 1). Thus its Taylor radius is 1/A, by analytic continuation and the upper bound. Cauchy-Hadamard gives limsup_N |P_N(z)|^(1/N)=A. Since |P_N(z)|<=V_N, the upper bound proves limsup_N V_N^(1/N)=A. If all nodes are real, A=1 and V_N=h_0. Consequently GRH under the inherited spectral correspondence is equivalent to subexponential Bernstein variation, or equality V_N=h_0 on an unbounded subsequence of full rows. These are equivalent targets, not a proof of either one for Hecke-23.

## Quantitative localization
For x=v exp(i theta), alpha=|theta|<=1/a, v<=16/a^2 and a>104 on the unknown spectrum. The triangle inequality is strict for nonreal x, and sqrt((1-v)^2+2v(1-cos alpha)) <= (1-v)+v alpha^2/[2(1-v)]. Hence A<=1+8/[104^2(104^2-16)]=14601601/14601600. More generally a rigorously established growth factor g>1 implies some maximizing node with a<=sqrt(8+sqrt(64+8/(g-1))). This is a conditional localization rule, not evidence of g>1.

## Countable near-identity unit-circle probes
Let z_m=(m+i)/(m-i) for positive integers m. For t=a+ib and x=16/t^2, direct expansion gives

|1-x+x z_m|^2-1 = 64(16-a^2+b^2+2mab)/[(a^2+b^2)^2(m^2+1)].

If there is a nonreal conjugate pair, select b>0 and any integer m>(a^2-b^2-16)/(2ab). The base modulus exceeds one. The same injectivity and genuine-pole argument gives limsup |P_N(z_m)|^(1/N)>1. Conversely real nodes give bounded |P_N|<=h_0. Thus the countable family of fixed rational probes is sufficient for equivalence. For a>=104 and |b|<=1/2, m<=103 gives a^2-ma-65/4>0, so these probes are already all-degree bounded conditionally; probes m>=104 are not all qualified. For the synthetic node t=105+i/2 the excess changes sign between m=104 and 105. No actual off-line zero is asserted.

## Replay and provenance
fresh-320.json was extracted from the M0.1501 archive, byte SHA-256 ab9d838dde2c1ef1aca0377aa6459158b9c185172ae89a47115431d62800dc9c, matching the parent manifest. It contains 160 scaled power-sum enclosures; h_k is the supplied enclosure divided by 2^(k+1), since the file uses scale 32 and the inverse-zero normalization uses 16. Outward integer conversion at 4096 bits and repeated interval subtraction generate 160 complete Bernstein rows (N=0..159), with 12,880 positive enclosures, zero negative and zero inconclusive. All 160 rows satisfy V_N=h_0 conditional on the inherited input. This is a fresh replay of finite inequalities, not a new all-index band or fresh spectral integration. A general synthetic complex pair is detected by the row-variation test; the exact variation of that synthetic sequence is nondecreasing. Eight new regression tests pass.

## Status
Conditional height 104, 112 positive real zeros, all-index band 110889, wedge r<=520k, and the M0.1751 asymptotic region remain inherited. No fresh contour or independent numerical backend, no Lean compilation, no universal Hecke-23 GRH or classical RH proof. Independent gates 0/8; independently certified artifacts 0/17000000. Requested milestone positions are grouped research dispositions.
