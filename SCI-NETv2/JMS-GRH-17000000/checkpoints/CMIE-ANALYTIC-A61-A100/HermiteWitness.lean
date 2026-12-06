import Mathlib

namespace CMIE

/-- A strict Hermite sign margin survives a bounded approximation error. -/
theorem hermite_positive_transfer (p q e : ℝ)
    (he : |p-q| ≤ e) (hq : e < q) : 0 < p := by
  have h := (abs_le.mp he).1
  linarith

theorem hermite_negative_transfer (p q e : ℝ)
    (he : |p-q| ≤ e) (hq : q < -e) : p < 0 := by
  have h := (abs_le.mp he).2
  linarith

def he5 (w : ℝ) : ℝ := w^5-10*w^3+15*w
def he6 (w : ℝ) : ℝ := w^6-15*w^4+45*w^2-15

/-- Exact signs at the chosen rational quintic witnesses. -/
theorem he5_witness_signs :
    he5 (-4) < 0 ∧ 0 < he5 (-2) ∧ he5 (-1) < 0 ∧
    0 < he5 1 ∧ he5 2 < 0 ∧ 0 < he5 4 := by
  norm_num [he5]

/-- Exact signs at the chosen rational sextic witnesses. -/
theorem he6_witness_signs :
    0 < he6 (-4) ∧ he6 (-5/2) < 0 ∧ 0 < he6 (-1) ∧
    he6 0 < 0 ∧ 0 < he6 1 ∧ he6 (5/2) < 0 ∧ 0 < he6 4 := by
  norm_num [he6]

#print axioms hermite_positive_transfer
#print axioms hermite_negative_transfer
#print axioms he5_witness_signs
#print axioms he6_witness_signs
end CMIE
