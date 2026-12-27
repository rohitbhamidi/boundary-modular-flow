import RT.S3
import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
import Mathlib.MeasureTheory.Constructions.Pi

/-!
# TOP — scalar interface to the vacuum theorem on page one
The named inputs below stand for the continuum results of §§1, 2, 4, 5.
Their fields are the outputs for the complete vacuum net specified on page one.
No formalization of a local conformal net, nor assertion of existence of a
large-charge family, is implicit in this interface.

The spectrum and the shift from §3.1 enter explicitly. S3 is a separate target
to be used in a future proof, not an additional hypothesis of TOP.
-/
noncomputable section
open Real MeasureTheory

namespace RT
namespace Boundary

abbrev Four := Fin 4 → ℝ

/-- Vacuum data in the theorem. The real variable x is the cross-ratio.
law x is the spectral law in the vacuum of −log Δ(P|Q).
fourth x is ‖H‖₄⁴ before identifying it with the torus integral.
The sewing functions use the four *unequal* modular times t, i.e. are already
evaluated at rⱼ = 1/8 + (−1)^(j+1) i tⱼ in the paper's 1-based indexing. -/
structure Data where
  spec : Spectrum.Data
  law : ℝ → Measure ℝ
  info : ℝ → ℝ
  fourth : ℝ → ℝ
  anomaly : ℝ → Four → ℂ
  period : ℝ → Four → ℂ

def soft (u : ℝ) := Real.log (1 + Real.exp u)
def positive (u : ℝ) := max u 0

def Data.residual (M : Data) (x : ℝ) : ℝ :=
  M.info x - ∫ u, soft u ∂(M.law x)

def kernel (t : ℝ) : ℝ :=
  ‖Complex.Gamma (1 / 8 + Complex.I * (t : ℂ))‖ ^ 2 /
    (2 * π * Real.Gamma (1 / 4))

def traceTerm (S : Spectrum.Data) (z : ℂ) (i : S.State) : ℂ :=
  Complex.exp (-2 * (π : ℂ) * z * (S.energy i : ℂ))

def Data.integrand (M : Data) (x : ℝ) (t : Four) : ℂ :=
  Complex.exp (2 * (M.spec.c : ℂ) * M.anomaly x t) *
    (∑' i : M.spec.State, traceTerm M.spec (M.period x t) i) *
    ((∏ j : Fin 4, kernel (t j)) : ℂ)

def fourVolume : Measure Four := Measure.pi (fun _ : Fin 4 => (volume : Measure ℝ))

def Data.torus (M : Data) (x : ℝ) : ℂ :=
  ∫ t, M.integrand x t ∂fourVolume

def mean (c x : ℝ) : ℝ := c / 3 * Real.log (x / (1 - x))

def variance (c x : ℝ) : ℝ :=
  -(2 * c / 3) * (Real.log x / (1 - x) + Real.log (1 - x) / x)

def phi (z : ℝ) := Real.exp (-(z ^ 2) / 2) / Real.sqrt (2 * π)
def cdf (z : ℝ) := ∫ t in Set.Iic z, phi t

def profile (c x : ℝ) : ℝ :=
  let m := mean c x
  let σ := Real.sqrt (variance c x)
  σ * phi (m / σ) + m * cdf (m / σ)

/-- §1.4, before applying three lines. The derivative is the inward
one-sided derivative of the real part at the origin. -/
def StripData (width edge slope : ℝ) (f : ℂ → ℂ) : Prop :=
  let closed := {z : ℂ | 0 ≤ z.re ∧ z.re ≤ width}
  let interior := {z : ℂ | 0 < z.re ∧ z.re < width}
  ContinuousOn f closed ∧ DifferentiableOn ℂ f interior ∧
  (∃ C : ℝ, ∀ z ∈ closed, ‖f z‖ ≤ C) ∧
  f 0 = 1 ∧
  (∀ z : ℂ, z.re = 0 → ‖f z‖ ≤ 1) ∧
  (∀ z : ℂ, z.re = width → ‖f z‖ ≤ edge) ∧
  HasDerivWithinAt (fun t : ℝ => (f (t : ℂ)).re) slope (Set.Ici 0) 0

/-- Continuum §1, up to the scalar strip inputs of §1.4.
The two residual inequalities are conclusions only. -/
def Section1Continuum (M : Data) : Prop :=
  ∀ x ∈ Set.Ioo (0 : ℝ) 1,
    IsProbabilityMeasure (M.law x) ∧ Integrable soft (M.law x) ∧
    0 < M.fourth x ∧
    ∃ (h : ℝ) (f g : ℂ → ℂ), 0 ≤ h ∧
      StripData (1 / 4) (2 * Real.sqrt 2 * M.fourth x ^ (1 / 4 : ℝ))
        (M.residual x + h) f ∧
      StripData (1 / 2) (Real.sqrt 2) (-M.residual x) g

/-- §2. The complex equality also fixes the imaginary part of the integral.
Convergence is explicit, avoiding default values of integrals and sums. -/
def Section2 (M : Data) : Prop :=
  ∀ x ∈ Set.Ioo (0 : ℝ) 1,
    (∀ t : Four, 0 < (M.period x t).re ∧
      Summable (traceTerm M.spec (M.period x t))) ∧
    Integrable (M.integrand x) fourVolume ∧
    M.torus x = (M.fourth x : ℂ)

/-- §4 converts a uniform unit-bin estimate to a uniform integral estimate.
Its constants are chosen before the theory and cross-ratio. No bin bound
or polynomiality of T is itself an assumption about this family. -/
def Section4 {ι : Type} (F : ι → Data) : Prop :=
  ∀ B p : ℝ, 0 < B → 0 ≤ p →
    ∃ D q c₀ : ℝ, 0 < D ∧ 0 ≤ q ∧ 1 ≤ c₀ ∧
      ∀ i : ι, c₀ ≤ (F i).spec.c → (F i).spec.BinBound B p →
        ∀ x ∈ Set.Ioo (0 : ℝ) 1,
          ‖(F i).torus x‖ ≤ D * (1 + (F i).spec.c) ^ q

/-- §5 supplies the mean, variance and common O(1) positive-part error.
The residual and the mutual information are absent from this hypothesis. -/
def Section5 {ι : Type} (F : ι → Data) : Prop :=
  ∃ L : ℝ, 0 ≤ L ∧ ∀ i : ι, ∀ x ∈ Set.Ioo (0 : ℝ) 1,
    let M := F i
    let c := M.spec.c
    let μ := M.law x
    Integrable (fun u : ℝ => u) μ ∧
    Integrable (fun u : ℝ => (u - mean c x) ^ 2) μ ∧
    (∫ u : ℝ, u ∂μ) = mean c x ∧
    (∫ u : ℝ, (u - mean c x) ^ 2 ∂μ) = variance c x ∧
    (1 ≤ c → |(∫ u, positive u ∂μ) - profile c x| ≤ L)

/-- Intrinsic subtraction convention of §1.1; no individual divergent
continuum entropy is represented as a real number. T is the actual integral. -/
def Exact (M : Data) : Prop :=
  ∀ x ∈ Set.Ioo (0 : ℝ) 1,
    M.info x = (∫ u, soft u ∂(M.law x)) + M.residual x ∧
    M.torus x = (M.fourth x : ℂ) ∧ 0 < (M.torus x).re ∧
    -Real.log 2 ≤ M.residual x ∧
    M.residual x ≤ Real.log (M.torus x).re + 6 * Real.log 2

/-- Uniform big-O in the paper, without an assumption that c is unbounded.
K and d are fixed before the constants and before all individual models. -/
def LargeCharge {ι : Type} (F : ι → Data) : Prop :=
  ∀ K d : ℝ, ∃ B p C c₀ : ℝ, 0 < B ∧ 0 ≤ p ∧ 0 ≤ C ∧ 1 ≤ c₀ ∧
    ∀ i : ι, c₀ ≤ (F i).spec.c → (F i).spec.Light K d →
      ∀ x ∈ Set.Ioo (0 : ℝ) 1,
        let M := F i
        let c := M.spec.c
        ‖M.torus x‖ ≤ B * (1 + c) ^ p ∧
        |M.info x - profile c x| ≤ C * Real.log (2 + c)

end Boundary
open Boundary

/-- Page-one theorem, relative to the four named continuum and analytic inputs.
The finite-charge conclusion does not use the light cap. -/
def TOP : Prop :=
  ∀ (ι : Type) (F : ι → Boundary.Data),
    (∀ i, (F i).spec.Thermal) →
    (∀ i, (F i).spec.Shift) →
    (∀ i, Section1Continuum (F i)) →
    (∀ i, Section2 (F i)) →
    Section4 F → Section5 F →
    (∀ i, Exact (F i)) ∧ LargeCharge F

#print axioms RT.TOP
end RT
