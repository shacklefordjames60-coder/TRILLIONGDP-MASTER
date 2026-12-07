import Mathlib
namespace CMIE

/-- The normalized log-derivative Hankel determinant identity.
    h2 represents the positive quadratic deficit; c3 and c4 are
    unnormalized third and fourth Gaussian-adjusted cumulants. -/
theorem log_hankel_det (h2 c3 c4 : ℝ) :
    h2*(-c4/6)-(c3/2)^2 = -(2*h2*c4+3*c3^2)/12 := by ring

/-- A two-by-two Hankel nonnegativity premise gives the required
    cumulant inequality. The infinite moment representation is not
    asserted by this auxiliary algebraic statement. -/
theorem log_hankel_necessary (h2 c3 c4 : ℝ)
    (h : 0 ≤ h2*(-c4/6)-(c3/2)^2) :
    2*h2*c4+3*c3^2 ≤ 0 := by
  rw [log_hankel_det] at h
  linarith

/-- Newton-sum Cauchy--Schwarz inequality for the pure cubic
    comparison polynomial, with its root-sum premises explicit. -/
theorem cubic_comparison_obstruction (d b : ℝ)
    (hd : 1 < d)
    (h : (d*(d-1)*(d-2)*b/2)^2 ≤
       (d*(d-1))*(d*(d-1)*(2*d-3))) :
    ((d-2)*b/2)^2 ≤ 2*d-3 := by
  have hp : 0 < (d*(d-1))^2 := by
    exact pow_pos (mul_pos (by linarith) (by linarith)) 2
  have he : (d*(d-1))^2 * (((d-2)*b/2)^2) ≤
      (d*(d-1))^2*(2*d-3) := by
    calc
      _ = (d*(d-1)*(d-2)*b/2)^2 := by ring
      _ ≤ _ := h
      _ = _ := by ring
  exact le_of_mul_le_mul_left he hp

#print axioms log_hankel_det
#print axioms log_hankel_necessary
#print axioms cubic_comparison_obstruction
end CMIE
