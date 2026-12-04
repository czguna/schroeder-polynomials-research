import Lean

namespace A006318Stage4

/-- The old endpoint conversion uses strict inequalities on both sides. -/
theorem oldGapEndpoints (base s cost p r : Int) (hr : p = base+r) :
    (base+(s-1)-cost < p ∧ p < base+3*s+2) ↔
      (s-1-cost < r ∧ r < 3*s+2) := by
  omega

/-- Here x = s*n, sd = s*d, and last = (s-1)*(n+d+1). -/
theorem gapEstimates (n s x d sd c prev r p last : Int)
    (hs : 3 ≤ s) (hx : 3*n ≤ x) (hd : 1 ≤ d ∧ d ≤ 2)
    (hsd : s ≤ sd ∧ sd ≤ 2*s)
    (hc : 0 ≤ prev ∧ prev ≤ c) (hn : c+100*s+200 < n)
    (hr : s-1-prev ≤ r ∧ r ≤ 4*s+9)
    (hp : p=x+r) (hlast : last=x+sd-n-d+s-1) :
    p-n+c < p-1 ∧ p-n+c < x+sd ∧ p-last > 4*s+1 ∧
    last+3*s < p-1 ∧ last+3*s < x+sd ∧ p > n+3 ∧
    sd-r < n-3*s-9 ∧ n-9*s-12 > 54*s+100 := by
  omega

theorem exclusionAfterHeightBound (n s x sd r : Int)
    (hs : 3 ≤ s) (hx : 3*n ≤ x) (hsd : s ≤ sd)
    (hn : 100*s+200 < n) (hheight : sd-r ≤ 6*s+3) :
    2*n+18*s+36 < x+r := by
  omega

/-- Two separated centers give disjoint intervals of possible leading orders. -/
theorem separatedFirstOrders (center₁ center₂ s a b : Int)
    (hcenter : 4*s < center₂-center₁)
    (ha : a ≤ center₁+3*s) (hb : center₂-s ≤ b) : a < b := by
  omega

theorem bulkEstimates (n s x d sd c p last : Int)
    (hs : 2 ≤ s) (hd : 1 ≤ d ∧ d ≤ 2)
    (hsd : s ≤ sd ∧ sd ≤ 2*s) (hc : 0 ≤ c) (hn : c+100*s+200<n)
    (hp : x+4*s+10 ≤ p ∧ p ≤ x+n+s-c-1)
    (hlast : last=x+sd-n-d+s-1) :
    p-n+c < x+sd ∧ x+sd < p-1 ∧
    last+3*s < x+sd ∧ x+sd < p-s ∧ 4*s < p-last := by
  omega

#print axioms gapEstimates
#print axioms exclusionAfterHeightBound
#print axioms bulkEstimates

end A006318Stage4
