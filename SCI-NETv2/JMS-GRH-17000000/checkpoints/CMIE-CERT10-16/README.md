# CMIE-CERT10-16 — qualification extension
Parent: CERT09 commit 71c2e504f2da2f42786ef851b00ad118dce0edf6. All outputs producer-side and conditional. No new Jensen identities. 17,199,761 passing finite configurations, zero unresolved attempted identities, 0/8 independent gates, 0 independently certified artifacts. No RH/GRH proof.

Reproduce with Python 3, cryptography for simulation tests, assertions enabled, and CMIE-M110259.zip adjacent to this directory:
```
python moments_block.py 512
python moments_block.py 1024
python contour_exact.py
python refine_zeros.py
python -m unittest -v test_cert10_16
```
Verify packaged original SHA256SUMS before rerunning. Decimal moments use shared eta-kernel identity and analytic-strip trapezoid theorem, directed libmpdec 95-digit arithmetic; 0..96 on two grids, 388 comparisons to archived moments and 97 fresh cross-grid comparisons. The new contour code intersects both new moment intervals and forms a rational Taylor polynomial P of degree 192 for Xi(t)=sum (-1)^k J_k t^(2k)/(2k)!. For |z|<=32, |Xi(z)|<=2*32! by c>1 and the envelope exp(u/2-exp(u)), substitution v=exp(u), and the factorial integral. Cauchy bounds give the tail at radius T+1 by 2*32!*( (T+1)/32 )^194/(1-(T+1)/32). Add the exact coefficient radii times (T+1)^(2k). The actual acceptance tests use rational bounds; approximate errors printed in JSON are descriptive only. Each Bernstein subsegment of P has all control coefficients in a strict common half-plane at distance > error, so Xi, P and the chord are homotopic there, preserving winding. Argument-principle count equals the number of disjoint real sign changes, proving regional simplicity and completeness conditional on the analytic premises. T=6,8,10,12: counts 1,2,3,5; five final brackets each width 2^-62. These are overlapping regions, not eleven distinct zeros. All regions use 0<Re t<T, |Im t|<1/2. No global zero statement follows.

Lean drafts uncompiled, expected dependency revisions from existing upstream manifest only; run verify_lean.sh in reviewer-controlled environment, inspect actual build/axioms. The finite-data obstruction is a sequence perturbation outside the Hecke family, not a counterexample to GRH. Ed25519/SQLite receipt validation is simulation only; tests use ephemeral synthetic keys and in-memory databases. No real trust root or signed external decision. Independent qualification and production release remain blocked. 26 local tests passed (7 contour, 19 receipt).
