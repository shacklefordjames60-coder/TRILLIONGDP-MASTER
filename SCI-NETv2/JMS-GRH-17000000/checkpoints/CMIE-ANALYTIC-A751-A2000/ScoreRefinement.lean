import Mathlib
namespace CMIE

/-- A second multiplication by the coordinate in the Hermite recurrence.
    The input identities correspond to three neighboring polynomial values. -/
theorem hermite_two_step (w k a b c d e : ℝ)
    (h1 : w*b = c+k*a)
    (h2 : w*c = d+(k+1)*b)
    (h3 : w*d = e+(k+2)*c) :
    w^2*c = e+(2*k+3)*c+k*(k+1)*a := by
  calc
    w^2*c = w*(w*c) := by ring
    _ = w*(d+(k+1)*b) := by rw [h2]
    _ = w*d+(k+1)*(w*b) := by ring
    _ = _ := by rw [h3,h1]; ring

/-- Abstract directed score-refinement step. Analytical integral bounds
    and the actual moment identities remain explicit hypotheses. -/
theorem score_refinement_bound (m a b c x y z e A B C X Y Z E : ℝ)
    (hm : m = a*x+b*y+c*z+e)
    (ha : |a| ≤ A) (hb : |b| ≤ B) (hc : |c| ≤ C)
    (hx : |x| ≤ X) (hy : |y| ≤ Y) (hz : |z| ≤ Z)
    (he : |e| ≤ E) :
    |m| ≤ A*X+B*Y+C*Z+E := by
  have h1 : |a*x| ≤ A*X := by
    rw [abs_mul]
    exact mul_le_mul ha hx (abs_nonneg x) (le_trans (abs_nonneg a) ha)
  have h2 : |b*y| ≤ B*Y := by
    rw [abs_mul]
    exact mul_le_mul hb hy (abs_nonneg y) (le_trans (abs_nonneg b) hb)
  have h3 : |c*z| ≤ C*Z := by
    rw [abs_mul]
    exact mul_le_mul hc hz (abs_nonneg z) (le_trans (abs_nonneg c) hc)
  rw [hm]
  have h4 := abs_add_le (a*x+b*y+c*z) e
  have h5 := abs_add_le (a*x+b*y) (c*z)
  have h6 := abs_add_le (a*x) (b*y)
  linarith

theorem cap_intersection (m old new : ℝ)
    (h1 : |m| ≤ old) (h2 : |m| ≤ new) : |m| ≤ min old new :=
  le_min h1 h2

#print axioms hermite_two_step
#print axioms score_refinement_bound
#print axioms cap_intersection
end CMIE
