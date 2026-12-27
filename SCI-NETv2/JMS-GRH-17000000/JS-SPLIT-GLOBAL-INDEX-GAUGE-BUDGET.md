# JS — separate global index and gauge errors

Status: source-derived mathematical interface refinement from already established local branch inequalities; no new Lean replay, genuine Hecke matrix, or independent RH proof. Separate reconstructed benchmark remains 1048.26974 vs 2.

Pinned lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207. LocalDivisibility.lean exists_colengthDvd_gaugeLe_compositeLift and exists_err_gaugeLe_compositeLift; newly fetched grh/src/New/Reduction/ShortAndEnough.lean (divisibilityError, gainExponent, log_invGainFactor_le, finrank_sourceForm_le_two_mul, indexLe_of_mem_image_normalizedPoincare, indexLe_normalizedPoincare); grh/src/New/UpperBound/Size/Estimates.lean allowedLoss and sum_allowedLoss_mul_log_le; MainInequality.lean star_inequality. Continues 5c6270280032e548a80974e2efdf2be0bb0dbcb0.

## 1. Uniform half-size index budget already follows from original source branches

Write G(p)=D.allowedLoss p, and I(p)=G(p)/2. Reuse the SAME local submodule S and the SAME gauge estimate G(p)-gain(p) in all four branches of exists_colengthDvd_gaugeLe_compositeLift.

- Non-small-nonsplit p other than level N: source chooses l=0,S=all integral forms.
- Small nonsplit, not exceptional: source again chooses l=0.
- Small nonsplit exceptional: original IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow yields l<=D.loss p * dim_all, and the source only then inflates to allowedLoss=2*loss. Keep l<=I(p)*dim_all.
- Level N: exists_colengthDvd_upIntegralForms_pow yields l<=m*f*b*dim_all, and the source only then inflates to allowedLoss=2*m*f*b. Keep l<=I(p)*dim_all.

Intersection with ramified source forms preserves ColengthDvd by the original comap proof; no new gauge cost or additional submodule intersection. The source's single error variable in exists_err_gaugeLe_compositeLift can thus be replaced by two EXPLICIT functions I and G. Both nonnegative, same support, sum I(p)log p <= errorUnit/2 and sum G(p)log p <= errorUnit immediately from the source sum_allowedLoss_mul_log_le. It is not necessary to use the new fifth-power colength improvement to prove the half. It could additionally strengthen I on exceptional primes; do not automatically lower G. The original divisibilityError is a classical choice, not definitionally equal to allowedLoss; use a new aligned explicit gauge function G when reproducing the normalization.

## 2. Actual downstream separation

ShortAndEnough.lean uses G exclusively in gainExponent=floor(gain-G), invGainFactor, log_invGainFactor_le and normalizedPoincare_mem_integralVectors. Retain those proofs unchanged with the explicit G witness. The index lemma uses the local module S from the same witness, but its TwistedLattice.indexLe_of_colengthDvd budget can use e(p)=dim_all*I(p). Its summation bound is then dim_all*errorUnit/2 instead of dim_all*errorUnit. The existing dim_all<=2*dim_ram yields per-translate index <=dim_ram*errorUnit, a factor two better than the original 2*dim_ram*errorUnit, without changing the gauge or applying any newly generalized Hecke theorem.

The source proves the sharper dimension inequality (1-f/(N-1))*dim_all<=dim_ram before replacing its coefficient by 1/2. Retaining it, rho=f/(N-1)<=1/2, gives
  IndexLe y <= #t * dim_ram * errorUnit/[2*(1-rho)].
No claim rho=0 for actual fields; use actual admissible D.

## 3. Direct consumer in global main inequality

In MainInequality.lean star_inequality, the existing fill theorem gives #t*dim_ram <=5*Dtarget*log(1+2b²). Therefore the index per target dimension can be taken as
  indexPerDim_new = 5*log(1+2b²)*errorUnit/[2*(1-rho)]
instead of 10*log(1+2b²)*errorUnit. The lower bound integral_forms_long counts the index twice, and the archimedean norm loss remains loss=fa(log b)^4. Canceling main amount and retaining the original fill ratio gives the standalone conditional bound
  m*totalRemainder <= [4*fa*(log b)^4 + 5*log(1+2b²)*errorUnit/(1-rho)] /(1-4/b²).
This directly propagates the split through the source endgame. It assumes all original upstream source theorems and uses revised interfaces, not fresh machine verification. Other prior tighter source-dependent bounds may already use different parameters or refinements; do not add this improvement to them without compatibility checks. This does not change the separate 1048.26974 reconstruction.

Comparison in units fa(log b)^4: letting z=log(1+2b²)/log b, original numerator coefficient is 4+20z; split numerator 4+5z/(1-rho). At admissible rho<=1/2 the index term is at most half the original, and small rho approaches quarter. Illustrative arithmetic with log b=100 (not an admissible complete data instance), z≈2.00693: old numerator coefficient 44.13863, new approximately 24.06931 at rho=1/2 (45.47% lower), or 14.13602 at rho=0.01 (67.97% lower). Same denominator fill factor. 5,355 exact rational comparisons across normalized logarithm/ramified-rank model values; zero violations. No operator data measured or total runtime claimed.

Why this faster path matters: a shared budget variable was inflating an already proved index bound. Splitting cost variables allows reusing the source's gauge normalization untouched, instead of trying to improve gain or reconstruct the entire matrix. Next: derive a smaller explicit I(p) from exceptional-only support and the actual marked-prime field sizes, while preserving level term, G and the real independent-pairing blocker.
