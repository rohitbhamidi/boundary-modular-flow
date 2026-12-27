import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finsupp.Basic
import Mathlib.Data.Set.Card
import Mathlib.Analysis.SpecialFunctions.Arsinh
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-! The state count in §7. The lattice, its dual and the oscillators are
defined before imposing the light cutoff. No gap or count is an input. -/

noncomputable section
open scoped BigOperators

namespace RT
namespace Torus16

abbrev V := Fin 4 → ZMod 2
abbrev Vec := V → ℝ

/-- The binary code of affine functions on the sixteen points. -/
def affineWord (x : V → ℤ) : Prop :=
  ∃ (a : ZMod 2) (b : Fin 4 → ZMod 2),
    ∀ v : V, (x v : ZMod 2) = a + ∑ i, b i * v i

def lattice (p : Vec) : Prop :=
  ∃ x : V → ℤ, affineWord x ∧ (4 : ℤ) ∣ (∑ v, x v) ∧
    ∀ v, p v = (x v : ℝ) / Real.sqrt 2

def dual (p : Vec) : Prop :=
  ∀ x : Vec, lattice x → ∃ z : ℤ, (∑ v, p v * x v) = (z : ℝ)

/-- Use pre-boost labels, so that points are counted once. -/
def gamma (p q : Vec) : Prop := dual p ∧ dual q ∧ lattice (p - q)

def sq (p : Vec) : ℝ := ∑ v, (p v) ^ 2

/-- For p' ± q' = r^(±1) (p ± q), this equals (|p'|² + |q'|²)/2. -/
def chargeEnergy (r : ℚ) (p q : Vec) : ℝ :=
  ((r : ℝ) ^ 2 * sq (p + q) + ((r : ℝ)⁻¹) ^ 2 * sq (p - q)) / 4

/-- Chirality, species and positive mode number minus one. -/
abbrev Modes := (Bool × V × ℕ) →₀ ℕ

def level (a : Modes) : ℕ :=
  a.sum fun i n => (i.2.2 + 1) * n

abbrev State := Vec × Vec × Modes

def below (r : ℚ) (t : ℝ) : Set State :=
  {s | gamma s.1 s.2.1 ∧ chargeEnergy r s.1 s.2.1 + (level s.2.2 : ℝ) ≤ t}

/-- The page-one cumulative cap with c = 16, K = 1 and d = 0. -/
def cap (t : ℝ) : ℝ :=
  Real.exp ((2 * (16 : ℝ) / 3) *
    ∫ s in Real.sqrt (1 - 12 * t / 16)..(1 : ℝ),
      Real.arsinh (Real.sin (Real.pi * s / 2)))

end Torus16

open Torus16 in
/-- §7. The count includes the vacuum, both chiralities and the threshold.
Finiteness is part of the conclusion because Set.ncard is total. -/
def S7 : Prop :=
  ∀ r : ℚ, 1 ≤ r → r ≤ 6 / 5 →
    ∀ t : ℝ, 0 ≤ t → t ≤ 16 / 12 →
      (below r t).Finite ∧
      (below r t).ncard = (if t < 1 then 1 else 33) ∧
      ((below r t).ncard : ℝ) ≤ cap t

end RT

#print axioms RT.S7
