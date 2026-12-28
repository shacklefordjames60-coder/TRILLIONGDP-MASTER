# SCI-NETv2.6 — checkpoint batch SCI-003 through SCI-022

Research only. `node test_checkpoint_batch.mjs` runs the new reference. The functions were tested directly in a JS runtime with fetched v2.3 source; 40 prior JS checks were replayed after validating source blob identifiers. Standalone Node ES module imports and Python tests were not executed. No production changes.

HH: classical parameters, constant current 13.1945 uA/cm2, resting initial gates. Positive-going zero crossings feed a voltage-equivalent exponential synaptic trace into a separate LIF neuron; one-way illustrative coupling, no physical biological interface. 300 ms, rate computed after 100 ms. RK2 midpoint vs RK4 classical, same RHS; cross-method agreement is not independent external replication. LIF events grid-quantized.

Memory: two fixed 16-bit orthogonal bipolar patterns, integer Hebbian weights (no normalization needed for sign), deterministic sequential asynchronous updates, tie retains state. Energy E=-s^T W s/2, nonincrease follows from delta E=-(s_new-s_old)h_i for symmetric zero-diagonal W. Masked known bits clamped, unknown bits initialized +1. Seeded sampling without replacement within each corruption; 200 trials per condition, repeated masks possible. Not real-world data or biological memory. Exact arithmetic uses BigInt and alternating Taylor bounds for exp(-2.7315), not a compiled proof circuit. Scaling operation counts, not energy or wall-clock measurements. Evidence manifest is not a tamper-proof ledger or certification.

All 20 checkpoints assessed; see JSON for limitations and results. No existing files overwritten.
