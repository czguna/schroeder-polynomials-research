import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace A006318Stage6

def diagonCorr {R : Type*} [CommRing R] (v w : R) : R :=
  2*v^2 + (v+2)*w^2 + 3*v*w + 2*v

/-- Clearing the denominators in the simultaneous fibre involution. -/
theorem inversionIdentity {K : Type*} [Field K] (v w : K) (hv : v ≠ 0) (hw : w ≠ 0) :
    v^2 * w^2 * diagonCorr (2/v) (2/w) = 4 * diagonCorr v w := by
  have hv' : v*(2/v) = 2 := by field_simp
  have hw' : w*(2/w) = 2 := by field_simp
  calc
    _ = 2*(v*(2/v))^2*w^2 + (v*(2/v)*v+2*v^2)*(w*(2/w))^2 +
        3*(v*(2/v))*(w*(2/w))*v*w + 2*(v*(2/v))*v*w^2 := by
          unfold diagonCorr
          ring
    _ = _ := by rw [hv', hw']; unfold diagonCorr; ring

/-- The obstruction from going around a cycle with a strict pole decrease. -/
theorem noPoleCycle (d : ℕ) (hd : 0 < d) (k : ℕ → ℕ) (hk : 0 < k 0)
    (hstep : ∀ j < d, 2 * k (j+1) = k j) (hend : k d = k 0) : False := by
  have hle : ∀ j ≤ d, k j ≤ k 0 := by
    intro j
    induction j with
    | zero => intro _; exact Nat.le_refl _
    | succ j ih =>
      intro hj
      have h := hstep j (by omega)
      have hl := ih (by omega)
      omega
  have h₁ := hle (d-1) (by omega)
  have h₂ := hstep (d-1) (by omega)
  have h₃ : d-1+1 = d := by omega
  rw [h₃, hend] at h₂
  omega

/-- The leading coefficient identity for the discriminant model. -/
theorem normNumerator {R : Type*} [CommRing R] (n x : R)
    (h : x + n * (x+1) = 0) : x-1 = -(2*n+1)*(x+1) := by
  calc
    _ = 2*(x+n*(x+1)) - (2*n+1)*(x+1) := by ring
    _ = _ := by rw [h]; ring

theorem squareResiduesModEight : ∀ x : ZMod 8, x^2 ≠ 5 := by decide

theorem oddSignedResidue (n : ℕ) (h : n % 8 = 2) :
    -((n : ZMod 8)+1) = 5 := by
  have hcast : (n : ZMod 8) = (2 : ZMod 8) := by
    rw [← ZMod.natCast_mod n 8, h]
    rfl
  rw [hcast]
  decide

#print axioms inversionIdentity
#print axioms noPoleCycle
#print axioms normNumerator
#print axioms squareResiduesModEight
#print axioms oddSignedResidue

end A006318Stage6
