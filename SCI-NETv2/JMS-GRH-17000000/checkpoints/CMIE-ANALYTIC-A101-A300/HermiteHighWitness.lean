import Mathlib
namespace CMIE

def he7 (w : ℝ) : ℝ := w^7-21*w^5+105*w^3-105*w
def he8 (w : ℝ) : ℝ := w^8-28*w^6+210*w^4-420*w^2+105

theorem he7_stein_polynomial (w : ℝ) :
    he7 w = w*(w^6-15*w^4+45*w^2-15)-6*(w^5-10*w^3+15*w) := by
  unfold he7
  ring

theorem he8_stein_polynomial (w : ℝ) :
    he8 w = w*he7 w-7*(w^6-15*w^4+45*w^2-15) := by
  unfold he7 he8
  ring

theorem he7_local_witness_signs :
    he7 (-6) < 0 ∧ 0 < he7 (-33/10) ∧ he7 (-18/10) < 0 ∧
    0 < he7 (-6/10) ∧ he7 (6/10) < 0 ∧ 0 < he7 (18/10) ∧
    he7 (33/10) < 0 ∧ 0 < he7 6 := by
  norm_num [he7]

theorem he8_local_witness_signs :
    0 < he8 (-6) ∧ he8 (-37/10) < 0 ∧ 0 < he8 (-22/10) ∧
    he8 (-11/10) < 0 ∧ 0 < he8 0 ∧ he8 (11/10) < 0 ∧
    0 < he8 (22/10) ∧ he8 (37/10) < 0 ∧ 0 < he8 6 := by
  norm_num [he8]

#print axioms he7_stein_polynomial
#print axioms he8_stein_polynomial
#print axioms he7_local_witness_signs
#print axioms he8_local_witness_signs
end CMIE
