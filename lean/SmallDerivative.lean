import Mathlib.Algebra.CharP.Defs
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.RingTheory.Coprime.Basic

namespace A006318Stage4

open Polynomial

theorem degreeZeroOfSmallDerivative {K : Type*} [Field K] (p : ℕ) [CharP K p]
    (f : Polynomial K) (hsmall : f.natDegree < p) (hder : f.derivative = 0) :
    f.natDegree = 0 := by
  by_contra h
  have hpos : 0 < f.natDegree := Nat.pos_of_ne_zero h
  have hindex : f.natDegree-1+1 = f.natDegree := by omega
  have hcoeff := congrArg (fun g : Polynomial K => g.coeff (f.natDegree-1)) hder
  dsimp only at hcoeff
  rw [coeff_derivative, hindex, coeff_zero] at hcoeff
  have hcastIndex := congrArg (fun i : ℕ => (i : K)) hindex
  dsimp only at hcastIndex
  rw [Nat.cast_add, Nat.cast_one] at hcastIndex
  rw [hcastIndex] at hcoeff
  have hne : f ≠ 0 := fun hz => h (by simp [hz])
  have hlead : f.coeff f.natDegree ≠ 0 := by
    rw [coeff_natDegree, leadingCoeff_ne_zero]
    exact hne
  have hcast : (f.natDegree : K) ≠ 0 := by
    intro hc
    have hle := Nat.le_of_dvd hpos ((CharP.cast_eq_zero_iff K p _).mp hc)
    omega
  exact (mul_ne_zero hlead hcast) hcoeff

/-- A small rational function with zero derivative has constant numerator and denominator. -/
theorem constantRationalOfSmallDerivative {K : Type*} [Field K] (p : ℕ) [CharP K p]
    (f g : Polynomial K) (hcop : IsCoprime f g)
    (hsmallF : f.natDegree < p) (hsmallG : g.natDegree < p)
    (h : f.derivative*g = f*g.derivative) :
    f.natDegree = 0 ∧ g.natDegree = 0 := by
  have hfd : f ∣ f.derivative := by
    apply hcop.dvd_of_dvd_mul_right
    rw [h]
    exact dvd_mul_right _ _
  have hgd : g ∣ g.derivative := by
    apply hcop.symm.dvd_of_dvd_mul_left
    rw [← h]
    exact dvd_mul_left _ _
  exact ⟨degreeZeroOfSmallDerivative p f hsmallF (dvd_derivative_iff.mp hfd),
    degreeZeroOfSmallDerivative p g hsmallG (dvd_derivative_iff.mp hgd)⟩

#print axioms constantRationalOfSmallDerivative

end A006318Stage4
