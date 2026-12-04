import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases

namespace A006318StageTwelve

/-- A representative of an element of order at most two in a cyclic quotient
    of order divisible by four has even parity. -/
theorem involutionRepresentativeEven (b r : ℕ)
    (hb : b % 4 = 0) (hr : r < b) (h : b ∣ 2 * r) : r % 2 = 0 := by
  obtain ⟨k, hk⟩ := h
  have hkSmall : k < 2 := by
    by_contra hlarge
    have hm : b * 2 ≤ b * k := Nat.mul_le_mul_left b (by omega)
    omega
  have hkCases : k = 0 ∨ k = 1 := by omega
  rcases hkCases with hzero | hone
  · simp [hzero] at hk
    omega
  · simp [hone] at hk
    omega

/-- The two distinct coordinates in a binary transposition add to one. -/
theorem unequalBitsSumOne (a b : ZMod 2) (h : a ≠ b) : a + b = 1 := by
  fin_cases a <;> fin_cases b <;> first | exact (h rfl).elim | decide

#print axioms involutionRepresentativeEven
#print axioms unequalBitsSumOne

end A006318StageTwelve
