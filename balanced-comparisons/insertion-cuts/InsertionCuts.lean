import Std

/- The abstract counting step. The poset bounds supplying the hypotheses
   are proved on paper in README.md. No Mathlib dependency. -/
namespace InsertionCuts

structure Cells where
  left : Nat    -- A only
  right : Nat   -- B only
  neither : Nat
  both : Nat

def Cells.reverse (z : Cells) : Cells :=
  ⟨z.right, z.left, z.neither, z.both⟩

/-- The first comparison is balanced and each first count plus
    the corresponding joint count is at most the original count. -/
def Gold (n : Nat) (z : Cells) : Prop :=
  n ≤ 3 * (z.left + z.both) ∧ 3 * (z.left + z.both) ≤ 2 * n ∧
  z.left + z.both + z.left ≤ n ∧ z.left + z.both + z.both ≤ n ∧
  z.right + z.neither + z.right ≤ n ∧ z.right + z.neither + z.neither ≤ n

theorem at_crossing {n : Nat} {z : Cells}
    (sum : z.left + z.right + z.neither + z.both = n)
    (ha : 2 * (z.left + z.both) ≤ n) (hb : 2 * (z.right + z.both) ≤ n)
    (gap : 3 * z.neither ≤ n) : Gold n z ∨ Gold n z.reverse := by
  by_cases h : z.right ≤ z.left
  · left
    unfold Gold
    omega
  · right
    simp only [Gold, Cells.reverse]
    omega

/-- V includes the two sentinels. "before x" counts x preceding the pivot.
    The cells describe A = pivot before x and B = y before pivot.
    M is the number of extensions with the pivot deleted. -/
theorem gold_of_cuts {V : Type} (bot top : V) (down up before : V → Nat)
    (joint : V → V → Cells) (n q M B : Nat)
    (pos : 0 < n) (start : before bot = n) (stop : before top = 0)
    (bounded : ∀ x, x ≠ top → down x ≤ q)
    (counts : ∀ x y, down x < down y →
      let z := joint x y
      z.left + z.right + z.neither + z.both = n ∧
      before x = z.right + z.neither ∧ before y = z.right + z.both)
    (slots : ∀ x y, down x < down y →
      (joint x y).neither ≤ (q + 1 - down x - up y) * M)
    (cuts : ∀ t, t ≤ q → ∃ y, t < down y ∧ q + 1 ≤ t + up y + B)
    (small : 3 * (B * M) ≤ n) :
    ∃ x y, x ≠ bot ∧ x ≠ top ∧ y ≠ bot ∧ y ≠ top ∧ x ≠ y ∧
      (Gold n (joint x y) ∨ Gold n (joint x y).reverse) := by
  suffices step : ∀ k x, q ≤ down x + k → n ≤ 2 * before x →
      ∃ a b, a ≠ bot ∧ a ≠ top ∧ b ≠ bot ∧ b ≠ top ∧ a ≠ b ∧
        (Gold n (joint a b) ∨ Gold n (joint a b).reverse) from
    step q bot (by omega) (by omega)
  intro k
  induction k using Nat.strongRecOn with
  | ind k ih =>
    intro x ht hx
    have xt : x ≠ top := by intro h; subst x; omega
    obtain ⟨y, hxy, cap⟩ := cuts (down x) (bounded x xt)
    by_cases hy : n ≤ 2 * before y
    · have yt : y ≠ top := by intro h; subst y; omega
      have := bounded y yt
      exact ih (k - 1) (by omega) y (by omega) hy
    obtain ⟨s, px, py⟩ := counts x y hxy
    have hgap : 3 * (joint x y).neither ≤ n := by
      have size : q + 1 - down x - up y ≤ B := by omega
      have := Nat.le_trans (slots x y hxy) (Nat.mul_le_mul_right M size)
      omega
    refine ⟨x, y, ?_, xt, ?_, ?_, ?_, at_crossing s (by omega) (by omega) hgap⟩
    · intro h; subst x; omega
    · intro h; subst y; omega
    · intro h; subst y; omega
    · intro h; subst y; omega

#print axioms gold_of_cuts
end InsertionCuts
