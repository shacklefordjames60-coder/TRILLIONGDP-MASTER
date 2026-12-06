import Mathlib

namespace CMIE

/-- A bounded reciprocal-deficit increment suffices for the
    normalized cubic discriminant numerator to be positive. -/
theorem reciprocal_deficit_sufficient (r s : ℝ)
    (hsum : 4 ≤ r+s) (hlo : -2 ≤ r-s) (hhi : r-s ≤ 2) :
    0 < 4*r*s-(r+s-1)^2 := by
  have h1 : 0 ≤ 2-(r-s) := by linarith
  have h2 : 0 ≤ 2+(r-s) := by linarith
  have hp := mul_nonneg h1 h2
  nlinarith

/-- Clearing positive denominators from the normalized cubic test. -/
theorem reciprocal_deficit_identity (r s : ℝ) (hr : r ≠ 0) (hs : s ≠ 0) :
    (4*(1/r)*(1/s)-(1/r+1/s-1/(r*s))^2)*(r*s)^2 =
      4*r*s-(r+s-1)^2 := by
  field_simp [hr, hs] <;> ring

/-- Algebraic slope identity used in the tilted-kernel reduction. -/
theorem reciprocal_slope_identity (a d e : ℝ) (hd : d ≠ 0) (he : e ≠ 0) :
    (a+e)/e-a/d = 1+a*(d-e)/(d*e) := by
  field_simp [hd, he] <;> ring

#print axioms reciprocal_deficit_sufficient
#print axioms reciprocal_deficit_identity
#print axioms reciprocal_slope_identity
end CMIE
