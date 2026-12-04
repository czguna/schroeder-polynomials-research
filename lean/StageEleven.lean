import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Tactic.Ring

namespace A006318StageEleven

theorem enoughSmallClusters (m u : ℕ) (hm : 11 ≤ m) (hu : 3 * u ≤ 2 * m + 1) :
    3 ≤ m - u := by
  omega

theorem rootCountBound (n r : ℕ) (h : n < 2 * r + 2) :
    n / 2 ≤ r := by
  omega

theorem cyclicComponentOrder {G : Type*} [Group G] (x : G) {k : ℕ} (hk : k ≠ 0) :
    orderOf (x ^ k) = orderOf x / Nat.gcd (orderOf x) k := by
  exact orderOf_pow' x hk

theorem firstProjectionDiscriminant {R : Type*} [CommRing R] (v : R) :
    (3 * v)^2 - 4 * (v + 2) * (2 * v ^ 2 + 2 * v) =
      -v * (8 * v ^ 2 + 15 * v + 16) := by
  ring

theorem secondProjectionDiscriminant {R : Type*} [CommRing R] (w : R) :
    (w ^ 2 + 3 * w + 2)^2 - 16 * w ^ 2 =
      (w ^ 2 - w + 2) * (w ^ 2 + 7 * w + 2) := by
  ring

#print axioms enoughSmallClusters
#print axioms rootCountBound
#print axioms cyclicComponentOrder
#print axioms firstProjectionDiscriminant
#print axioms secondProjectionDiscriminant

end A006318StageEleven
