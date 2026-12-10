# JShackleford — JMS-GRH-17000000 retrospective naming register
Research phase CERT-1000001–2500000 | December 10, 2026

Requested attribution: JShackleford. This is an additive project nomenclature register, not a claim of original historical discovery, legal ownership, independently certified novelty, or a proof of RH/GRH. Preserve conventional names (Riemann, Jensen, Mellin, Hausdorff, Toeplitz, Cayley, Plancherel, Carathéodory, Pringsheim, interval Newton, MPFR, GMP, and other established mathematics). Historical source filenames and evidence hashes are not changed. The range labels group research objectives, not individually executed certificates.

## Retrospective registry
| ID | JShackleford designation | Historical scope |
|---|---|---|
| JS-ER | JShackleford Evidence Registry | M0.158 transactional canonical records and Merkle audit |
| JS-GQ | JShackleford Gate Qualification | G0–G7 release and independent review controls |
| JS-SHA | JShackleford Schur–Hankel Audit | M0.185–190 finite symmetric polynomial and total positivity research; all-orders conjecture unresolved |
| JS-TR | JShackleford Taylor Remainder Enclosure | Xi coefficient and truncation interval workflow |
| JS-CR | JShackleford Contour Root Audit | CERT-251–450 contour completeness, winding and bracket checks |
| JS-NR | JShackleford Node Refinement | CERT-291–200000 local interval Newton and endpoint sign workflow |
| JS-SDT | JShackleford Spectral Deflation Transform | CERT-251–600 real-node subtraction and centered transform |
| JS-SDM | JShackleford Shifted Derivative Moments | CERT-291–350 fixed-shift Hausdorff criterion |
| JS-SPE | JShackleford Shift Phase Envelope | CERT-351–450 finite phase bounds |
| JS-TVG | JShackleford Total Variation Growth Criterion | CERT-351–450 fixed-shift growth equivalence |
| JS-SUG | JShackleford Shift-Uniform Growth Bound | CERT-451–600 compact shift estimate |
| JS-MSO | JShackleford Moving-Shift Obstruction | CERT-451–600 shrinking-shift quantifier warning |
| JS-FSE | JShackleford Fixed-Shift Extremum | CERT-601–750 optimal shift geometry |
| JS-PHR | JShackleford Phase Rectangle | CERT-751–950 finite positivity rectangle |
| JS-RPP | JShackleford Rational Probe Pole Criterion | CERT-951–1500 rational probes and Pick-sign criterion |
| JS-CCT | JShackleford Cayley Coefficient Test | CERT-1501–2000 fixed-center coefficient criterion |
| JS-OSC | JShackleford One-Sided Coefficient Criterion | CERT-2001–3000 polynomial and subexponential bounds |
| JS-QVE | JShackleford Quadrature Verification Engine | directed quadrature and dyadic aggregation |
| JS-LDR | JShackleford Log-Derivative Reconstruction | coefficient shift and moment reconstruction workflow |
| JS-HPT | JShackleford Hausdorff Positivity Test | finite interval triangle and direct binomial regression |
| JS-CPC | JShackleford Congruence and Pivot Certificate | structured and fixed-basis support/Toeplitz tests |
| JS-FPQ | JShackleford Finite Positive Quadrature | conditional finite representation from support blocks |
| JS-SOD | JShackleford Spectral Oscillation Density | CERT-4501–5500 positive/negative exceedance density |
| JS-BGO | JShackleford Bounded-Gap Oscillation | CERT-5501–6500 uniform block criterion |
| JS-MSP | JShackleford Mean-Square Pole Criterion | CERT-6501–8000 generating-series pole |
| JS-CSA | JShackleford Complex Strip Audit | CERT-8001–10000 quadrature majorant derivation |
| JS-MSB | JShackleford Mean-Square Subdisk Bound | CERT-8001–10000 finite-height controlled convergence |
| JS-HPW | JShackleford Hybrid Positivity Witness | CERT-10001–20000 finite conditional witness/intersections |
| JS-FLE | JShackleford Fourier–Laplace Energy Criterion | CERT-10001–15000 continuous-frequency criterion |
| JS-EDF | JShackleford Evidence-Driven Deflation | CERT-15001–200000 uncertainty attribution |
| JS-HLE | JShackleford Horizontal-Line Energy | CERT-15001–20000 Plancherel representation |
| JS-LDC | JShackleford Log-Derivative Circle Criterion | CERT-15001–20000 tangent-circle energy |
| JS-JCD | JShackleford Jensen Circle Defect | CERT-20001–30000 sequential defect criterion |
| JS-IJD | JShackleford Integrated Jensen Defect | CERT-20001–30000 nonnegative scalar defect |
| JS-JSL | JShackleford Jensen Slope Limit | CERT-30001–70000 weighted deviation identity |
| JS-EFP | JShackleford Extended Finite Positivity | CERT-70001–200000 conditional phase region |
| JS-JAB | JShackleford Jensen Asymptotic Bound | CERT-70001–200000 ordinary versus normalized vanishing |
| JS-JMF | JShackleford Jensen–Mellin Framework | CERT-200001–550000 Mellin integrals and critical integrability |
| JS-SIL | JShackleford Spectral Invisibility Lemma | CERT-550001–1000000 synthetic perturbation obstruction |
| JS-MSC | JShackleford Mellin–Spectral Convergence Criterion | CERT-550001–1000000 weighted convergence equivalence |
| JS-DSF | JShackleford Dyadic Spectral Filter | CERT-550001–1000000 nonnegative increments |
| JS-QDW | JShackleford Quantitative Dyadic Witness | CERT-1000001–2500000 explicit witness lower bound |
| JS-ARC | JShackleford Archive Regression Checks | SHA-256, ZIP integrity, exact replay, overlap and provenance tests |
| JS-SAR | JShackleford Synthetic Algebra Regression | exact rational test fixtures; not verification of actual zeros |

Coverage: 44 grouped designations. Early M0 entries are retrospective project labels, not a fresh audit of every early source file. The remaining entries cover documented archived CERT research families, not every individual test identifier across the reported 17,199,761 configurations. Historical results remain conditional or open according to their original evidence.

## New JS-QDW derivation
For an upper-half-plane spectral node X=x+iy with x>=2y>0, let f(h)=-log((x^2+(2h-y)^2)/(x^2+y^2))/2 for 0<=h<=y. Its curvature satisfies -f''(h)=4(x^2-(2h-y)^2)/(x^2+(2h-y)^2)^2 >= 1/x^2. Hence g(h)=f(h)+h^2/(2x^2) is concave, g(0)=0, and for 0<h<=y,
f(h/2)/(h/2)-f(h)/h >= h/(4x^2).
Let S(h)=J(h)/h and G(h)=S(h/2)-S(h). With all other node contributions nonnegative under the inherited spectral geometry, select a dyadic h satisfying y/4<h<=y/2 (initial height at least y/2). Then G(h)>=y/(16x^2)>= (2y/(x^2+y^2))/32. The hypothetical synthetic node at rho=1/2+1/(2T)+iT has normalized slope 1/16, so some such filter increment is at least 1/512, even as the relevant scale tends to zero. This is a conditional consequence, not an actual off-line-zero discovery or independent novelty claim.

## Fresh phase evidence
Parent manifest 75/75; 30 inherited segment hashes unchanged. Five new complete 256-node quadrature segments cover 32032–33311, adding 1280 nodes. Cumulative order-2500 grid 13801/45001; 31200 missing (0–26999 and 27832–32031). 18200 accumulated partial coefficient rows. Synthetic exact rational tests 582/582 (525 curvature, 25 scale, 25 slope, 7 geometry). Full moment order 2000, Toeplitz dimension 1166, tail support dimension 500, numerical tail uncertainties 839900, 6200 Cayley checks are inherited. No fresh moment reconstruction, root refinement, matrix expansion or formal Lean proof. Independent gates 0/8. RH/GRH remain open.
