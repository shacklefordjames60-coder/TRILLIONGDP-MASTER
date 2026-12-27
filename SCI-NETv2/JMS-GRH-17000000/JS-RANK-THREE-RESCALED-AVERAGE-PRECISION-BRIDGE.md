# JS — rescaled characteristic-zero average and precision bridge

Status: source-dependent mathematical construction by rescaling the explicit invariant-average witness, not a fresh Lean replay, not genuine principal-level Hecke data, not independent RH. Separate reconstructed numerical benchmark remains 1048.26974 vs 2.

Inputs of bdebcc335b36280c11a908b1a2f0e260b76849ae: P=p=5, N=400, k=3, n=5^100, ell=200, c0=3600, C_pair=199, C_avg=2450 (exact carry maxima). Source pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207; InvariantAverage.lean averagePart and exists_isAverage; AveragingMap.lean frobContraction, partialAverage and exists_average_mem_defectConditions_and_dvd_sub; ElementaryDivisorTheorem.lean IsEdgeCondition and the near-inverse lemma.

## Avoid changing the core average proof

Write A0=N*c0=1440000, A_pair=N*C_pair=79600, A_avg=N*C_avg=980000. Let d_pair=A0-A_pair=1360400 and d_avg=A0-A_avg=460000. Use the original source b0 with b'=product of multinomials; then b0=p^d_pair b1 where b1 is integral, and b1*b'=p^A_pair. Adjointness follows by cancellation in the domain.

For degrees <= D, every original invariant-average coefficient weight eta0=p^c0/multinomial is p^(c0-C_avg) times the integral eta1=p^C_avg/multinomial. InvariantAverage.averagePart is a difference of traces applied to scaled coefficients, linear in eta. Its explicit sum over d<=D is therefore divisible by this scale as a linear functional; none of the weights at degrees >D is used. AveragingMap.frobContraction applies tensorDual to N linear forms. By multilinearity the original full average Av0 built from these explicit functionals equals p^d_avg Av1 with Av1 integral. This is a rescaling of the explicit witness, not an assertion that an arbitrary black-box existential matrix is divisible.

Invoke the original source average construction at precision cPrime (the source construction permits any cPrime). It gives
  high-defect coefficients of g Av0 h divisible by w^cPrime, threshold 9 k cPrime;
  pairing_b0(h', Av0 h - p^A0 h) divisible by w^cPrime on allEdgesForms.
Dividing the first congruence by p^d_avg gives precision cPrime-2d_avg in powers of w (w^2=p); dividing the second by p^(d_pair+d_avg) gives
  pairing_b1(h', Av1 h - p^A_avg h) divisible by w^(cPrime-2(d_pair+d_avg)).
The latter division is exact cancellation in a domain. No loss is hidden.

## Precision choice and near inverse

Set C=A_pair+A_avg=1059600 and c=2C+2=2119202. Choose cPrime=c+2(d_pair+d_avg)=5760002. Then cPrime-2d_avg>=c and cPrime-2(d_pair+d_avg)=c. Thus at threshold h=9kcPrime=155520054, Av1 meets the target defect congruence w^c, and the pairing congruence with scale p^A_avg at the same precision. The allEdgesForms condition at c follows from the usual source condition with threshold 9kc and monotonicity of the larger threshold.

The proof of pairingMap_mul_nearInverse_one uses only b1*b'=p^A_pair. In the proof of IsEdgeCondition.pow_dvd_mul_sub_smul_one the scalar of Av1 is p^A_avg; sum the edge congruences and use the same Q' and R' with R'Q'=1. This gives
  Add * Inv = p^C I mod w^c.
The generic linear-algebra lemma exists_finset_card_le_smul_top_le_sup_span already accepts an arbitrary scalar a and precision u. Set a=p^C, u=w^(c-1); p^C w divides u because 2C+1=c-1. Therefore the original finite-generator argument can be reused without changing its proof, with the modified residue space at h. The outer determinant bounds are unchanged. The actual statement interfaces hard-code c0 and still need the generalized wrappers and machine verification.

Compared to the original source near-inverse exponent 2880000, C is 63.21% lower. The construction precision cPrime=5760002 is about 20% lower than original 7200000. The new defect threshold 155520054 is about 20% lower than 194400000. For t=h/3=51840018, the source dimension criterion gives theta=8*N*k*t*P^2/n = 1.5771607184050132e-57, below 2e-57. The smaller central exponent and threshold coexist rather than trading one for the other. None of this is an actual matrix computation.

Validation: 10 exact integer checks of cancellation, precision divisibility, threshold monotonicity and dimension parameters; exact carry maxima checked in previous checkpoint. Mathematical proof is conditional on the original explicit invariant-average and all-edge constructions. No formal integration yet. Next: audit the source lattice endpoint determinant bounds and test whether a single generalized colength theorem can combine the modified central scalar with both ends. This method can reuse existing invariant-average constructions rather than rebuild them for each numerator scale.
