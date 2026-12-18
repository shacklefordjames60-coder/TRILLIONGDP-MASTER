# CMIE: reproducibility review brief

Project: JMS-GRH-17000000 / Certified Mathematical Intelligence Engine (CMIE). Research attribution: JShackleford.

## Requested review

Choose one limited result, identify the exact claim, and run the available checks without relying on the reported output. Record the exact revision, method, result, and any dependency or qualification. Treat a missing executable or missing input as a blocker, not as a pass.

## Pinned project checkpoints

- [Small-prime four-edge numerical enclosure](./JS-HECKE-RANK-THREE-FOUR-STEP-MEMORY.md): latest computed enclosure on that grid is 4310.571734 to 4310.571735 against target 2. This is an upper certificate for one restricted example; failing to certify 2 is not a counterexample to the underlying inequality.
- [Joint slack](./JS-HECKE-RANK-THREE-JOINT-SLACK-BLOCK.md) and [scalar history](./JS-HECKE-RANK-THREE-SCALAR-HISTORY-FIBER.md): exact model checks for narrower reductions, not a fresh small-prime trace result.
- [Prefix-sum checkpoint](./JS-HECKE-RANK-THREE-SCALAR-FIBER-PREFIX.md): 10,800 direct arithmetic comparisons of the clipped affine formula, including 938 with a crossing inside the interval. To spot-check the arithmetic without repository credentials, use P=5, L=0, U=10, A=10, B=0. Compare direct evaluation of max(0,min(10+20a,25a)) for integers a=0 to 10 against the prefix formula. The agreed sum is 1195. This exercise verifies an arithmetic identity, not the Hecke hypothesis.

## Boundaries

The project has not established the required uniform Hecke bound, an independent proof of the Riemann hypothesis, independent certification, or a fresh Lean replay for these notes. Reported model checks were producer-run. No private material or third-party correspondence is included.
