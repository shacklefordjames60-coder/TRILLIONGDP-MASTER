import Mathlib
namespace CMIE

/-- Three-vertex connected coverings: either the triple edge is present,
with arbitrary pair edges, or at least two distinct pair edges are present. -/
theorem connected_three_normalized (h u : ℝ) :
    u*h^3*(1-h^2)^3 + 3*h^4-h^6 =
    h^3*(u*(1-h^2)^3 + 3*h-h^3) := by ring

/-- The Hermite-basis perturbation expansion in degree six, with the
connected-component parameters supplied as hypotheses/inputs. -/
theorem connected_hermite_six (w b3 b4 b5 b6 : ℝ) :
    w^6-15*w^4+20*b3*w^3+(45+15*b4)*w^2+(6*b5-60*b3)*w+
      (-15-15*b4+10*b3^2+b6) =
    (w^6-15*w^4+45*w^2-15)+20*b3*(w^3-3*w)+15*b4*(w^2-1)+
      6*b5*w+(b6+10*b3^2) := by ring

def he9 (w : ℝ) : ℝ := w^9-36*w^7+378*w^5-1260*w^3+945*w
def he10 (w : ℝ) : ℝ := w^10-45*w^8+630*w^6-3150*w^4+4725*w^2-945

theorem he9_witness_signs :
    he9 (-8) < 0 ∧ 0 < he9 (-414/100) ∧ he9 (-280/100) < 0 ∧
    0 < he9 (-164/100) ∧ he9 (-54/100) < 0 ∧ 0 < he9 (54/100) ∧
    he9 (164/100) < 0 ∧ 0 < he9 (280/100) ∧ he9 (414/100) < 0 ∧ 0 < he9 8 := by
  norm_num [he9]

theorem he10_witness_signs :
    0 < he10 (-8) ∧ he10 (-451/100) < 0 ∧ 0 < he10 (-321/100) ∧
    he10 (-208/100) < 0 ∧ 0 < he10 (-102/100) ∧ he10 0 < 0 ∧
    0 < he10 (102/100) ∧ he10 (208/100) < 0 ∧ 0 < he10 (321/100) ∧
    he10 (451/100) < 0 ∧ 0 < he10 8 := by
  norm_num [he10]

#print axioms connected_three_normalized
#print axioms connected_hermite_six
#print axioms he9_witness_signs
#print axioms he10_witness_signs
end CMIE
