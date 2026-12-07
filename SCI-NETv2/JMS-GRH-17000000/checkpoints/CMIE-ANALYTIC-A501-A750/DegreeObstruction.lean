import Mathlib
namespace CMIE
/-- Discriminant of the quadratic obtained from the positive sequence n²+B
after the binomial change of variable. -/
theorem degree_obstruction_discriminant (n d B : ℝ) :
    (d*(2*n+1))^2-4*(n^2+B)*d*(d-1) =
    d*(4*n^2+4*d*n+d-4*B*(d-1)) := by ring

theorem bounded_degree_discriminant_positive (n d : ℝ)
    (hn : 0 ≤ n) (hd : 0 < d) (hD : d ≤ 21) :
    0 < d*(4*n^2+4*d*n+d-4*(1311/5000)*(d-1)) := by
  have hdn : 0 ≤ d*n := mul_nonneg hd.le hn
  apply mul_pos hd
  nlinarith [sq_nonneg n]

theorem next_degree_discriminant_negative :
    (22 : ℝ)*(22-4*(1311/5000)*(22-1)) < 0 := by norm_num

#print axioms degree_obstruction_discriminant
#print axioms bounded_degree_discriminant_positive
#print axioms next_degree_discriminant_negative
end CMIE
