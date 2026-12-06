import Mathlib

open MeasureTheory
open scoped MeasureTheory

namespace CMIE

/-- The nonstrict integral step of the matched two-moment comparison.
    The measure, integrability and sign conditions are explicit premises. -/
theorem matched_moment_integral_le {α : Type*} [MeasurableSpace α]
    (μ : Measure α) (v d : α → ℝ) (a b : ℝ)
    (h0 : Integrable d μ)
    (h1 : Integrable (fun t => v t * d t) μ)
    (h2 : Integrable (fun t => v t ^ 2 * d t) μ)
    (hz0 : ∫ t, d t ∂μ = 0)
    (hz1 : ∫ t, v t * d t ∂μ = 0)
    (hs : ∀ t, (v t-a)*(v t-b)*d t ≤ 0) :
    ∫ t, v t ^ 2 * d t ∂μ ≤ 0 := by
  have hA : Integrable (fun t => (a+b)*(v t*d t)) μ := h1.const_mul _
  have hB : Integrable (fun t => (a*b)*d t) μ := h0.const_mul _
  have hsign : (fun t => v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t) ≤ 0 := by
    intro t
    calc
      v t ^ 2*d t - (a+b)*(v t*d t) + (a*b)*d t =
          (v t-a)*(v t-b)*d t := by ring
      _ ≤ 0 := hs t
  have hI := integral_nonpos (μ := μ) hsign
  have hSub : Integrable (fun t => v t ^ 2 * d t - (a+b)*(v t*d t)) μ := h2.sub hA
  rw [integral_add hSub hB, integral_sub h2 hA, integral_const_mul,
    integral_const_mul, hz0, hz1] at hI
  simpa using hI

#print axioms matched_moment_integral_le
end CMIE
