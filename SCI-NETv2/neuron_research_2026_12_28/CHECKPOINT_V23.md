# SCI-NETv2.3 — bounded spiking network

Date: 2026-12-28. Synthetic numerical research only.

Adds a separate deterministic JavaScript reference with signed excitatory/inhibitory edges, one-step spike delivery, exponential synaptic traces, saturating dendritic integration, voltage reset/refractory period, optional adaptation and bounded threshold feedback. Temporal readout is a decaying spike trace, not learned long-term memory. No coupling to HH solver or STDP training in this increment.

Model: D=30*tanh(E/30)+30*tanh(H/30), H<=0; V_target=-65+external+D-adaptation; exact frozen-target leaky update per timestep; spike when V>=theta; 2 ms refractory. Synaptic decay 8 ms, voltage time constant 20 ms, adaptation 100 ms, rate estimate 200 ms, memory trace 50 ms. Parameters are illustrative. Signed outgoing weights follow assigned E/I source type. Delay is one discrete update; spike timing is grid-quantized. No physical calibration or general stability proof.

Run `node test_spiking_network.mjs` from this folder. The twelve regression checks were executed directly in a JavaScript runtime before serializing the functions into ES modules. Node module loading and prior Python suites were not tested in this increment. Operation counters are not power or energy measurements. No changes to main or deployment.

## Results
```json
{
  "checks": [
    "silent baseline",
    "excitation reaches postsynaptic neuron",
    "inhibition reduces postsynaptic firing",
    "adaptation changes bounded thresholds",
    "equal pulse counts, distinct temporal trace",
    "deterministic replay",
    "refractory spacing",
    "sign constraint",
    "time grid rejection",
    "combined drive rejection",
    "duplicate edge rejection",
    "bounded finite state"
  ],
  "benchmarks": {
    "excitation": {
      "counts": [
        19,
        12,
        12
      ],
      "trace": [
        2.3144910154884903,
        1.3729079957563104,
        1.666813079151529
      ],
      "threshold": [
        -50,
        -50,
        -50
      ],
      "events": 38,
      "neuronUpdates": 2400
    },
    "inhibition": {
      "counts": [
        19,
        6,
        12
      ],
      "trace": [
        2.3144910154884903,
        0.5144667827613726,
        1.666813079151529
      ],
      "threshold": [
        -50,
        -50,
        -50
      ],
      "events": 50,
      "neuronUpdates": 2400
    },
    "adaptive": {
      "counts": [
        12,
        6,
        6
      ],
      "trace": [
        1.4381186195466256,
        1.0386458876363451,
        1.0513214229483943
      ],
      "threshold": [
        -50.48392775052005,
        -52.37371970807231,
        -52.37827190190559
      ],
      "events": 30,
      "neuronUpdates": 2400
    },
    "early": {
      "counts": [
        6
      ],
      "trace": [
        0.06085734832205048
      ],
      "threshold": [
        -50
      ],
      "events": 0,
      "neuronUpdates": 600
    },
    "late": {
      "counts": [
        6
      ],
      "trace": [
        1.0007775965817214
      ],
      "threshold": [
        -50
      ],
      "events": 0,
      "neuronUpdates": 600
    }
  }
}
```
