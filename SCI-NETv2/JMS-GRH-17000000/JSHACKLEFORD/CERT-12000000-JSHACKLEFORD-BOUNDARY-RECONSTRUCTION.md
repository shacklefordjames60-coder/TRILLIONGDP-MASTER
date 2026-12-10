# CERT-12000000 — JShackleford Spectral Boundary Reconstruction (JS-SBR-001)

Project attribution: JShackleford. Additive 47th grouped project designation. Naming is not adjudicated historical priority or novelty. RH and GRH remain open.

Assume the inherited Jensen spectral representation J(h)=sum f_X(h) where X=x+iy, x>=2y>0, and f_X(h)=-log((x^2+(2h-y)^2)/(x^2+y^2))/2 for 0<h<y, zero for h>=y. Nodes accumulate only at zero, so locally at any positive spectral height y there are finitely many terms. Multiplicities are counted. The one-sided real-analytic germs of J' at y can be continued to a common neighborhood of y. All contributions from other heights cancel in their difference.

Let B_y(t)=J'_+(y+t)-J'_-(y+t), where the signs denote analytic continuations, not evaluations on the wrong side of the boundary. For w=y+2t,
B_y(t)=sum_{x:Im X=y} 2m_x w/(x^2+w^2).
Set v=w^2-y^2 and z_x=1/(x^2+y^2)>0. The normalized analytic germ R_y(v)=B_y(t)/(2w) equals sum_x m_x z_x/(1+v z_x). Its signed Taylor coefficients mu_k=(-1)^k [v^k]R_y(v)=sum_x m_x z_x^(k+1) are moments of a finite positive measure.

For d distinct real coordinates at the height, H_k=(mu_{i+j})_{0<=i,j<k} is positive definite for k<=d and singular for k>d by Vandermonde factorization. H_d p=-(mu_d,...,mu_{2d-1}) determines the monic annihilating polynomial P(z)=z^d+sum_{j<d}p_j z^j. Its distinct positive roots are exactly z_x. The Vandermonde system sum_x a_x z_x^k=mu_k for k=0,...,d-1 determines a_x=m_x z_x. Recover x=sqrt(1/z_x-y^2) and multiplicity m_x=a_x/z_x. Thus the exact germ determines the entire multiset at each kink height, even coincident heights. This is an identifiability result conditional on the spectral representation; it supplies neither a stable reconstruction from noisy finite data nor a means of locating all actual kink heights. No actual nonreal Xi zero was found.

Regression: 120 synthetic rational fixtures, 2760 checks: 480 boundary rational identities, 540 Hankel rank checks, 420 polynomial root checks, 480 moment recurrence checks, 420 multiplicity recoveries, 420 real-coordinate-squared checks. The root tests use known exact fixture roots; no numerical root isolation. All passed locally.

Fresh quadrature evidence: 43/43 parent manifest entries verified and 80/80 historical segment hashes preserved. 16 new complete 128-node segments add 2048 nodes (18808–20855). Aggregate coverage 26193/45001, remaining 18808 (0–18807). 96 segments, 49920 partial coefficient rows, 2080 historical pilot endpoint agreements, 520 inherited global error fields, 27000-bit MPFR precision. No new complete coefficient or moment order. Full moment order 2000, Toeplitz dimension 1166, tail support dimension 500, tail uncertainties 839900, Cayley comparisons 6200 retained from prior reports. Independent gates 0/8; no Lean compilation. Checkpoint ranges group objectives, not individually executed certificates. Raw numerical data remains local.
