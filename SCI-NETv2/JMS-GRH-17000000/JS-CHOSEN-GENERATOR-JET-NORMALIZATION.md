# JShackleford / Miles — chosen-place generator for integral jet normalization
2026-12-27 04:30 ET. Source-dependent symbolic proposal with exact source ingredients, not independent RH or fresh Lean replay.

Pinned upstream lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207:
- New/Derivatives/Field/ChosenPlaces.lean (piM, piM_mul_star); New/UpperBound/Seesaw/LevelIdeles.lean (absNorm_piM).
- New/UpperBound/Seesaw/AdmissibleCombinations.lean, isAdmissibleCombination_schrodingerOp (894).
- New/UpperBound/Kernels/ThetaLiftGauge.lean, smul_schrodingerOp_mem_standardData (423), vacuumScale_pow_smul_vacuumDatum (455), pairWeil_mem_standardData.
- New/Derivatives/Vacuum/IntegralVacuum.lean, standardData V delta for delta in O_K; New/Derivatives/Vacuum/Divisibility.lean, norm_jet_jetSeries_le_one.
- New/UpperBound/Kernels/DefiniteKernelSize.lean (modKernelScale, integral and size wrappers); New/OneLift/ComparisonOperator/FirstFactors.lean (normQ_mul_M_pow_mem_modulus).
Predecessor 855307c3a73d725ed78f615e8c53c64d7b92df54.

## Replace an unnecessary rational generator by the real chosen-place generator
The old size wrapper uses rational M² to make a datum standard at the places above a rational prime p. Directly shrinking this scale without verifying integrality would be invalid. But the source explicitly defines piM=conj(image(piMBar)) for piMBar in O_K, piM*conj(piM)=M, absNorm_E((piM))=M^f. The modulus is supported on the chosen places: twistModulus ϑ 2 has ideal Q_ϑ * (piM)^2. Define
  g_K=(conj(piMBar))² in O_K, g=image(g_K)=piM², delta=conj(g_K)=piMBar².
Then q*g belongs to the twisted modulus ideal, q=ϑ.normQ, by the same product-of-ideals argument as the source's q*M² membership: piM belongs to its own principal ideal; q lies in the product of twist places. The unit-modulus kernel also admits this choice. The orientation matters: g, not its conjugate, must generate the chosen factor.

Use the already-general Fourier inversion lemma isAdmissibleCombination_schrodingerOp for g in O_E, not the wrapper specialized to a natural N. It produces translates y with conj(g)y integral away from q and coefficients cleared by absNorm_E((g))^card(N×L). For p coprime to q, these are standardData V delta because image(delta)=conj(g); the source standardData accepts an integer in K. Thus the argument of ThetaLiftGauge.smul_schrodingerOp_mem_standardData applies with this algebraic generator, keeping all q,p and datum hypotheses. The Fourier denominator is (M^(2f))^card(N×L), since absNorm_E((g))=M^(2f).

The general jet integrality theorem uses the scale conj(delta)*dK*jetScale, i.e. g_K*dK*jetScale. Therefore a replacement nonzero common scale is
  M^(2f*card(N×L)) * vacuumScale^card(N×L) * (g_K*dK*jetScale)^n.
It is independent of the twist, choice and adelic points, just like the original scale. PairWeil preserves the standard-data module. The original denominator coefficient was M^(4f*card(N×L)), so the existing exp(x1) size bound for that prefactor and the residue-ring count remains valid. These are explicit source-level arguments for integrality, but the generalized wrapper is not yet formally replayed. Reselect all common integral-and-small witnesses; do not claim the old rational scale can simply be divided without redoing this check.

## Archimedean consequence
Every complex automorphism restricts to one of two embeddings of the imaginary quadratic K. Since piMBar*conj(piMBar)=M, |sigma(g_K)|=M, rather than M² for the old rational scale. Insert c=g_K*dK in the exact kernel growth proof from 04:00:
  rho_n² = M²*dK²*(2n+2)/Omega.
With prior n<=x^15b, dK<=x, Omega^-1<=x^13 and R_rows<=x^6, the bound log(R_rows*rho_n²)<=2log M+B+37log x<=45.001B. The earlier short-basis bound still meets rho_n. Keep the cleared unit columns, averaging <=11.5005m nontrivial columns over the m lifts, and retain the previous hook bound (20.022042004 m q_j B). With q_j<=fb/3839, other first-factor and gluing terms unchanged,
  average per-lift coefficient <= (20.022042004+45.001*11.5005)/3839+0.042
    =0.18202501758...<0.183.
Thus the chain bound coefficient becomes 0.732faB (m²<=4x and prior conditional paired-adjoint propagation), instead of 1.26faB. Keep +fa separately. With A=21/100000000 from 02:30, the source-dependent envelope is
  [(0.872593+(64/15)*A)/B+(16+26*A)/B²]/(1-4/B²) <=8.726e-13,
B>=10^12. Former ceiling 1.401e-12, about 37.7% lower. No effect claimed on independent reconstructed benchmark 1048.26974 vs target 2.

Validation: 4224 nonzero quadratic-integer fixtures in K=Q(sqrt(-9239)), using basis omega=(1+sqrt(-9239))/2, omega²=omega−2310. Checked conjugation orientation and exact norm of the squared generator, plus 12 rational scale/envelope checks, total 8460 comparisons. These verify the algebraic identities and arithmetic, not actual principal-level primes or the p-adic source proof. The source ingredients give a specific formalizable interface change. No fresh Lean replay, genuine principal-level weighted pairing or independent proof. Reuse: distinguish a principal ideal's chosen generator from the product with its conjugate, preserving the correct p-adic orientation and using the archimedean norm of the actual generator. Next: re-examine remaining scalar height interface or prioritize independent formal replay of the generalized lemma, rather than arbitrarily lowering integral scales.
