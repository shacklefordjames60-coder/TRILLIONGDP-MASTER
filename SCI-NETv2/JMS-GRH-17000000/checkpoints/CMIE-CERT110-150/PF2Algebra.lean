import Mathlib

namespace CMIE

/-- Adjacent log concavity forces the consecutive ratios to decrease. -/
theorem ratio_step (b : ℕ → ℝ) (hp : ∀ n, 0 < b n)
    (hl : ∀ n, b n * b (n + 2) ≤ b (n + 1) * b (n + 1)) (n : ℕ) :
    b (n + 2) / b (n + 1) ≤ b (n + 1) / b n := by
  apply (div_le_div_iff₀ (hp (n + 1)) (hp n)).2
  simpa [mul_comm] using hl n

theorem ratio_shift (b : ℕ → ℝ) (hp : ∀ n, 0 < b n)
    (hl : ∀ n, b n * b (n + 2) ≤ b (n + 1) * b (n + 1)) (a c : ℕ) :
    b (a + c + 1) / b (a + c) ≤ b (a + 1) / b a := by
  induction c with
  | zero => simp
  | succ c ih =>
    calc
      b (a + (c + 1) + 1) / b (a + (c + 1)) ≤ b (a + c + 1) / b (a + c) := by
        simpa [Nat.add_assoc] using ratio_step b hp hl (a+c)
      _ ≤ _ := ih

/-- Multiplication of consecutive ratios gives all separated ratio comparisons. -/
theorem ratio_product (b : ℕ → ℝ) (hp : ∀ n, 0 < b n)
    (hl : ∀ n, b n * b (n + 2) ≤ b (n + 1) * b (n + 1)) (a c d : ℕ) :
    b (a + c + d) / b (a + c) ≤ b (a + d) / b a := by
  induction d with
  | zero => simp [ne_of_gt (hp a), ne_of_gt (hp (a+c))]
  | succ d ih =>
    have h := ratio_shift b hp hl (a+d) c
    have h' : b (a+c+d+1) / b (a+c+d) ≤ b (a+d+1) / b (a+d) := by
      simpa [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm] using h
    calc
      b (a+c+(d+1)) / b (a+c) =
          (b (a+c+d+1) / b (a+c+d)) * (b (a+c+d) / b (a+c)) := by
            rw [← Nat.add_assoc]
            field_simp [ne_of_gt (hp (a+c+d))]
      _ ≤ (b (a+d+1) / b (a+d)) * (b (a+d) / b a) :=
          mul_le_mul h' ih (le_of_lt (div_pos (hp _) (hp _))) (le_of_lt (div_pos (hp _) (hp _)))
      _ = b (a+(d+1)) / b a := by
            rw [← Nat.add_assoc]
            field_simp [ne_of_gt (hp (a+d))]

/-- A general order-two Toeplitz determinant whose four entries have nonnegative indices. -/
theorem toeplitz_two_nonnegative (b : ℕ → ℝ) (hp : ∀ n, 0 < b n)
    (hl : ∀ n, b n * b (n + 2) ≤ b (n + 1) * b (n + 1)) (a c d : ℕ) :
    0 ≤ b (a+d) * b (a+c) - b (a+c+d) * b a := by
  have h := (div_le_div_iff₀ (hp (a+c)) (hp a)).1 (ratio_product b hp hl a c d)
  linarith

#print axioms ratio_step
#print axioms ratio_shift
#print axioms ratio_product
#print axioms toeplitz_two_nonnegative

end CMIE
