import Mathlib
namespace CMIE

/-- The explicit scaled bounds imply the strict quartic sign criterion. -/
theorem quartic_scaled_margin (a q r : ℝ) (ha : 0 < a)
    (hq : q^2 ≤ (169/25)*a^3)
    (hrlo : 2*a^2 ≤ r) (hrhi : r ≤ 4*a^2) :
    0 < r ∧ 0 < 9*a^2-r ∧ 3*a*q^2 < (9*a^2-r)^2 := by
  have ha2 : 0 < a^2 := pow_pos ha 2
  have ha4 : 0 < a^4 := pow_pos ha 4
  have hgap : 5*a^2 ≤ 9*a^2-r := by linarith
  have hp := mul_nonneg (sub_nonneg.mpr hgap)
    (show 0 ≤ (9*a^2-r)+5*a^2 by linarith)
  have hsq : 25*a^4 ≤ (9*a^2-r)^2 := by nlinarith
  have hqb : 3*a*q^2 ≤ (507/25)*a^4 := by
    calc
      _ ≤ (3*a)*((169/25)*a^3) := mul_le_mul_of_nonneg_left hq (by positivity)
      _ = _ := by ring
  refine ⟨by linarith, by linarith, ?_⟩
  nlinarith

/-- The sign at each interior minimum candidate is negative.
    Root isolation by continuity remains a separate analytical step. -/
theorem quartic_two_negative (a q r w : ℝ)
    (hg : 0 < 9*a^2-r)
    (hsq : 3*a*q^2 < (9*a^2-r)^2)
    (hw : w^2 = 3*a) :
    w^4-6*a*w^2+q*w+r < 0 ∧
    w^4-6*a*w^2-q*w+r < 0 := by
  have hs : (q*w)^2 < (9*a^2-r)^2 := by
    calc
      (q*w)^2 = q^2*w^2 := by ring
      _ = 3*a*q^2 := by rw [hw]; ring
      _ < _ := hsq
  have hp : q*w < 9*a^2-r := by
    by_contra! h
    have hm := mul_nonneg (sub_nonneg.mpr h)
      (show 0 ≤ q*w+(9*a^2-r) by linarith)
    nlinarith
  have hn : -(9*a^2-r) < q*w := by
    by_contra! h
    have hm := mul_nonneg (show 0 ≤ -(q*w)-(9*a^2-r) by linarith)
      (show 0 ≤ -(q*w)+(9*a^2-r) by linarith)
    nlinarith
  have hw4 : w^4 = 9*a^2 := by
    calc
      w^4 = (w^2)^2 := by ring
      _ = 9*a^2 := by rw [hw]; ring
  rw [hw4, hw]
  constructor <;> nlinarith

#print axioms quartic_scaled_margin
#print axioms quartic_two_negative
end CMIE
