# PQE-101–150 — JShackleford research and attribution
Project originator and project-specific research attribution: James Marcelle Shackelford (JShackleford), Trillion GDP Consulting. AI-assisted mathematical derivation and software implementation. No claim of independent scientific novelty, legal inventorship, or cosmological certification.

## PQE-101–110: JFOES-01
For transverse electromagnetic modes with external positive coupling I, W=I'/I and U=W'+W^2. The WKB frequency is k-U/(2k)+(U''-U^2)/(8k^3)+O(k^-5). Conformal energy H=(Omega^2+k^2+(W+Omega'/2Omega)^2)/(4Omega). Its fourth-order subtraction is Hct=k/2+W^2/(4k)+C4/k^3, C4=(W'^2+3W^4-2WW'')/16. This is a formal high-frequency adiabatic expansion, not a complete covariant stress tensor.

## PQE-111–120: JShackleford paired subtraction identity (JPSI-01)
Electric-magnetic imbalance D=B-E has counterterm Dct=W'/(4k)+B4/k^3, B4=(6W^2 W'-W''')/16. Exact symbolic identity C4'=2W B4 implies Hct'=2W Dct, consistent with H'=2WD. For any fixed time-independent comoving momentum window, subtracting both terms preserves the mode work identity and integrated energy exchange. A moving cutoff introduces boundary terms. Extending subtraction to k=0 would generally introduce an artificial infrared divergence; a fixed UV-only window or physical renormalization prescription is needed. Renormalization scheme dependence and curvature/trace anomaly terms remain unresolved.

## PQE-121–130: numerical tests, not a solved backreaction system
Three SymPy assertions passed. Gaussian pulse I=exp(A exp(-x^2/2)), five modes k=10,20,40,80,160 at each of three (A,x) configurations; two solver tolerances, 30 mode evaluations. Scaled residual R=k^4(n-W^2/(4k^2)) tends to C4.
A,x,C4,R160,relative_error
0.5,0,0.015625,0.015625915627806117,5.860017959147257e-5
0.5,1,0.0245784254236442,0.024579568989879785,4.652723743991949e-5
1,0.5,0.10141568849356035,0.10142145231983868,5.68336749859899e-5
Largest absolute tolerance comparison difference 3.0640281978300266e-8 in R. Numerical agreement supports the formal expansion but gives no certified uniform tail bound. No continuum scalar/gravitational backreaction solution executed. Finite counterterms, physical renormalization conditions and total covariant stress including source remain open.

## PQE-131–140: JShackleford asymmetric entanglement survival threshold (JAEST-01)
Initial state on |00>,|11> has equal populations and real coherence q/2, 0<=q<=1. Independent vacuum loss with transmissions a,b produces populations p00=(1+(1-a)(1-b))/2, p01=(1-a)b/2, p10=a(1-b)/2, p11=ab/2, off-diagonal rho00,11=q sqrt(ab)/2. For a,b>0, entangled iff q>sqrt((1-a)(1-b)). If either transmission vanishes, separable. Log negativity = ln(1+max(0,sqrt((p01-p10)^2+q^2 ab)-p01-p10)). 11^3=1331 grid cases passed density-matrix PSD, explicit partial-transpose and analytic threshold comparisons at stated tolerances. Equal transmission T: EN=ln(1+T max(0,q+T-1)). For q=1 and T=.5 EN=.22314355131420976; for q=.5 and T=.5 EN=0. This is a restricted vacuum-loss model, not a general cosmological noise channel.

## PQE-141–150: observational qualification plan
Witness |rho00,11|^2>p01 p10 requires phase-sensitive coherence and occupation measurements in a defined accessible mode basis. Counts alone cannot distinguish a coherent source from its phase-twirled version. A CMB power spectrum is not this witness. No observational data, cosmological likelihood fit or independent scientific verification performed. Code and results provide reproducible finite model diagnostics; no first-photon timestamp, full renormalized quantum gravity, or cosmological discovery claimed.
Run python pqe_101_150.py with numpy 2.3.5, scipy 1.17.0, sympy 1.14.0. Tested source git blob e7c03359abbbd84f337389dab86bd4242c27f766. All assertions passed locally. Public research branch; main unchanged.
References: Parker and Fulling, https://doi.org/10.1103/PhysRevD.9.341 ; Fulling and Parker, https://doi.org/10.1103/PhysRevD.10.3905 ; physical-scale adiabatic regularization, https://doi.org/10.1103/PhysRevD.109.045015 .
