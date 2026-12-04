import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace A006318StageTen

/-- The sparse elimination identity, with u standing for x^(n+1). -/
theorem eliminateTail {R : Type*} [CommRing R] (x u n a b : R) :
    ((n + 2) * x + n + 1) * ((x + 1) * u - a * x + b) -
      (x + 1) * (((n + 2) * x + n + 1) * u - a * x) =
    -(n + 1) * a * x ^ 2 + ((n + 2) * b - n * a) * x + (n + 1) * b := by
  ring

/-- Two distinct supporting primes already exceed the available product. -/
theorem twoSupportingFactors (a b d base : ℕ)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hd : d ≤ a * b) (hbase : 2 ≤ base) :
    2 * base * d + 3 < (base * a + 1) * (2 * b + 1) := by
  have hmain : 2 * base * d ≤ (2 * base) * (a * b) :=
    Nat.mul_le_mul_left (2 * base) hd
  have hcross : 2 ≤ base * a := by
    calc
      2 ≤ base := hbase
      _ = base * 1 := (Nat.mul_one base).symm
      _ ≤ base * a := Nat.mul_le_mul_left base ha
  nlinarith

/-- An odd integer with a divisor larger than its third must equal the divisor. -/
theorem largeOddDivisor (h p : ℕ)
    (hodd : h % 2 = 1) (hdvd : p ∣ h) (hlarge : h < 3 * p) : h = p := by
  obtain ⟨q, hq⟩ := hdvd
  have hqpos : 0 < q := by
    by_contra hzero
    have : q = 0 := by omega
    simp_all
  have hqsmall : q < 3 := by
    by_contra hqbig
    have hmul : p * 3 ≤ p * q := Nat.mul_le_mul_left p (by omega)
    omega
  have hqodd : q % 2 = 1 := by
    rw [hq, Nat.mul_mod] at hodd
    have hrem : q % 2 < 2 := Nat.mod_lt _ (by decide)
    by_contra hnot
    have hz : q % 2 = 0 := by omega
    simp [hz] at hodd
  have hqone : q = 1 := by omega
  simpa [hqone] using hq

theorem certificateGcd : Nat.gcd 1037718 5293446 = 6 := by decide

def evalMod (p x : ℕ) (coefficients : List ℕ) : ℕ :=
  coefficients.foldl (fun value coefficient => (value * x + coefficient) % p) 0

theorem boundaryValues :
    (List.range 7).map (fun x => evalMod 7 x [1, 2, 6, 22, 90, 394, 1806]) =
      [0, 4, 1, 3, 1, 3, 1] ∧
    (List.range 5).map (fun x => evalMod 5 x
      [1, 2, 6, 22, 90, 394, 1806, 8558, 41586, 206098, 1037718]) =
      [3, 1, 1, 0, 3] ∧
    evalMod 7 0 [6, 10, 24, 66, 180, 394] = 2 ∧
    evalMod 5 3 [10, 18, 48, 154, 540, 1970, 7224, 25674, 83172, 206098] = 3 := by
  decide

#print axioms eliminateTail
#print axioms twoSupportingFactors
#print axioms largeOddDivisor
#print axioms certificateGcd
#print axioms boundaryValues

end A006318StageTen
