# CMIE-CERT09 — arithmetic qualification extension

Parent: CMIE-CERT01-08, branch cmie/cert01-08-review, commit 752c85112a74223db558922c9414b0ef490aa880. This package adds producer-side qualification evidence, not distinct Jensen configurations or independent gate approvals. The aggregate remains 17,199,761 passing identities, zero unresolved attempted identities, 0/8 independently approved gates, 0 independently certified artifacts. RH/GRH remain open.

Reproduce with Python 3 (standard library only, assertions enabled). Place this directory alongside CMIE-M110259.zip and CMIE-M17000000.zip. Run:
```
python exact_arithmetic.py
python euler_qualification.py
python narrow_decimal.py
python -m unittest -v test_cert09
sha256sum -c SHA256SUMS
```
The final manifest covers packaged artifacts; regenerating JSON using another Python version may produce different serialized bytes, so verify the original before replaying. Decimal numerical comparisons use the existing archived dyadic intervals as references, not as inputs to new integration. Shared analytic premises: modular evenness, analytic-strip trapezoid bound, eta product, tail bound. 95-digit libmpdec directed arithmetic with correctly rounded transcendentals, exact rational Machin pi and cosine bounds; proposed node support is floating-point only, with rigorous outward omission and derivative checks. No claim of completely separate mathematical methodology or external evaluator. The four sample moments are 0,100,65542,1137922. Full moment archive reproduction is still outstanding.

Classical theta/eta identity proof in modular-identity.md uses standard modular-form theorems (not Lean checked). Number-field and local-factor comparisons strengthen G1/G3/G4. Eight tests pass; these are local checks, not independent assurance. Parent CERT archive's 160 manifest entries freshly verified. No Lean build, signed independent gate receipt, external review or universal proof. The preceding register is preserved; v1.6.0 is a qualification-only revision.
