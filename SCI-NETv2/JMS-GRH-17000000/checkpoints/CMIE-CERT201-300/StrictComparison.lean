import Mathlib
open MeasureTheory
open scoped MeasureTheory

namespace CMIE

/-- Strict comparison when the nonnegative opposite crossing integrand
    has support of positive measure. All analytic premises are explicit. -/
theorem matched_moment_integral_lt {α : Type*} [MeasurableSpace α]
    (μ : Measure α) (v d : α → ℝ) (a b : ℝ)
    (h0 : Integrable d μ)
    (h1 : Integrable (fun t => v t * d t) μ)
    (h2 : Integrable (fun t => v t ^ 2 * d t) μ)
    (hz0 : ∫ t, d t ∂μ = 0)
    (hz1 : ∫ t, v t * d t ∂μ = 0)
    (hs : ∀ t, (v t-a)*(v t-b)*d t ≤ 0)
    (hp : 0 < μ (Function.support
      (fun t => -(v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t)))) :
    ∫ t, v t ^ 2 * d t ∂μ < 0 := by
  have hA : Integrable (fun t => (a+b)*(v t*d t)) μ := h1.const_mul _
  have hB : Integrable (fun t => (a*b)*d t) μ := h0.const_mul _
  have hSub : Integrable (fun t => v t ^ 2*d t - (a+b)*(v t*d t)) μ := h2.sub hA
  have hSum : Integrable (fun t => v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t) μ :=
    hSub.add hB
  have hG : (0 : α → ℝ) ≤
      (fun t => -(v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t)) := by
    intro t
    change 0 ≤ -(v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t)
    have he : v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t =
        (v t-a)*(v t-b)*d t := by ring
    rw [he]
    exact neg_nonneg.mpr (hs t)
  have hI := (integral_pos_iff_support_of_nonneg hG hSum.neg).2 hp
  rw [integral_neg, integral_add hSub hB, integral_sub h2 hA,
    integral_const_mul, integral_const_mul, hz0, hz1] at hI
  linarith

/-- A sufficient rational inequality on consecutive normalized deficits. -/
theorem cubic_deficit_sufficient (a b : ℝ)
    (ha : 0 < a) (hb : 0 < b) (ha1 : a < 1) (hb1 : b < 1)
    (h : (a-b)^2 ≤ a*b*(a+b)) :
    0 < 4*a*b-(a+b-a*b)^2 := by
  have hp : 0 < a+b-a*b := by
    have hba : 0 < b*(1-a) := mul_pos hb (sub_pos.mpr ha1)
    linarith
  have ht : 0 < a*b*(a+b-a*b) := mul_pos (mul_pos ha hb) hp
  calc
    0 < a*b*(a+b-a*b) := ht
    _ ≤ 4*a*b-(a+b-a*b)^2 := by
      linarith [show 4*a*b-(a+b-a*b)^2 =
        a*b*(a+b-a*b) + (a*b*(a+b)-(a-b)^2) by ring]

#print axioms matched_moment_integral_lt
#print axioms cubic_deficit_sufficient
end CMIE
