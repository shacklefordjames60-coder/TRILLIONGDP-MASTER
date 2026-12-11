# JShackleford PQE-071–100
Project originator and project-specific research attribution: James Marcelle Shackelford (JShackleford), Trillion GDP Consulting. AI-assisted derivation, implementation and testing. Established scientific results retain their provenance. No claim of scientific priority, independently established breakthrough, or legal inventorship.
Status: SIMULATED / NOT COSMOLOGICALLY CERTIFIED.
Reproduce: python pqe_071_100.py (numpy 2.3.5, scipy 1.17.0, mpmath 1.3.0). Tested source git blob 9c0d32ee6d55223bb5e893242eddbdf8b7c982a3.

## PQE-071–080
JSPE-01: prescribed source phi=cos(t), g=1.2, t=0..20, original five modes, symplectic frozen-I exact oscillator flow, fourth-order symmetric composition with z=1/(2-2^(1/3)), coefficients z,1-2z,z. 45 decimal digits. Normalization max residuals at 500,1000,2000 steps: 4.59512555e-36,5.98184318e-36,4.51928054e-36. Final energy: 332685022.022263,332685703.161419,332685745.778179. Relative occupation differences vs finest: 8.88715206e-5,5.23232423e-6. Prior DOP853 control failure retained; replacement passes same 1e-7 threshold. Residual is not solution error bound. Externally driven energy not physical closed-system energy.
JUQD-01: high-k instantaneous n~W^2/(4k^2), W=I'/I; baseline-subtracted energy diverges quadratically as W^2 K^2/(8 pi^2 a^4). At A=.5,x=1, ratios 4k^2 n/W^2 for k=10,20,40,80,160: 1.0108152457,1.0026801935,1.0006685938,1.0001670579,1.0000417591. Leading counterterm identified, not full covariant renormalization.
JSTQ-01: weak-pulse energy upper tail fraction exp(-4K^2)*(1+4K^2+8K^4); at 6, 3.04313536e-59; below .005, 1.66654167e-13. Born approximation only, not full nonlinear tail bound.

## PQE-081–090
JShackleford Quantized Source Transfer Engine JQSTE-01: H/g = p a^dagger b^dagger + p^dagger a b (hbar=1); conserved Np+Na and Np+Nb. Standard trilinear Hamiltonian used as a finite quantum analogue, not derived scalar-QED or quantum gravity. Sector |N-m,m,m> has adjacent matrix element (m+1)sqrt(N-m). Full finite sector diagonalization. For initial pure source c_N, final B_{p,m}=c_{p+m} f_{p+m,m}; R_mn=sum_p B_pm B_pn^*. Pair state is maximally correlated, E_N=ln(sum_mn |R_mn|). Number-diagonal source yields diagonal R and separable photon pair state, despite correlated counts. Phase-twirled source yields same count distribution as coherent source. 12 truncated coherent-source cases, 300 Fock controls, one single-excitation Bell benchmark. Largest omitted coherent-state probability 1.56931378e-12 (N<=24, mu<=4). Max norm, charge conservation, count-diagonal differences: 4.44089210e-16,1.77635684e-15,5.55111512e-17. Bell log negativity ln2=0.69314718056.
mu,t,pairs,log_negativity,pump_entropy
.5,.2,.0198614151,.2806572160,.00002454961
.5,.5,.1186201162,.6649588885,.0030694947
.5,1,.3669138696,1.0384729213,.0453065671
.5,1.5,.4535044916,1.0444729358,.0532479121
2,.2,.0809802604,.5605050542,.0003226419
2,.5,.5199784571,1.2854030131,.0349251867
2,1,1.5706274487,1.7235757074,.2442510833
2,1.5,1.3497114251,1.5220267001,.1913871550
4,.2,.1661216566,.7914332653,.0011635490
4,.5,1.1660742495,1.7425272817,.1100600498
4,1,3.2021655783,2.0729340878,.3504598126
4,1.5,1.7500205629,1.6583915091,.4532973902

## PQE-091–100
JShackleford Source Coherence Transfer Bound JSCTB-01 (analytic, not independently reviewed): for source density matrix sigma, R_mn=sum_p sigma_{p+m,p+n} f_{p+m,m} f^*_{p+n,n}. Triangle inequality and Cauchy-Schwarz over p give sum_mn |R_mn| <= sum_NN' |sigma_NN'|. Thus output E_N <= ln(1+C_l1(sigma)) in number basis. At g*t=pi/2 source (|0>+|1>)/sqrt2 transfers to photon Bell pair, saturates bound. Project formulation based on known coherence and maximally correlated state mathematics; no novelty claim. Pair counts alone cannot certify entanglement; conditional phase-sensitive witness |R_mn|>0 (m!=n) is sufficient in restricted state family. No astronomical observation analyzed. No complete cosmological renormalization, continuum backreaction, gravitational quantization, interval proof, or independent CI/review. All assertions in tested script pass. Public research branch, main not changed.
References: https://doi.org/10.1103/PhysRevA.110.013712 ; https://doi.org/10.1103/PhysRevD.109.045015 .
