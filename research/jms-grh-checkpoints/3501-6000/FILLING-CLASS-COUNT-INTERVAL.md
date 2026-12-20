# Filling: isolate the class-count interval

Source: [pinned Setup.lean, second moments and admissibility](https://github.com/leanprover-community/riemann-hypothesis/blob/7debf309b516d638efd26ab3da8f8975bae00ac5/src/New/Spanning/Unfolding/Setup.lean#L531-L600).

Write C for the source class count, D for the number of Bessel coordinates, R for the size of the reduced Bessel subgroup, G for the Bessel degree product, and μ for the mass. Work on the positive domain (in particular μ>0). The source defines sourceDim=CD, mainSecondMoment=(CD)^2/(Gμ), identitySecondMoment=RCD. Thus the two moment hypotheses are exactly
```
b^(11kf) R G μ / D ≤ C ≤ (M/b^6)^(kf) R G μ / D.
```
Do not divide by an uncertified lower bound or transfer proxy data to this interval. In a repeated local system with d indices and degree g, G/D=(g/d)^f; otherwise retain the product across places.

Write W=unipotentOrder, s=siegelConst, A=(1+b^(-9)) openCellConst^f / volÔ^n, and B=unipotentCovolume × frameScaleProd. The third hypothesis, scaledSiegelConst_le, reduces as follows:
```
R W C s ≤ A [(CD)^2/(Gμ)] G (B/D)^2
        = A C^2 B^2 / μ.
```
Hence, when A B²>0, it adds the lower threshold C ≥ R W s μ/(A B²), with no Bessel degree or cardinality left in this threshold. A necessary integer feasibility check is that the ceiling of the larger lower threshold does not exceed the floor of the moment upper threshold. Even a nonempty integer interval does not certify the actual C.

For a genuine certificate, bound or count C, obtain compatible R, G/D, μ and the Siegel and covolume constants, and test the source inequalities in the indicated directions. This algebra does not compute those inputs or settle any other admissibility requirement, class evaluations, or pairing.

Exact integer cross-multiplication replay: C,D=1..8, R=1..6, G,μ,L=1..4, U=L+3, scaled example A=2,B=3,W=5,s=7. Both original-vs-reduced predicates agreed on all 24,576 tuples. This is a finite algebra check, not a Lean replay or an actual Filling instance. No change to the benchmark or proof status.
