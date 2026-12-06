import Mathlib

namespace CMIE

/-- Exact discriminant of the normalized cubic Jensen polynomial. -/
theorem cubic_discriminant_factor (x y : ℝ) :
    (3*x)^2 * 3^2 - 4*(x^2*y)*3^3 - 4*(3*x)^3 -
    27*(x^2*y)^2 + 18*(x^2*y)*(3*x)*3 =
    27*x^2*(4*(1-x)*(1-y)-(1-x*y)^2) := by
  ring

theorem cubic_discriminant_positive (x y : ℝ) (hx : 0 < x)
    (h : (1-x*y)^2 < 4*(1-x)*(1-y)) :
    0 < (3*x)^2 * 3^2 - 4*(x^2*y)*3^3 - 4*(3*x)^3 -
      27*(x^2*y)^2 + 18*(x^2*y)*(3*x)*3 := by
  rw [cubic_discriminant_factor]
  exact mul_pos (mul_pos (by norm_num) (pow_pos hx 2)) (sub_pos.mpr h)

/-- Strict adjacent log-concavity of four positive coefficients alone
    does not imply a positive cubic discriminant. -/
theorem cubic_logconcavity_counterexample :
    (0 : ℝ) < 1/2 ∧ (1/2 : ℝ) < 1 ∧
    (0 : ℝ) < 99/100 ∧ (99/100 : ℝ) < 1 ∧
    4*(1-(1/2 : ℝ))*(1-(99/100 : ℝ))-(1-(1/2 : ℝ)*(99/100 : ℝ))^2 < 0 := by
  norm_num

/-- Pointwise sign in the two-crossing moment comparison. -/
theorem two_crossing_sign (a b v d : ℝ) (hab : a ≤ b)
    (hi : a ≤ v ∧ v ≤ b → 0 ≤ d)
    (ho : v ≤ a ∨ b ≤ v → d ≤ 0) :
    (v-a)*(v-b)*d ≤ 0 := by
  by_cases h : v ≤ a
  · exact mul_nonpos_of_nonneg_of_nonpos
      (mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h) (sub_nonpos.mpr (le_trans h hab)))
      (ho (Or.inl h))
  · by_cases k : b ≤ v
    · exact mul_nonpos_of_nonneg_of_nonpos
        (mul_nonneg (sub_nonneg.mpr (le_trans hab k)) (sub_nonneg.mpr k))
        (ho (Or.inr k))
    · exact mul_nonpos_of_nonpos_of_nonneg
        (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (le_of_not_ge h))
          (sub_nonpos.mpr (le_of_not_ge k)))
        (hi ⟨le_of_not_ge h, le_of_not_ge k⟩)

/-- Expansion of the matched-moment polynomial; integration and
    positivity assumptions remain separate. -/
theorem crossing_expansion (a b v d : ℝ) :
    (v-a)*(v-b)*d = v^2*d - (a+b)*(v*d) + a*b*d := by
  ring

#print axioms cubic_discriminant_factor
#print axioms cubic_discriminant_positive
#print axioms cubic_logconcavity_counterexample
#print axioms two_crossing_sign
#print axioms crossing_expansion
end CMIE
