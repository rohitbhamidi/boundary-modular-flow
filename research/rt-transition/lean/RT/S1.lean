import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! The finite-dimensional statement of §1, in the product eigenbases.
The row and column index sets are the supports of the two reference states.
The amplitude can be rectangular and its reduced state can have a kernel. -/

noncomputable section
open scoped BigOperators Matrix

namespace RT
namespace FiniteGap

variable {m n : ℕ}

/-- Positive reference probabilities on their supports. -/
def probability (p : Fin m → ℝ) : Prop :=
  (∀ i, 0 < p i) ∧ ∑ i, p i = 1

def normalized (M : Matrix (Fin m) (Fin n) ℂ) : Prop :=
  (∑ i, ∑ j, Complex.normSq (M i j)) = 1

/-- Entropy of MM*, with multiplicity. Real.log 0 = 0 implements 0 log 0 = 0. -/
def entropy (M : Matrix (Fin m) (Fin n) ℂ) : ℝ :=
  let ev := (Matrix.isHermitian_mul_conjTranspose_self M).eigenvalues;
  -(∑ i, ev i * Real.log (ev i))

/-- P acts on rows and the transposed Q acts on columns. -/
def E (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ) : ℝ :=
  -(∑ i, ∑ j, Complex.normSq (M i j) * Real.log (p i + q j)) - entropy M

def H (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ) :
    Matrix (Fin m) (Fin n) ℂ :=
  Matrix.of fun i j => (Real.rpow (p i + q j) (-(1 : ℝ) / 4) : ℂ) * M i j

/-- T is the fourth power of the Schatten 4-norm. -/
def T (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ) : ℝ :=
  let W := H M p q
  let B := Wᴴ * W
  (Matrix.trace (B * B)).re

end FiniteGap

open FiniteGap in
/-- §1. Finite matrix inequality, uniformly in both dimensions. -/
def S1 : Prop :=
  ∀ (m n : ℕ) (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ),
    normalized M → probability p → probability q →
      -Real.log 2 ≤ E M p q ∧ E M p q ≤ Real.log (T M p q) + 6 * Real.log 2

end RT

#print axioms RT.S1
