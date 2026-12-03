# JMS-GRH-17000000 / CMIE-01 — M0.1651–M0.1751
Originator: James Marcelle Shackelford / TrillionGDP. Producer-side mathematical research, not independently certified.

## 1. Scope and inherited assumptions
Let x=16/t^2, t=a+ib, with a>0, |b|<=1/2, multiplicities and conjugation symmetry. Known real nodes lie in (0,1); remaining nodes have a>T=104 and absolute mass S=sum_unknown |x|<1. Assume the absolutely summable inverse-zero representation from the prior checkpoint. The height-104 completeness, 112 real positive ordinates, 110889 all-index difference-order band and slope-520 wedge are inherited claims, not fresh numerical results. The M0.1650 source-only archive was re-extracted, all 332 source hashes matched, and 10 self-contained parent tests passed. The five additional numerical parent tests require the height-102–104 numerical slab record, not present in the accessible source archive; they were not replayed here.

## 2. New saddle-window sufficient theorem
For k>=1, r>=1, set v0=k/r, h=ceil(log2(3/v0)), choose integer m>=2, delta=1/m. Require:

* (1+delta)v0<=1/4, 4k^2<=r;
* v0(2+k delta)^2<=1;
* k delta^2>=4(h+1).

Let L=max(T+1,ceil(sqrt(16/[v0(1+delta/4)]))) and U=floor(sqrt(16/[v0(1-delta/4)]-1/4)). Assume U>L and at least one zero with real ordinate in [L,U]. Then D_(k,r)=sum x^(k+1)(1-x)^r>0. No realness of unknown zeros is required.

Proof. For an unknown node x=v exp(i theta), alpha=|theta|<=1/a<=sqrt(v)/3 since a^2=16/v-b^2. Here v<=16/T^2<=1/4. The opposite argument beta=|arg(1-x)| satisfies 0<=alpha*v/(1-v)-beta<=v alpha^3. Indeed the derivative of beta along theta in [0,alpha] is (v cos theta-v^2)/(1-2v cos theta+v^2); subtract it from v/(1-v) and use 1-cos theta<=theta^2/2. Integration gives an upper bound v(1+v)alpha^3/[6(1-v)^3]<=v alpha^3. Also

log |1-x| = log(1-v)+(1/2)log(1+2v(1-cos alpha)/(1-v)^2)
<= log(1-v)+v^2/[18(1-v)^2] <= -v.

Consider the window |z-1|<=delta, z=v/v0. Its combined phase is bounded by alpha*(|k+1-rv/(1-v)|+rv alpha^2). Since v<=1.5 v0<=1/4, this is at most alpha*(1+k delta+4k^2/r)<=alpha*(2+k delta). Moreover alpha<=sqrt(v0)/2. The phase condition therefore bounds the absolute phase by 1/2, so every window node contributes real part >= half its modulus. All known nodes contribute positively.

Outside the window the weight v^k exp(-rv) is at most v0^k exp(-k) exp(-k delta^2/3). To see this use g(z)=z-1-log z, monotonic on either side of its minimum at 1; g(1+delta)>=delta^2/[2(1+delta)]>=delta^2/3 and g(1-delta)>=delta^2/2. The entire potentially negative contribution is bounded in magnitude by S times this weight. No enumeration of unknown zeros is required.

The witness in [L,U] necessarily has |v/v0-1|<=delta/4 by the definitions of L,U and the strip bound. For it g(z)<=delta^2/16, since g(z)<= (z-1)^2/[2 min(1,z)] and z>=7/8. Moreover log|1-x|>=log(1-v)>=-v-v^2/(1-v), where rv^2/(1-v)<=2k^2/r for this witness. Its real contribution is therefore at least (1/2)*(7/8)v0 * v0^k exp(-k) exp(-k delta^2/16-2k^2/r). Divide the tail bound by this lower bound. Since 16/7<3, S<1, and 1/3-1/16>1/4, the ratio is strictly less than

(3/v0) exp(-k delta^2/4+2k^2/r) <= (3/v0) exp(-h-1/2) < (3/v0)2^(-h)<=1.

Absolute convergence and conjugation symmetry make the sum real. This establishes strict positivity. QED.

## 3. Asymptotic consequence (no effective starting order claimed)
Choose m=floor(sqrt(k/[4(h+1)])). Put B=bit_length(r)=ceil(log2(r+1)) and K(r)=floor(sqrt(r/(9B))). For r^(1/3)/100<=k<=K(r), all elementary tests above hold uniformly for sufficiently large r: m tends to infinity, m~sqrt(k/[4(h+1)]), h=O(log r), h>=0.5 log2(r), and v0 tends to zero. The phase test has left side (4+o(1))*k^2(h+1)/r<=4/9+o(1). Curvature follows from 4k^2/r<=4/(9B). The domination condition follows from the floor defining m. Integer witness endpoints tend to infinity with U/L->1 and width asymptotic to sqrt(r/k)*delta ~ 2 sqrt(r(h+1))/k, bounded below by a positive constant times log r throughout this region. Integer rounding and the 1/4 correction change the width only by O(1).

For a fixed cuspidal automorphic L-function, use the ordinary zero-counting theorem N_+(Y)=cY log Y+dY+O(log Y), c>0 (Lagarias, Li coefficients for automorphic L-functions, Theorem 2.1(4), https://arxiv.org/abs/math/0404394, eq. (2.29) in displayed HTML). This is a zero count, not a critical-line assumption. Applicability uses the project's inherited identification of the eta-product with a fixed cuspidal degree-two automorphic L-function. For intervals [L,U] above, main-term increase is >=(c/2)(U-L)log L for sufficiently large L; remainder difference is O(log L) since U/L->1. Thus every such window eventually contains a zero, uniformly. For k<r^(1/3)/100 use M0.1650's dyadic theorem (max sufficient k ~17r^(1/3)/128); dyadic occupancy follows from the same count. Combining gives existence of R such that D_(k,r)>0 for every integer r>=R, 0<=k<=K(r). This is a conditional analytic consequence of the inherited spectral premises and the cited automorphic counting theorem. R has not been determined. It improves the sufficient region from order r^(1/3) to order sqrt(r/log r). It does not resolve k comparable to r or other uncovered index regions. The six arithmetic examples are not numerical Hecke zero-occupancy certificates.

## 4. Effective count contract
Suppose c>0 and |N(Y)/c-Y log Y-bY|<=E log Y for all Y>=Y0>=2. Given b_lower<=b and E_upper>=E>=0, for integer L>=Y0, L<U<=2L, the inequalities bit_length(L)-1>=4 max(0,-1-b_lower) and U-L>6E_upper suffice for occupancy. The derivative of the normalized main term is log Y+1+b>=0.5 log L and the combined count error is <=3E_upper log L. Strict positivity of their difference follows. This is a conditional arithmetic contract only; actual constants were not extracted or independently qualified. A recent related preprint, Bellotti and Wong, Counting zeros of Artin L-functions, https://arxiv.org/abs/2606.31441, was located but its PDF could not be accessed and no constants from it were used.

## 5. Exact adversarial control
Synthetic spectrum: one known node t=5, a conjugate pair t=105 +/- i/2, and real nodes at integer j>=10^6 with multiplicity floor(j log j)-floor((j-1) log(j-1)). The multiplicities are positive and <=log j+2<=sqrt(j); hence the tail mass is <=32/sqrt(999999)<1/25 and its count is Y log Y+O(log Y) asymptotically (the fixed omitted initial count contributes a constant). The unknown mass including the conjugate pair is <1. Using rational complex multiplication and integer powers, negative_control.py proves the negative pair's real contribution at (k,r)=(330,3300) exceeds the known contribution plus the entire real tail bound (1/25)*(16/10^12)^330. Therefore D_(330,3300)<0. This model has the generic strip and zero-count growth but is NOT an actual Hecke-23 spectrum, and is not required to satisfy the inherited finite positivity bands. It demonstrates why the general count and mass assumptions alone cannot prove unrestricted positivity.

## 6. Status
No new full contour, root refinement, spectral integration, matrix qualification, Lean replay, GitHub commit or independent certification. The 101 milestone positions are grouped workstream dispositions, not separately completed proofs. Universal Hecke-23 GRH, classical RH and certification remain open.
