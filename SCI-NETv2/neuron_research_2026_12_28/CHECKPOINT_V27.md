# SCI-NETv2.7 — SCI-023–032
Research-only. Run `node test_checkpoint_023_032.mjs`. All 22 checks ran directly in the JS runtime before serializing functions. Standalone Node imports and prior suites were not rerun. Source HH RHS copied from verified v2.6 blob d753fed24c52968fafc489a44ebcf98f7b254e87.

Bidirectional coupling: artificial spikes increment feedback trace p, decay 10 ms, added current G*tanh(p), bounded G<=3 uA/cm2. HH spikes increment q; q drives the LIF neuron. RK4 with frozen current per step. Online STDP uses pre-event traces and simultaneous batch updates; the next step uses current weight. Three feedforward neurons, illustrative 30 mV conversion. Only one excitatory synapse plastic.

Memory experiments are abstract state and template models, not biological memory or integrated SNN memory. Consolidation control has no rehearsal; state updates every five steps. Hierarchy returns null on a tied branch. Working memory is scalar gated state. Homeostasis is a scalar normalized linear plant with error recurrence e[k+1]=(1-g)e[k], contractive for 0<g<2; not a proof for spiking networks.

Filtering: 1000 samples of sin(.015*k) plus seeded uniform [-1,1] perturbations, EMA alpha=.2, compared with direct convolution. No general noise robustness. Compression removes a weak skip edge, preserves counts but changes spike timings; no lossless or energy claim. Independent verification remains partial: alternate mathematical formulation, no external reproduction. No deployment, no master changes.
