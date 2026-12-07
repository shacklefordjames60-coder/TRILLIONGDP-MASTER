import Mathlib
namespace CMIE

/-- Cleared-denominator identity for the global variance-improved cap. -/
theorem variance_cap_factor (A b a t : ℝ) :
    (A*(a+1)-b)*t*(a+t) - (A*(a+t)-b)*(a+1) =
      (t-1)*(A*(a+1)*(a+t)-b*(a+t+1)) := by
  ring

/-- Positivity of the cleared-denominator comparison. Positivity of the
    denominators is a separate premise when dividing. -/
theorem variance_cap_order (A b a t : ℝ) (ht : 1 ≤ t)
    (h : b*(a+t+1) ≤ A*(a+1)*(a+t)) :
    0 ≤ (A*(a+1)-b)*t*(a+t) - (A*(a+t)-b)*(a+1) := by
  rw [variance_cap_factor]
  exact mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr h)

/-- Third cumulant expressed through Gaussian-adjusted moments. -/
theorem third_cumulant_hermite (m1 m2 m3 : ℝ) :
    m3-3*m1*m2+2*m1^3 =
      (m3-3*m1)-3*m1*(m2-1)+2*m1^3 := by
  ring

/-- Retain the signed quadratic-score contribution rather than replacing
    it by its absolute value. The moment estimates are explicit premises. -/
theorem signed_third_cap (h1 h2 h3 g e c : ℝ)
    (hh : h3 + 2*g ≤ e)
    (hc : -3*h1*h2+2*h1^3 ≤ c) :
    h3-3*h1*h2+2*h1^3 ≤ -2*g+e+c := by
  linarith

#print axioms variance_cap_factor
#print axioms variance_cap_order
#print axioms third_cumulant_hermite
#print axioms signed_third_cap
end CMIE
