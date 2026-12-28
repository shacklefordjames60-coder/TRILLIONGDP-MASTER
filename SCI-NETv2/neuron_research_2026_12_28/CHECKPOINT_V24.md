# SCI-NETv2.4 — offline plasticity and temporal readout

Synthetic research only. Adds offline all-to-all trace STDP for excitatory edges in [0,1], simultaneous-event batching (no contribution from the current batch to its own traces), nonmutating pruning preview, and supervised nearest-centroid classification. Accepts arrays of spike times in ms, including the shape returned as `spikes` by v2.3. No online network weight feedback or HH coupling; integration with the prior network was not executed. Pruning is a preview, not structural reconfiguration. Weights are dimensionless and not directly mapped onto v2.3 voltage-equivalent weights.

STDP: exponential trace decay tau=20 ms; at each event batch delta=0.01*pre_trace for a post spike minus 0.012*post_trace for a pre spike; clip to [0,1]. Temporal features per channel: spike count and exponential traces with tau 20 and 80 ms evaluated at readout. Class centroids are fitted using training samples only. Two ordered four-spike channels with opposite timing order distinguish classes; all samples have identical per-channel counts. 24 train examples and 40 disjoint held-out examples, with deterministic shifts and jitter. This intentionally simple synthetic task does not establish generalization to natural data. Count-only comparator ties and predicts class zero.

Run `node test_temporal_learning.mjs`. Fifteen checks executed directly in a JavaScript runtime before serializing these functions; standalone Node module load and earlier suites not rerun. No deployment or main branch changes.

## Results
```json
{
  "checks": [
    "causal potentiation",
    "anti-causal depression",
    "isolated simultaneous pair neutral",
    "upper weight saturation",
    "lower weight saturation",
    "input edge immutability",
    "pruning preview partitions",
    "identical counts obscure order",
    "held-out temporal classification",
    "count baseline chance level",
    "deterministic replay",
    "invalid time ordering rejected",
    "invalid signed weight rejected",
    "missing class rejected",
    "distinct train/test fixtures"
  ],
  "benchmark": {
    "training": 24,
    "heldout": 40,
    "temporal": {
      "correct": 40,
      "total": 40,
      "confusion": [
        [
          20,
          0
        ],
        [
          0,
          20
        ]
      ]
    },
    "countBaseline": {
      "correct": 20,
      "total": 40,
      "confusion": [
        [
          20,
          0
        ],
        [
          20,
          0
        ]
      ]
    },
    "causal": 0.5060653065971263,
    "antiCausal": 0.4927216320834484,
    "simultaneous": 0.5
  }
}
```
