import Mathlib

namespace CMIE

/-- The tail estimates imply a strict polynomial inequality, with
    w representing the reciprocal of the shift. -/
theorem tail_scaled_deficit (a b w : ℝ)
    (hw : 0 < w) (ha : (3/5)*w ≤ a) (hb : (3/5)*w ≤ b)
    (hd : (a-b)^2 ≤ (9/25)*w^3) :
    (a-b)^2 < a*b*(a+b) := by
  have hc : 0 ≤ (3/5 : ℝ)*w := by positivity
  have ha0 : 0 ≤ a := le_trans hc ha
  have hb0 : 0 ≤ b := le_trans hc hb
  have hprod : ((3/5 : ℝ)*w)*((3/5 : ℝ)*w) ≤ a*b :=
    mul_le_mul ha hb hc ha0
  have hsum : (6/5 : ℝ)*w ≤ a+b := by linarith
  have hbound := mul_le_mul hprod hsum (by positivity : 0 ≤ (6/5 : ℝ)*w) (mul_nonneg ha0 hb0)
  have hmargin : 0 < w^3 := pow_pos hw 3
  have hstrict : (9/25 : ℝ)*w^3 < ((3/5 : ℝ)*w)*((3/5 : ℝ)*w)*((6/5 : ℝ)*w) := by nlinarith
  exact lt_of_le_of_lt hd (lt_of_lt_of_le hstrict hbound)

/-- The finite computation and an analytical tail can be joined without
    a gap. These premises are explicit; neither is proved by this lemma. -/
theorem finite_tail_cover (P : ℕ → Prop) (N M : ℕ)
    (hNM : N ≤ M+1)
    (hfinite : ∀ n, n ≤ M → P n)
    (htail : ∀ n, N ≤ n → P n) : ∀ n, P n := by
  intro n
  by_cases h : n ≤ M
  · exact hfinite n h
  · exact htail n (by omega)

#print axioms tail_scaled_deficit
#print axioms finite_tail_cover
end CMIE
