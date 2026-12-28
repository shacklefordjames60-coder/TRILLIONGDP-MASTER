# SCI-NETv2.1 — Biological/artificial neuron research
Date: 2026-12-28
Status: analytical reference and proposed research architecture; not independently certified.

## Scope
Biological Hodgkin–Huxley (1952) dynamics versus a static weighted-sum/sigmoid artificial neuron. This additive research package does not replace the existing SCI-NET, MHD, or mathematical research engines. The original conversation supplied a repository outline, not the complete implementation. 

## Reproducible numerical comparison
Weights: (0.85, -0.60, 0.70, 0.45, -0.50), bias 0.20.
Reference inputs: (0.98, -0.51, 0.74, 1.01, -0.84).
Products: 0.833, 0.306, 0.518, 0.4545, 0.420.
z = sum(w_i*x_i)+b = 2.7315.
sigmoid(z) = 0.9388599967368074; derivative = 0.05740190326416938.
Modified input x2=-0.55 is a separate case: z=2.7555, sigmoid=0.9402232186555204, derivative=0.05620351775657389.
Activation is dimensionless, not a measured firing rate or probability of a biological event. The illustrated 80 Hz is unverified.

Run the arithmetic regression and generate the experiment records with:
    python3 neuron_reference.py

## Proposed mathematical architecture
Hodgkin–Huxley: C_m*dV/dt = I - g_Na*m^3*h*(V-E_Na) - g_K*n^4*(V-E_K) - g_L*(V-E_L).
Gating: dq/dt=alpha_q(V)*(1-q)-beta_q(V)*q, q in {m,h,n}.
Adaptive extension adds a separately specified adaptation current I_adapt.
Candidate hybrid: tau_m*dV_i/dt = -(V_i-V_rest)+D_i(t)+b_i-a_i(t).
Dendritic integration: D_i(t)=sum_k phi_k(sum_j w_kj*x_j(t)).
Candidate STDP: delta_w=A_plus*exp(-delta_t/tau_plus) for delta_t>0; -A_minus*exp(delta_t/tau_minus) for delta_t<0, delta_t=t_post-t_pre; define the simultaneous-spike policy explicitly.
Homeostasis: tau_theta*dtheta_i/dt=eta*(r_i-r_target).
These are proposed equations, not a calibrated coupled model. Units, parameters, spike rule, weight bounds and convergence must be specified before interpreting simulations.

## Existing architecture mapping (as supplied)
- bc/experiment_ledger.py: experiment provenance; separate reference and modified states.
- circuits/experiment_validity.circom: candidate fixed-point weighted-product constraints; sigmoid approximation and error bounds required.
- circuits/causal_validity.circom: proposed causal consistency specification; no formal proof supplied.
- graph/lineage.py and schemas/knowledge_graph.json: biological/artificial/hybrid lineage and evidence labels.
- tok/tokens.py: BIO_NEURON, HH_MODEL, AI_NEURON, SIGMOID, STDP, SPIKING, HOMEOSTASIS, LIMITATION_NOTE.
- scinet/causal/scm.py: distinct biological dynamics and artificial scalar computation; no direct causal isomorphism established.
- scinet/calibration/monitor.py and instrument/controller.py: five inputs plus bias; reference reset x2=-0.51; modified case x2=-0.55.
- scinet/contracts/scientific_contract.py: distinguish numerical verification, proposed models and observed biological evidence.
- scinet/federated/trainer.py: proposed adaptive learning, not an implemented federated system here.
- scinet/scios/orchestrator.py: ledger -> validity specification -> SCM -> hybrid solver -> diagnostics.
- mhd/core/state.py, solvers/rk2.py, diagnostics/invariants.py, tests/test_invariants.py: supplied MHD outline. Current-sheet and Orszag–Tang analogies are not validated neuroscience models. No conservation or Lyapunov result is established here.

## Planned expansion
neural/: hodgkin_huxley, artificial_neuron, hybrid_neuron, dendritic_engine, spiking_network, synaptic_plasticity, homeostasis, temporal_memory, energy_monitor.
verification/: numerical_stability, causal_consistency, convergence_analysis, lyapunov_analysis, reproducibility.
benchmarks/: firing_frequency, learning_efficiency, energy_efficiency, signal_propagation.
tests/: HH dynamics, artificial neuron, hybrid, plasticity, homeostasis.

## Checkpoints
SCI-001 arithmetic and SCI-002 derivative: independently recalculated in the conversation; executable regression included.
SCI-003 experiment separation: represented by distinct cases in this package.
SCI-004 HH simulation; SCI-005 biological firing frequency; SCI-006 hybrid integration; SCI-007 STDP; SCI-008 homeostasis; SCI-009 temporal memory; SCI-010 energy efficiency; SCI-011 formal circuit verification; SCI-012 independent reproducibility: pending.

## Scientific contract
No claim of consciousness, AGI, biological equivalence, clinical utility, formal circuit verification, stability proof, or measured energy efficiency. The existing repository tests were not run or independently verified. No deployment or automatic training is authorized by this package.
