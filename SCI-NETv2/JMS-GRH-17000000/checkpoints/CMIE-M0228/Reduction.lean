/- CMIE-M0228: UNCOMPILED draft; conditional finite-product reduction only.
   Originator: James Marcelle Shackelford | TrillionGDP.
   Does not formalize class field theory or import the upstream GRH proof. -/
import Mathlib

open scoped BigOperators

namespace CMIE

theorem finiteProductZeroOnLine {ι : Type*} (S : Finset ι)
    (Z : ℂ → ℂ) (L : ι → ℂ → ℂ)
    (factor : ∀ s : ℂ, 0 < s.re → s.re < 1 →
      Z s = ∏ i ∈ S, L i s)
    (line : ∀ i ∈ S, ∀ s : ℂ, 0 < s.re → s.re < 1 →
      L i s = 0 → s.re = 1 / 2)
    (s : ℂ) (h₀ : 0 < s.re) (h₁ : s.re < 1) (hz : Z s = 0) :
    s.re = 1 / 2 := by
  classical
  by_contra hne
  have hn : ∀ i ∈ S, L i s ≠ 0 := by
    intro i hi hzero
    exact hne (line i hi s h₀ h₁ hzero)
  have hp : (∏ i ∈ S, L i s) ≠ 0 := Finset.prod_ne_zero_iff.mpr hn
  exact hp ((factor s h₀ h₁).symm.trans hz)

end CMIE
