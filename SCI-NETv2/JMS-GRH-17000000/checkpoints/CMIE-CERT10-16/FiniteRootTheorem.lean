import Mathlib

/-! Uncompiled producer draft. This proves only a finite sign-to-root
    implication; actual coefficient enclosures and sign hypotheses are external. -/
namespace CMIE

theorem sign_change_open (f : ℝ → ℝ) (hf : Continuous f)
    {a b : ℝ} (hab : a < b)
    (hs : (f a < 0 ∧ 0 < f b) ∨ (f b < 0 ∧ 0 < f a)) :
    ∃ x, a < x ∧ x < b ∧ f x = 0 := by
  have h : (0 : ℝ) ∈ f '' Set.Icc a b := by
    rcases hs with h | h
    · exact intermediate_value_Icc hab.le hf.continuousOn ⟨h.1.le, h.2.le⟩
    · exact intermediate_value_Icc' hab.le hf.continuousOn ⟨h.1.le, h.2.le⟩
  rcases h with ⟨x, hx, hzero⟩
  have ha : f a ≠ 0 := by rcases hs with h | h <;> linarith [h.1, h.2]
  have hb : f b ≠ 0 := by rcases hs with h | h <;> linarith [h.1, h.2]
  have hxa : a ≠ x := by intro e; apply ha; simpa [e] using hzero
  have hxb : x ≠ b := by intro e; apply hb; simpa [e] using hzero
  exact ⟨x, lt_of_le_of_ne hx.1 hxa, lt_of_le_of_ne hx.2 hxb, hzero⟩

/-- Separate ordered brackets and a degree bound exhaust the complex root
    multiset. The real restriction `f` and its bridge to `p` are explicit. -/
theorem finite_negative_roots (p : Polynomial ℂ) (hp : p ≠ 0)
    (d : ℕ) (hd : p.natDegree ≤ d)
    (a b : Fin d → ℝ) (f : ℝ → ℝ) (hf : Continuous f)
    (hbridge : ∀ x : ℝ, (f x : ℂ) = p.eval (x : ℂ))
    (hab : ∀ i, a i < b i) (hb : ∀ i, b i ≤ 0)
    (hsep : ∀ i j, i < j → b i ≤ a j)
    (hs : ∀ i, (f (a i) < 0 ∧ 0 < f (b i)) ∨
                    (f (b i) < 0 ∧ 0 < f (a i))) :
    ∃ S : Finset ℂ, S.card = d ∧ p.roots = S.val ∧
      (∀ z ∈ S, ∃ x : ℝ, x < 0 ∧ (x : ℂ) = z) := by
  classical
  have hroot : ∀ i, ∃ x, a i < x ∧ x < b i ∧ f x = 0 :=
    fun i => sign_change_open f hf (hab i) (hs i)
  choose r hr using hroot
  have hstrict : StrictMono r := by
    intro i j hij
    exact lt_trans (hr i).2.1 (lt_of_le_of_lt (hsep i j hij) (hr j).1)
  let g : Fin d → ℂ := fun i => (r i : ℂ)
  have hg : Function.Injective g := by
    intro i j hij
    apply hstrict.injective
    change (r i : ℂ) = (r j : ℂ) at hij
    exact_mod_cast hij
  let S := Finset.univ.image g
  have hc : S.card = d := by
    simp [S, Finset.card_image_of_injective _ hg]
  have he : ∀ z ∈ S, p.eval z = 0 := by
    intro z hz
    rcases Finset.mem_image.mp hz with ⟨i, _, rfl⟩
    change p.eval (r i : ℂ) = 0
    rw [← hbridge (r i), (hr i).2.2]
    simp
  have hall : p.roots = S.val :=
    Polynomial.roots_eq_of_natDegree_le_card_of_ne_zero he (by simpa [hc] using hd) hp
  refine ⟨S, hc, hall, ?_⟩
  intro z hz
  rcases Finset.mem_image.mp hz with ⟨i, _, rfl⟩
  exact ⟨r i, lt_of_lt_of_le (hr i).2.1 (hb i), rfl⟩

end CMIE
