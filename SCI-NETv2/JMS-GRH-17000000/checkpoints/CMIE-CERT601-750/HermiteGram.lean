import Mathlib
open scoped BigOperators
namespace CMIE
/-- General finite Gram quadratic form identity. In the Hermite case,
    v i k is the i-th power of the k-th real root. -/
theorem gram_sum_square {ι κ : Type*} [Fintype ι] [Fintype κ]
    (a : ι → ℝ) (v : ι → κ → ℝ) :
    (∑ i, ∑ j, a i * a j * (∑ k, v i k * v j k)) =
      ∑ k, (∑ i, a i * v i k)^2 := by
  calc
    _ = ∑ i, ∑ j, ∑ k, (a i * v i k) * (a j * v j k) := by
      apply Finset.sum_congr rfl
      intro i hi
      apply Finset.sum_congr rfl
      intro j hj
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro k hk
      ring
    _ = ∑ i, ∑ k, ∑ j, (a i * v i k) * (a j * v j k) := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [Finset.sum_comm]
    _ = ∑ k, ∑ i, ∑ j, (a i * v i k) * (a j * v j k) := Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro k hk
      rw [pow_two, Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro i hi
      rw [Finset.mul_sum]

theorem gram_nonnegative {ι κ : Type*} [Fintype ι] [Fintype κ]
    (a : ι → ℝ) (v : ι → κ → ℝ) :
    0 ≤ ∑ i, ∑ j, a i * a j * (∑ k, v i k * v j k) := by
  rw [gram_sum_square]
  exact Finset.sum_nonneg fun _ _ => sq_nonneg _

/-- Strict positivity given a nonzero evaluation witness. -/
theorem gram_positive {ι κ : Type*} [Fintype ι] [Fintype κ]
    (a : ι → ℝ) (v : ι → κ → ℝ) (k : κ)
    (hk : (∑ i, a i * v i k) ≠ 0) :
    0 < ∑ i, ∑ j, a i * a j * (∑ k, v i k * v j k) := by
  classical
  rw [gram_sum_square]
  have h : 0 < (∑ i, a i * v i k)^2 := by positivity
  exact lt_of_lt_of_le h
    (Finset.single_le_sum (fun j _ => sq_nonneg (∑ i, a i * v i j)) (Finset.mem_univ k))

#print axioms gram_sum_square
#print axioms gram_nonnegative
#print axioms gram_positive
end CMIE
