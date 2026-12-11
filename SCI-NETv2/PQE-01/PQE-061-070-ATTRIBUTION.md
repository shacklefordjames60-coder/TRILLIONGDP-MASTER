# JShackleford PQE-061–070
Project originator and attribution: James Marcelle Shackelford (JShackleford), Trillion GDP Consulting. AI-assisted implementation and derivation. Project labels do not assert priority, legal inventorship, or validated scientific breakthroughs.
SIMULATED / FINITE-MODE MODEL / NOT COSMOLOGICALLY VERIFIED.

JSPIE-01, JCEF-01: I=exp(g phi), V=phi^2/2. Qdot=P/(a I^2), Pdot=-k^2 I^2 Q/a. E=|P|^2/(2I^2), B=k^2 I^2 |Q|^2/2. rho_gamma=sum w(E+B-k/2)/a^4. phi_ddot+3H phi_dot+phi=2g sum w(E-B)/a^4. Total continuity: rho_dot=-3H phi_dot^2-4H rho_gamma. Hdot=-kappa/2 (phi_dot^2+4 rho_gamma/3); H^2=kappa rho_total/3. Five selected modes, equal weights .05, initial phi=1, phi_dot=0, a=1, instantaneous vacuum, t=0..20. No physical units or continuum renormalization.

Local execution: 16 coupled runs (DOP853 and RK45), 3 prescribed-source controls. 2001 sampled times per run. Eight coupled configurations:
g,kappa,final_scalar,final_em,peak_em_fraction,final_a
0,0,.5,0,0,1
.3,0,.00554005383343,.494459946167,.999780368491,1
.7,0,.383522441171,.116477558829,.998777558031,1
1.2,0,.229742026705,.270257973295,.974108301572,1
0,.15,.0158452858075,0,0,3.27373065737
.3,.15,.015227153943,.000429127458269,.0312687531205,3.26696733786
.7,.15,.00888841501435,.00481460519867,.396651937184,3.20432700601
1.2,.15,.00235151591175,.00821865613205,.999989724048,3.01348546819
Reported DOP853 diagnostics: max continuity residual 7.916446560785051e-10; Friedmann residual 1.1356887652524961e-13; max Wronskian residual 3.1923574894676676e-11. Cross-method maximum absolute final occupation difference 3.9866243639608e-10. All 16 coupled runs passed their assertions. Two of three prescribed-source controls passed Wronskian threshold 1e-7; strong g=1.2 failed (2.9231366249771185e-6) even at rtol=1e-13. Retained as failed diagnostic; its occupation and energy not qualified. Prescribed-source controls at g=.3,.7 produce final EM energies 2.34581122951 and 7964.70771863 while scalar energy stays .5, as expected for external driving, not a closed physical model. Initial failed assertion led to reporting control failure separately, not lowering threshold.
JShackleford finite-reservoir bound (JFRB-01): in nonexpanding coupled model, rho_gamma<=initial rho_total if scalar energy nonnegative. In expanding solutions H>=0, total density nonincreasing if rho_gamma>=0. Mode occupation n=H_k/k-1/2 is instantaneous basis dependent; no asymptotic photon claim. For a pure symmetric two-mode Gaussian pair, conditional E_N=2 asinh sqrt(n). Scalar treated classically; full quantum information conservation not tested.
Limitations: finite baseline subtraction is not covariant renormalization; selected weights are not continuum quadrature; isotropic stress assumed; no Schwinger production, physical calibration, inflationary fit, independent solver library, interval arithmetic, remote CI or independent review. Public branch; main unchanged.
Reproduce: python pqe_061_070.py. Source expected git blob 743c704465f701c10803181a1e6f53c14121c8e6.
Reference: https://doi.org/10.1103/PhysRevD.98.063534 .
