# SCI-NETv2.2 — numerical dynamics reference
2026-12-28. Research-only. No deployment.
Local Python unittest run: six tests passed (singularities, resting state, rate convergence, adaptation, STDP, invalid input).
Run: python -m unittest -v test_neural_dynamics

Classical HH parameterization: C=1 uF/cm2, gNa=120, gK=36, gL=.3 mS/cm2, ENa=50, EK=-77, EL=-54.4 mV. Reference: https://neuronaldynamics.epfl.ch/online/Ch2.S2.html (general HH equations; its fitted cortical parameters differ), https://pmc.ncbi.nlm.nih.gov/articles/PMC3059364/ (closely related classical parameterization with EL=-54.6). The leak reversal value used here is an explicit modeling choice.
Initial V=-65 mV; gates initialized at equilibrium for that voltage. Constant input I=5+3*2.7315=13.1945 uA/cm2; run 600 ms, discard first 100 ms; positive-going zero crossings with interpolation; rate calculated from first and last retained spikes.

| dt ms | retained spikes | rate Hz |
|---|---:|---:|
| .02 | 38 | 75.3186630405 |
| .01 | 38 | 75.3219897462 |
| .005 | 38 | 75.3228432986 |

Finest observed voltage range -74.7432002443 to 40.6786449913 mV. The discrete update balance residual 7.11e-15 mV checks arithmetic consistency only, not physical conservation or accuracy certification. The 80 Hz image claim is not reproduced with this parameterization.

Current sweep (dt=.02): 0 and 5: no sustained spikes after transient; 7: 58.3028 Hz; 10: 68.3096; 13.1945: 75.3187; 15: 78.6377; 20: 86.4598. 
Adaptive LIF reference: same drive, 1000 ms, adaptation disabled 54 spikes, adaptation enabled 22 spikes. This is a joint adaptation/threshold effect, not an energy-efficiency measure. STDP is bounded pairwise function, not integrated network training.

SCI-004 implemented local HH reference; SCI-005 evaluated in specified numerical model only; SCI-006 partial adaptive LIF reference (not coupled HH network); SCI-007 bounded STDP reference; SCI-008 preliminary threshold feedback test, no stability proof. Remaining checkpoints pending.
No biological observation, firing-rate equivalence, formal certification, independent solver cross-check, or AGI claim. Existing repository tests not executed.
