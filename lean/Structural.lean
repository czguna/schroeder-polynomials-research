import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Reverse
import Mathlib.NumberTheory.ArithmeticFunction
import Mathlib.Tactic.Ring

namespace A006318Stage5

open Polynomial

/-- The rational reciprocal relation after reflecting the product. -/
theorem reflectedProduct {K : Type*} [Field K] (F Q B H : K[X])
    (h : F * Q = B * H) :
    F.reverse * Q.reverse = B.reverse * H.reverse := by
  rw [← reverse_mul_of_domain, ← reverse_mul_of_domain, h]

/-- Reversal of `X^q-X`, including its zero constant coefficient. -/
theorem reverseFrobeniusPolynomial {K : Type*} [Field K] (q : ℕ) (hq : 1 < q) :
    ((X : K[X])^q - X).reverse = 1 - X^(q-1) := by
  have hdeg : (((X : K[X])^q - X).natDegree) = q := by
    rw [natDegree_sub_eq_left_of_natDegree_lt, natDegree_X_pow]
    simpa only [natDegree_X, natDegree_X_pow] using hq
  unfold reverse
  rw [hdeg, reflect_sub, reflect_monomial, revAt_le (le_refl q), Nat.sub_self, pow_zero,
    ← pow_one (X : K[X]), reflect_monomial, revAt_le hq.le]
  simp

/-- Reciprocal quotient from the divisibility witness in the split case. -/
theorem reciprocalQuotient {K : Type*} [Field K] (q : ℕ) (hq : 1 < q)
    (F Q : K[X]) (h : F * Q = X^q-X) : F.reverse * Q.reverse = 1-X^(q-1) := by
  rw [← reverse_mul_of_domain, h, reverseFrobeniusPolynomial q hq]

/-- The product error with the rational denominator still cleared. -/
theorem clearedError {R : Type*} [CommRing R] (P G Q B t g : R) (q s : ℕ)
    (hG : P * G = 1 - g^s) (hQ : P * Q = B * (1 - t^(q-1))) :
    P * (B * G - Q) = B * (t^(q-1) - g^s) := by
  calc
    _ = B * (P * G) - P * Q := by ring
    _ = _ := by rw [hG, hQ]; ring

/-- A denominator step for repeated polynomial-weighted differentiation. -/
theorem derivativeNumerator {R : Type*} [CommRing R]
    (D B U : R[X]) (i : ℕ) :
    B * (D * derivative (B * U)) - ((i : R[X]) + 2) * (D * derivative B * (B * U)) =
      B * (B * (D * derivative U) - ((i : R[X]) + 1) * (D * derivative B * U)) := by
  rw [derivative_mul]
  ring

/-- Möbius inversion of the factor-degree count, once the gcd count is known. -/
theorem invertFactorCounts (multiplicity g : ℕ → ℤ)
    (h : ∀ n > 0, ∑ d ∈ n.divisors, Int.ofNat d * multiplicity d = g n)
    {n : ℕ} (hn : 0 < n) :
    (∑ xy ∈ n.divisorsAntidiagonal,
      ArithmeticFunction.moebius xy.1 * g xy.2) = Int.ofNat n * multiplicity n := by
  simpa using (ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq
    (f := fun d => Int.ofNat d * multiplicity d) (g := g)).mp h n hn

/-- The bivariate equation required of the diagonal Frobenius roots. -/
theorem diagonalSquare {R : Type*} [CommRing R] (x y : R) :
    ((x-1)*y-3*x+9)^2-(x^2-6*x+1)*(y^2-6*y+1) =
      4*(x*y^2-3*(x+1)*y+2*x^2-12*x+20) := by ring

/-- Subtracting the two Frobenius-conjugate equations in degree two. -/
theorem diagonalSwap {R : Type*} [CommRing R] (x y : R) :
    (x*y^2-3*(x+1)*y+2*x^2-12*x+20) -
      (y*x^2-3*(y+1)*x+2*y^2-12*y+20) = (y-x)*((x-2)*(y-2)+5) := by ring

#print axioms reflectedProduct
#print axioms reverseFrobeniusPolynomial
#print axioms reciprocalQuotient
#print axioms clearedError
#print axioms derivativeNumerator
#print axioms invertFactorCounts
#print axioms diagonalSquare
#print axioms diagonalSwap

end A006318Stage5
