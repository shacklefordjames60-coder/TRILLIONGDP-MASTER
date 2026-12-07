import Mathlib
open scoped BigOperators
namespace CMIE

/-- A finite positive measure gives a nonnegative quadratic form. -/
theorem atomic_square_nonnegative {ι : Type*} [Fintype ι]
    (w p : ι → ℝ) (hw : ∀ i, 0 ≤ w i) :
    0 ≤ ∑ i, w i * (p i)^2 := by
  exact Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (sq_nonneg _)

/-- Nonnegative nodes give the shifted quadratic form. -/
theorem atomic_shifted_nonnegative {ι : Type*} [Fintype ι]
    (w x p : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i) :
    0 ≤ ∑ i, w i * x i * (p i)^2 := by
  exact Finset.sum_nonneg fun i _ => mul_nonneg (mul_nonneg (hw i) (hx i)) (sq_nonneg _)

/-- The atom at a real support point contributes a lower bound
    to every even moment. -/
theorem atomic_even_moment_lower {ι : Type*} [Fintype ι]
    (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (j : ι) (k : ℕ) :
    w j * (x j ^ k)^2 ≤ ∑ i, w i * (x i ^ k)^2 := by
  classical
  exact Finset.single_le_sum (fun i _ => mul_nonneg (hw i) (sq_nonneg (x i ^ k))) (Finset.mem_univ j)

#print axioms atomic_square_nonnegative
#print axioms atomic_shifted_nonnegative
#print axioms atomic_even_moment_lower
end CMIE
