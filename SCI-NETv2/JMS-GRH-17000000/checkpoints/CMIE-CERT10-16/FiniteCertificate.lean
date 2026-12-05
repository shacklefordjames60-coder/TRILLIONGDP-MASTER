import Mathlib

/-! Producer draft, NOT compiled in this environment.
    Exact negative-coordinate Horner interval step and scaling identities.
    The real-root counting and numerical enclosure obligations remain separate. -/

namespace CMIE

theorem negative_horner_step
    (l v u x a c b : ℝ)
    (hl : l ≤ v) (hu : v ≤ u) (hx : x ≤ 0)
    (ha : a ≤ c) (hb : c ≤ b) :
    u*x+a ≤ v*x+c ∧ v*x+c ≤ l*x+b := by
  constructor
  · exact add_le_add (mul_le_mul_of_nonpos_right hu hx) ha
  · exact add_le_add (mul_le_mul_of_nonpos_right hl hx) hb

theorem exact_horner_scale (v x c s t : ℚ) :
    (s*v)*(t*x)+(s*t)*c = (s*t)*(v*x+c) := by
  ring

theorem positive_witness (l v : ℝ) (h : 0 < l) (hv : l ≤ v) : 0 < v :=
  lt_of_lt_of_le h hv

theorem negative_witness (u v : ℝ) (h : u < 0) (hv : v ≤ u) : v < 0 :=
  lt_of_le_of_lt hv h

theorem separated_intervals (a b c d x y : ℝ)
    (hbc : b ≤ c) (hxb : x < b) (hcy : c < y) : x < y := by
  linarith

end CMIE
