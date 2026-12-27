import Mathlib.Analysis.SpecialFunctions.Arsinh
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Data.Set.Card

/-!
# S3 — spectrum bound, Proof §§3.1–3.7
Statement for REF2. State labels, rather than distinct dimensions, are counted.
The constants precede the charge, spectrum, window position and state type.
-/
noncomputable section
open Real
namespace RT
namespace Spectrum

/-- The circle Hilbert-space basis. Repeated energies count with multiplicity.
Nonnegativity, finite thermal trace and inversion are hypotheses below. -/
structure Data where
  State : Type
  c : ℝ
  dim : State → ℝ

def Data.energy (S : Data) (i : S.State) : ℝ := S.dim i - S.c / 12

def Data.weight (S : Data) (y : ℝ) (i : S.State) : ℝ :=
  Real.exp (-(2 * π) * y * S.energy i)

def Data.Z (S : Data) (y : ℝ) : ℝ := ∑' i : S.State, S.weight y i

/-- The hypotheses on the ordinary trace. No large-energy count is assumed. -/
def Data.Thermal (S : Data) : Prop :=
  0 < S.c ∧ (∀ i, 0 ≤ S.dim i) ∧
  ∀ y : ℝ, 0 < y → Summable (S.weight y) ∧ S.Z y = S.Z (1 / y)

/-- Only the subspace 0 < Δ−c/12 < 1 is used for the shift in §3.1.
Represent its dimension inequality by an injective matching of basis labels. -/
def Data.Shift (S : Data) : Prop :=
  ∃ j : {i : S.State // 0 < S.energy i ∧ S.energy i < 1} → S.State,
    Function.Injective j ∧ ∀ i, S.dim (j i) = S.dim i.val + 1

def lightExponent (c t : ℝ) : ℝ :=
  (2 * c / 3) * ∫ s in Real.sqrt (1 - 12 * t / c)..(1 : ℝ),
    Real.arsinh (Real.sin (π * s / 2))

/-- Explicit finiteness prevents the infinite-set convention for ncard
from making any inequality true for the wrong reason. -/
def countLE {ι : Type} (A : Set ι) (b : ℝ) : Prop :=
  A.Finite ∧ (A.ncard : ℝ) ≤ b

def Data.Light (S : Data) (K d : ℝ) : Prop :=
  ∀ t : ℝ, 0 ≤ t → t ≤ S.c / 12 →
    countLE {i : S.State | S.dim i ≤ t}
      (K * (1 + S.c) ^ d * Real.exp (lightExponent S.c t))

def contact : ℝ := Real.arsinh 1 / π

/-- Re W on the nonnegative real axis, before and after contact (§3.2). -/
def A (b : ℝ) : ℝ :=
  if b < contact then
    (2 / 3 : ℝ) * (∫ s in (0 : ℝ)..1, Real.arsinh (Real.sin (π * s / 2))) +
    (4 / 3 : ℝ) * (∫ s in (0 : ℝ)..b, Real.arcsin (Real.sinh (π * s)))
  else 2 * π * b / 3

/-- c Re W, with the light continuation on the imaginary segment. -/
def exponent (c t : ℝ) : ℝ :=
  if t ≤ c / 12 then lightExponent c t
  else c * A (Real.sqrt (3 * (t - c / 12) / c))

/-- All unit bins in unshifted dimension, positioned at arbitrary real t ≥ 0.
This is the exponential form of §3.7, so empty bins need no logarithm. -/
def Data.BinBound (S : Data) (B p : ℝ) : Prop :=
  ∀ t : ℝ, 0 ≤ t →
    countLE {i : S.State | t ≤ S.dim i ∧ S.dim i < t + 1}
      (B * (1 + S.c) ^ p * Real.exp (exponent S.c t))

end Spectrum

/-- §3.7. B,p and the large-c threshold may depend only on K and d. -/
def S3 : Prop :=
  ∀ K d : ℝ, ∃ B p c₀ : ℝ, 0 < B ∧ 0 ≤ p ∧ 1 ≤ c₀ ∧
    ∀ S : Spectrum.Data, c₀ ≤ S.c → S.Thermal → S.Light K d → S.Shift →
      S.BinBound B p

#print axioms RT.S3
end RT
