# CERT-5500000 — JShackleford Dyadic Curvature Residue (JS-DCR-001)

Project attribution: JShackleford. Additive extension to the 44-designation CERT-2500000 register, yielding 45 grouped project designations. This is a project label, not an established historical priority claim, an actual off-critical-line zero discovery, or independent certification of RH/GRH.

## Derivation
For upper-half-plane spectral nodes X=x+iy satisfying x>=2y>0, define f(h)=-log((x^2+(2h-y)^2)/(x^2+y^2))/2 on 0<=h<=y, and zero above y. Assume the inherited spectral representation J(h)=sum f_X(h), nonnegative dyadic contributions, and that the spectral nodes accumulate only at zero, with multiplicities grouped or counted consistently.

Set G(h)=J(h/2)/(h/2)-J(h)/h. For a single node and 0<h<=y, its contribution divided by h equals the integral of -f''(t) times K_h(t), where K_h(t)=t/h^2 on [0,h/2] and (h-t)/h^2 on [h/2,h]. This follows by integrating the Taylor remainder for f around 0. The kernel has integral 1/4 and first moment h/8.

Writing w=2t-y, -f''(t)=4(x^2-w^2)/(x^2+w^2)^2 and f'''(t)=16w(3x^2-w^2)/(x^2+w^2)^3. Thus |f'''(t)|<=48y/x^4. The single-node limit is C_X=(x^2-y^2)/(x^2+y^2)^2=Re(1/X^2), and the absolute error is at most 6yh/x^4. In particular C_X>=12/(25x^2)>0.

For finitely many off-axis upper spectral nodes, sum the single-node limits. For infinitely many, C_X grows without bound along nodes approaching zero; finite-subset lower bounds and nonnegative contributions give liminf G(h)/h=+infinity. Hence the extended-real identity lim_{h downarrow 0} G(h)/h=sum C_X holds (empty sum zero). Under the inherited RH-equivalent spectral representation, RH iff this limit is zero. If there are finitely many but at least one off-axis node, the limit is finite and strictly positive; if infinitely many, it is infinite. The same conclusions hold along any sequence of positive heights tending to zero.

For rho=1/2+delta+i gamma, X=32/(1/4-(rho-1/2)^2), so C_X=((gamma^2+1/4-delta^2)^2-4delta^2 gamma^2)/1024. This does not show that the sum vanishes. In particular G(h)->0 alone is insufficient: any finite nonempty synthetic set of off-axis nodes satisfies it.

## Fresh numerical and regression evidence
- Parent manifest 84/84 verified; all 35 historical quadrature segment hashes preserved.
- 29 additional complete MPFR segments, 6760 additional nodes, cumulative 20561/45001 (contiguous 24440–45000), 24440 missing, 64 accumulated segments, 33280 partial coefficient rows. Precision 27000 bits; inherited global error fields 520/520 agree. No complete new order-2500 coefficients or moments.
- JS-DCR synthetic exact rational checks: 525 curvature, 525 third derivative, 200 logarithm-enclosure bounds, 25 residue geometry, 200 triangular-kernel integrals = 1475 passed. These are not evaluations of actual Xi zeros.
- Inherited full moment order 2000, Toeplitz dimension 1166, deflated support dimension 500, 839900 numerical tail uncertainties, 6200 Cayley inequalities. No fresh root or matrix qualification; no Lean compilation. Gates 0/8; RH/GRH remain open.
- Checkpoint ranges group research objectives, not individually executed certificates. Raw numerical archives remain local.
