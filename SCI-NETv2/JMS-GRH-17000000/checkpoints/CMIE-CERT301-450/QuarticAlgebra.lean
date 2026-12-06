import Mathlib
namespace CMIE
/-- Translation eliminates the cubic term in the reciprocal normalized quartic. -/
theorem quartic_shift (x y z w : ℝ) :
    (w-1)^4+4*(w-1)^3+6*x*(w-1)^2+4*x^2*y*(w-1)+x^3*y^2*z =
      w^4+(6*x-6)*w^2+(8-12*x+4*x^2*y)*w+(-3+6*x-4*x^2*y+x^3*y^2*z) := by
  ring
/-- Hermite quadratic form on four real roots equals a sum of four squares. -/
theorem hermite_four_nonnegative (r₁ r₂ r₃ r₄ a b c d : ℝ) :
    let s (k : ℕ) := r₁^k+r₂^k+r₃^k+r₄^k
    0 ≤ a^2*s 0+2*a*b*s 1+(b^2+2*a*c)*s 2+(2*a*d+2*b*c)*s 3+
      (c^2+2*b*d)*s 4+2*c*d*s 5+d^2*s 6 := by
  dsimp
  have h : 0 ≤ (a+b*r₁+c*r₁^2+d*r₁^3)^2 + (a+b*r₂+c*r₂^2+d*r₂^3)^2 +
      (a+b*r₃+c*r₃^2+d*r₃^3)^2 + (a+b*r₄+c*r₄^2+d*r₄^3)^2 := by positivity
  convert h using 1 <;> ring
#print axioms quartic_shift
#print axioms hermite_four_nonnegative
end CMIE
