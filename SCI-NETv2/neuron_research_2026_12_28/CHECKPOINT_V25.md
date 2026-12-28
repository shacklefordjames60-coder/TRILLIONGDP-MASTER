# SCI-NETv2.5 — integrated finite-epoch learning

Research-only. Reuses the actual v2.3 simulator and v2.4 STDP/centroid code, pinned source blobs a6b252d6bfd5a80671ef4b325adf4c0637adb964 and 43e34c9ecab9f98c543885baf3d4c4e85688cc4e for this replay. Each 400 ms simulation resets membrane state and uses the weight from the preceding epoch; STDP updates occur after each full simulation, not online during a timestep. The dimensionless plastic weight maps to voltage-equivalent synaptic amplitude by an explicit illustrative scale of 30; zero means no active edge. The example is a two-neuron feed-forward fixture with fixed drives 25 and 13; no objective optimization or learning convergence claimed. Frozen control uses same initial conditions and no STDP updates. Final probe is evaluated without further learning. Epoch cap 32. Separate readout fixture uses two uncoupled simulated neurons receiving early/late pulses. Train on 12 patterns, freeze classifier, test with distinct output spike patterns (exclude exact training duplicates), varying timing, pulse amplitudes and opposing constant drive offsets. This is a structured stress test, not stochastic noise or real data. Readout is separate from learned edge and does not establish an STDP-driven classification benefit.

Run `node test_integrated_learning.mjs`. Thirteen checks executed in a JavaScript runtime with the retrieved source functions loaded after checking blob identifiers; standalone Node ES-module loading and previous tests not rerun. No biological HH coupling, associative reconstruction, long-term memory proof, energy measurement, formal stability proof or deployment. No main branch changes.

## Results
```json
{
  "checks": [
    "epoch feedback continuity",
    "learned weight changes",
    "frozen control unchanged",
    "matched initial conditions",
    "learned weight changes final probe",
    "presynaptic count invariant in feed-forward fixture",
    "bounded weights",
    "zero weight supported",
    "deterministic replay",
    "epoch limit rejects",
    "nonfinite weight rejects",
    "heldout network readout",
    "stress fixtures retained"
  ],
  "learned": {
    "initial": 0.2,
    "final": 0.42943135425999984,
    "learn": true,
    "history": [
      {
        "epoch": 1,
        "before": 0.2,
        "after": 0.21644703788774933,
        "spikes": [
          19,
          5
        ],
        "updates": 21
      },
      {
        "epoch": 2,
        "before": 0.21644703788774933,
        "after": 0.24024583685364076,
        "spikes": [
          19,
          6
        ],
        "updates": 22
      },
      {
        "epoch": 3,
        "before": 0.24024583685364076,
        "after": 0.2788504018957405,
        "spikes": [
          19,
          6
        ],
        "updates": 22
      },
      {
        "epoch": 4,
        "before": 0.2788504018957405,
        "after": 0.30398372086618947,
        "spikes": [
          19,
          7
        ],
        "updates": 23
      },
      {
        "epoch": 5,
        "before": 0.30398372086618947,
        "after": 0.3293297591831875,
        "spikes": [
          19,
          8
        ],
        "updates": 25
      },
      {
        "epoch": 6,
        "before": 0.3293297591831875,
        "after": 0.3537773533391068,
        "spikes": [
          19,
          9
        ],
        "updates": 26
      },
      {
        "epoch": 7,
        "before": 0.3537773533391068,
        "after": 0.382719639369318,
        "spikes": [
          19,
          9
        ],
        "updates": 26
      },
      {
        "epoch": 8,
        "before": 0.382719639369318,
        "after": 0.42943135425999984,
        "spikes": [
          19,
          9
        ],
        "updates": 26
      }
    ],
    "initialProbe": [
      19,
      5
    ],
    "finalProbe": [
      19,
      9
    ]
  },
  "control": {
    "initial": 0.2,
    "final": 0.2,
    "learn": false,
    "history": [
      {
        "epoch": 1,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 2,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 3,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 4,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 5,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 6,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 7,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      },
      {
        "epoch": 8,
        "before": 0.2,
        "after": 0.2,
        "spikes": [
          19,
          5
        ],
        "updates": 0
      }
    ],
    "initialProbe": [
      19,
      5
    ],
    "finalProbe": [
      19,
      5
    ]
  },
  "readout": {
    "training": 12,
    "stress": [
      {
        "noise": 0,
        "examples": 20,
        "duplicatesExcluded": 0,
        "correct": 20,
        "confusion": [
          [
            10,
            0
          ],
          [
            0,
            10
          ]
        ]
      },
      {
        "noise": 2,
        "examples": 20,
        "duplicatesExcluded": 0,
        "correct": 20,
        "confusion": [
          [
            10,
            0
          ],
          [
            0,
            10
          ]
        ]
      },
      {
        "noise": 5,
        "examples": 20,
        "duplicatesExcluded": 0,
        "correct": 20,
        "confusion": [
          [
            10,
            0
          ],
          [
            0,
            10
          ]
        ]
      }
    ]
  }
}
```
