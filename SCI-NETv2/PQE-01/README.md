# JShackleford PQE-01: PQE-021–030
Date: 2026-12-10. Status: SIMULATED / NOT COSMOLOGICALLY VERIFIED.
Run: python pqe_021_030.py (requires NumPy and SciPy).
Model: a(eta)=sqrt(1+eta^2); canonical tensor mode u''+(k^2-(1+eta^2)^(-2))u=0.
Positive-frequency finite-window initial conditions; outgoing Bogoliubov coefficients. No actual astronomical measurements.
Local execution: 20 ODE configurations (5 zero-potential controls, 15 bounce runs) plus 5 witness cases. All script assertions passed.
k,n_L40,n_L80_tight,relative_window_shift,log_negativity
0.25,29.58126687,29.58138555,4.01184e-06,4.7901318
0.5,4.382732398,4.382727444,1.13048e-06,2.9693664
1,0.2912636918,0.291263817,4.29617e-07,1.0328517
2,0.003193423076,0.003193419437,1.13973e-06,0.11296063
4,7.59565348e-07,7.595770853e-07,1.54524e-05,0.0017430742
Max normalization residual: 9.284125690456335e-10.
Symmetric Gaussian witness W=M-N, N=T*n+(1-T)*thermal, M=T*c*sqrt(n*(n+1)); W>0 certifies entanglement in this model. Log negativity uses natural logs.
Witness cases (n,c,T,thermal,W):
1,1,1,0,0.41421356237309515
1,0,1,0,-1
1,1,0.5,0.1,0.15710678118654753
1,1,0.5,1,-0.2928932188134524
100,0.99,1,0,-0.5062313509031924

Limitations: finite-window and single-solver results, not interval certified; prescribed bounce background requires NEC violation in flat Einstein gravity and lacks a self-consistent matter model. Coherence parameter is a Gaussian covariance ansatz, not a calibrated cosmological decoherence channel. Positive W is a witness, not an observational detection; non-Gaussian states require care. Maxwell conformal vacuum produces no photons from this background alone. Backreaction, realistic reheating and observational transfer functions not computed. Neither the first entangled state nor dark energy is explained. Project naming does not assert novelty or priority.
Research reference: https://doi.org/10.1103/PhysRevD.107.063503 ; https://doi.org/10.1103/PhysRevD.101.043511 ; https://doi.org/10.1103/PhysRevD.96.083511
