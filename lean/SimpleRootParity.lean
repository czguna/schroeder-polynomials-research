import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

namespace A006318Stage9

set_option maxHeartbeats 50000

/-- A fixed-point-free involution on a finite ordered type pairs its elements. -/
theorem evenCardOfPairing {α : Type*} [Fintype α] [LinearOrder α]
    (τ : α → α) (hinv : Function.Involutive τ) (hfree : ∀ a, τ a ≠ a) :
    Even (Fintype.card α) := by
  classical
  let s : Finset α := Finset.univ.filter fun x => x < τ x
  let t : Finset α := Finset.univ.filter fun x => τ x < x
  have hd : Disjoint s t := by
    refine Finset.disjoint_left.mpr ?_
    intro x hs ht
    have hs' : x < τ x := by simpa only [s, Finset.mem_filter, Finset.mem_univ, true_and] using hs
    have ht' : τ x < x := by simpa only [t, Finset.mem_filter, Finset.mem_univ, true_and] using ht
    exact (lt_asymm hs') ht'
  have hu : s ∪ t = Finset.univ := by
    ext x
    simp only [Finset.mem_union, s, t, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
    exact lt_or_gt_of_ne (Ne.symm (hfree x))
  have hi : s.image τ = t := by
    ext y
    rw [Finset.mem_image]
    constructor
    · rintro ⟨x, hx, rfl⟩
      simpa only [s, t, Finset.mem_filter, Finset.mem_univ, true_and, hinv x] using hx
    · intro hy
      exact ⟨τ y, by simpa only [s, t, Finset.mem_filter, Finset.mem_univ, true_and, hinv y] using hy, hinv y⟩
  have hc : s.card = t.card := by
    rw [← hi, Finset.card_image_of_injective s hinv.injective]
  rw [← Finset.card_univ, ← hu, Finset.card_union_of_disjoint hd, ← hc]
  exact ⟨s.card, rfl⟩

/-- Specialization to the fixed points of a commuting Frobenius lift. -/
theorem evenFixedPointCard {α : Type*} [Fintype α] [LinearOrder α]
    (σ τ : α → α) (hinv : Function.Involutive τ) (hfree : ∀ a, τ a ≠ a)
    (hcomm : Function.Commute σ τ) :
    Even (Fintype.card {x : α // σ x = x}) := by
  classical
  let twist (x : {u : α // σ u = u}) : {u : α // σ u = u} :=
    ⟨τ x.1, by rw [hcomm x.1, x.2]⟩
  apply evenCardOfPairing twist
  · intro x
    apply Subtype.ext
    exact hinv x.1
  · intro x he
    exact hfree x.1 (congrArg Subtype.val he)

/-- The two nonzero residues fail to be roots under the digit conditions. -/
theorem singletonTernaryRoot (J : ZMod 3 → ZMod 3)
    (h₁ : J 1 = 1) (h₂ : J (-1) = 2) (a : ZMod 3) : a * J a = 0 ↔ a = 0 := by
  have hcases : ∀ x : ZMod 3, x = 0 ∨ x = 1 ∨ x = -1 := by decide
  rcases hcases a with h | h | h <;> rw [h]
  · simp
  · rw [h₁]; decide
  · rw [h₂]; decide

/-- The degree-one prime ideal counts expanded by a quadratic twist. -/
theorem pairedCountingIdentity (rT rR chi : ℤ) :
    (1-chi)*(rT-rR+1) = 2*rT-(1+chi)*rT-2*rR+(1+chi)*rR+2-(1+chi) := by
  ring

#print axioms evenCardOfPairing
#print axioms evenFixedPointCard
#print axioms singletonTernaryRoot
#print axioms pairedCountingIdentity

end A006318Stage9
