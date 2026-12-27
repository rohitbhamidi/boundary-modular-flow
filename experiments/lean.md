# Formal mathematics record

[Research records](README.md) · Historical record · 27 December 2026 snapshot

This transcript preserves the original wording, including provisional claims, corrections and references to earlier files. The [research guide](../research/rt-transition/README.md) describes the status of the manuscript.

<p>Lean 4   |   REF2 statement review</p>

<p>TOP resubmission   |   b1d2986078140776b0387e19b8e6cb0ef73ae04b</p>

<p>REF2, review TOP alone. Section1Continuum now supplies the two scalar strips of §1.4, including their inward derivatives. Exact and LargeCharge are unchanged. S7, S1 and S3 retain their signed sources. The combined axiom output is unchanged.</p>

<p>Review revision c05740b8ecc40331ceaade6e5d8277720c68a119 · Lean and mathlib 4.37.1</p>

<p>The §1 edits in c05740b affect the paper only. The TOP source below is from b1d2986.</p>

<p>Each path heads a complete source block. The final two blocks give the combined checks and their output. The declarations are propositions. The axiom reports cover the definitions only.</p>

<p></p>

<p>RT/S7.lean</p>

<p>import Mathlib.Data.ZMod.Basic</p>

<p>import Mathlib.Data.Finsupp.Basic</p>

<p>import Mathlib.Data.Set.Card</p>

<p>import Mathlib.Analysis.SpecialFunctions.Arsinh</p>

<p>import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic</p>

<p></p>

<p>/-! The state count in §7. The lattice, its dual and the oscillators are</p>

<p>defined before imposing the light cutoff. No gap or count is an input. -/</p>

<p></p>

<p>noncomputable section</p>

<p>open scoped BigOperators</p>

<p></p>

<p>namespace RT</p>

<p>namespace Torus16</p>

<p></p>

<p>abbrev V := Fin 4 → ZMod 2</p>

<p>abbrev Vec := V → ℝ</p>

<p></p>

<p>/-- The binary code of affine functions on the sixteen points. -/</p>

<p>def affineWord (x : V → ℤ) : Prop :=</p>

<p>  ∃ (a : ZMod 2) (b : Fin 4 → ZMod 2),</p>

<p>    ∀ v : V, (x v : ZMod 2) = a + ∑ i, b i * v i</p>

<p></p>

<p>def lattice (p : Vec) : Prop :=</p>

<p>  ∃ x : V → ℤ, affineWord x ∧ (4 : ℤ) ∣ (∑ v, x v) ∧</p>

<p>    ∀ v, p v = (x v : ℝ) / Real.sqrt 2</p>

<p></p>

<p>def dual (p : Vec) : Prop :=</p>

<p>  ∀ x : Vec, lattice x → ∃ z : ℤ, (∑ v, p v * x v) = (z : ℝ)</p>

<p></p>

<p>/-- Use pre-boost labels, so that points are counted once. -/</p>

<p>def gamma (p q : Vec) : Prop := dual p ∧ dual q ∧ lattice (p - q)</p>

<p></p>

<p>def sq (p : Vec) : ℝ := ∑ v, (p v) ^ 2</p>

<p></p>

<p>/-- For p' ± q' = r^(±1) (p ± q), this equals (|p'|² + |q'|²)/2. -/</p>

<p>def chargeEnergy (r : ℚ) (p q : Vec) : ℝ :=</p>

<p>  ((r : ℝ) ^ 2 * sq (p + q) + ((r : ℝ)⁻¹) ^ 2 * sq (p - q)) / 4</p>

<p></p>

<p>/-- Chirality, species and positive mode number minus one. -/</p>

<p>abbrev Modes := (Bool × V × ℕ) →₀ ℕ</p>

<p></p>

<p>def level (a : Modes) : ℕ :=</p>

<p>  a.sum fun i n =&gt; (i.2.2 + 1) * n</p>

<p></p>

<p>abbrev State := Vec × Vec × Modes</p>

<p></p>

<p>def below (r : ℚ) (t : ℝ) : Set State :=</p>

<p>  {s | gamma s.1 s.2.1 ∧ chargeEnergy r s.1 s.2.1 + (level s.2.2 : ℝ) ≤ t}</p>

<p></p>

<p>/-- The page-one cumulative cap with c = 16, K = 1 and d = 0. -/</p>

<p>def cap (t : ℝ) : ℝ :=</p>

<p>  Real.exp ((2 * (16 : ℝ) / 3) *</p>

<p>    ∫ s in Real.sqrt (1 - 12 * t / 16)..(1 : ℝ),</p>

<p>      Real.arsinh (Real.sin (Real.pi * s / 2)))</p>

<p></p>

<p>end Torus16</p>

<p></p>

<p>open Torus16 in</p>

<p>/-- §7. The count includes the vacuum, both chiralities and the threshold.</p>

<p>Finiteness is part of the conclusion because Set.ncard is total. -/</p>

<p>def S7 : Prop :=</p>

<p>  ∀ r : ℚ, 1 ≤ r → r ≤ 6 / 5 →</p>

<p>    ∀ t : ℝ, 0 ≤ t → t ≤ 16 / 12 →</p>

<p>      (below r t).Finite ∧</p>

<p>      (below r t).ncard = (if t &lt; 1 then 1 else 33) ∧</p>

<p>      ((below r t).ncard : ℝ) ≤ cap t</p>

<p></p>

<p>end RT</p>

<p></p>

<p>#print axioms RT.S7</p>

<p></p>

<p>RT/S1.lean</p>

<p>import Mathlib.Analysis.Matrix.Spectrum</p>

<p>import Mathlib.Analysis.SpecialFunctions.Pow.Real</p>

<p></p>

<p>/-! The finite-dimensional statement of §1, in the product eigenbases.</p>

<p>The row and column index sets are the supports of the two reference states.</p>

<p>The amplitude can be rectangular and its reduced state can have a kernel. -/</p>

<p></p>

<p>noncomputable section</p>

<p>open scoped BigOperators Matrix</p>

<p></p>

<p>namespace RT</p>

<p>namespace FiniteGap</p>

<p></p>

<p>variable {m n : ℕ}</p>

<p></p>

<p>/-- Positive reference probabilities on their supports. -/</p>

<p>def probability (p : Fin m → ℝ) : Prop :=</p>

<p>  (∀ i, 0 &lt; p i) ∧ ∑ i, p i = 1</p>

<p></p>

<p>def normalized (M : Matrix (Fin m) (Fin n) ℂ) : Prop :=</p>

<p>  (∑ i, ∑ j, Complex.normSq (M i j)) = 1</p>

<p></p>

<p>/-- Entropy of MM*, with multiplicity. Real.log 0 = 0 implements 0 log 0 = 0. -/</p>

<p>def entropy (M : Matrix (Fin m) (Fin n) ℂ) : ℝ :=</p>

<p>  let ev := (Matrix.isHermitian_mul_conjTranspose_self M).eigenvalues;</p>

<p>  -(∑ i, ev i * Real.log (ev i))</p>

<p></p>

<p>/-- P acts on rows and the transposed Q acts on columns. -/</p>

<p>def E (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ) : ℝ :=</p>

<p>  -(∑ i, ∑ j, Complex.normSq (M i j) * Real.log (p i + q j)) - entropy M</p>

<p></p>

<p>def H (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ) :</p>

<p>    Matrix (Fin m) (Fin n) ℂ :=</p>

<p>  Matrix.of fun i j =&gt; (Real.rpow (p i + q j) (-(1 : ℝ) / 4) : ℂ) * M i j</p>

<p></p>

<p>/-- T is the fourth power of the Schatten 4-norm. -/</p>

<p>def T (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ) : ℝ :=</p>

<p>  let W := H M p q</p>

<p>  let B := Wᴴ * W</p>

<p>  (Matrix.trace (B * B)).re</p>

<p></p>

<p>end FiniteGap</p>

<p></p>

<p>open FiniteGap in</p>

<p>/-- §1. Finite matrix inequality, uniformly in both dimensions. -/</p>

<p>def S1 : Prop :=</p>

<p>  ∀ (m n : ℕ) (M : Matrix (Fin m) (Fin n) ℂ) (p : Fin m → ℝ) (q : Fin n → ℝ),</p>

<p>    normalized M → probability p → probability q →</p>

<p>      -Real.log 2 ≤ E M p q ∧ E M p q ≤ Real.log (T M p q) + 6 * Real.log 2</p>

<p></p>

<p>end RT</p>

<p></p>

<p>#print axioms RT.S1</p>

<p></p>

<p>RT/S3.lean</p>

<p>import Mathlib.Analysis.SpecialFunctions.Arsinh</p>

<p>import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse</p>

<p>import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic</p>

<p>import Mathlib.Data.Set.Card</p>

<p></p>

<p>/-!</p>

<p># S3 — spectrum bound, Proof §§3.1–3.7</p>

<p>Statement for REF2. State labels, rather than distinct dimensions, are counted.</p>

<p>The constants precede the charge, spectrum, window position and state type.</p>

<p>-/</p>

<p>noncomputable section</p>

<p>open Real</p>

<p>namespace RT</p>

<p>namespace Spectrum</p>

<p></p>

<p>/-- The circle Hilbert-space basis. Repeated energies count with multiplicity.</p>

<p>Nonnegativity, finite thermal trace and inversion are hypotheses below. -/</p>

<p>structure Data where</p>

<p>  State : Type</p>

<p>  c : ℝ</p>

<p>  dim : State → ℝ</p>

<p></p>

<p>def Data.energy (S : Data) (i : S.State) : ℝ := S.dim i - S.c / 12</p>

<p></p>

<p>def Data.weight (S : Data) (y : ℝ) (i : S.State) : ℝ :=</p>

<p>  Real.exp (-(2 * π) * y * S.energy i)</p>

<p></p>

<p>def Data.Z (S : Data) (y : ℝ) : ℝ := ∑' i : S.State, S.weight y i</p>

<p></p>

<p>/-- The hypotheses on the ordinary trace. No large-energy count is assumed. -/</p>

<p>def Data.Thermal (S : Data) : Prop :=</p>

<p>  0 &lt; S.c ∧ (∀ i, 0 ≤ S.dim i) ∧</p>

<p>  ∀ y : ℝ, 0 &lt; y → Summable (S.weight y) ∧ S.Z y = S.Z (1 / y)</p>

<p></p>

<p>/-- Only the subspace 0 &lt; Δ−c/12 &lt; 1 is used for the shift in §3.1.</p>

<p>Represent its dimension inequality by an injective matching of basis labels. -/</p>

<p>def Data.Shift (S : Data) : Prop :=</p>

<p>  ∃ j : {i : S.State // 0 &lt; S.energy i ∧ S.energy i &lt; 1} → S.State,</p>

<p>    Function.Injective j ∧ ∀ i, S.dim (j i) = S.dim i.val + 1</p>

<p></p>

<p>def lightExponent (c t : ℝ) : ℝ :=</p>

<p>  (2 * c / 3) * ∫ s in Real.sqrt (1 - 12 * t / c)..(1 : ℝ),</p>

<p>    Real.arsinh (Real.sin (π * s / 2))</p>

<p></p>

<p>/-- Explicit finiteness prevents the infinite-set convention for ncard</p>

<p>from making any inequality true for the wrong reason. -/</p>

<p>def countLE {ι : Type} (A : Set ι) (b : ℝ) : Prop :=</p>

<p>  A.Finite ∧ (A.ncard : ℝ) ≤ b</p>

<p></p>

<p>def Data.Light (S : Data) (K d : ℝ) : Prop :=</p>

<p>  ∀ t : ℝ, 0 ≤ t → t ≤ S.c / 12 →</p>

<p>    countLE {i : S.State | S.dim i ≤ t}</p>

<p>      (K * (1 + S.c) ^ d * Real.exp (lightExponent S.c t))</p>

<p></p>

<p>def contact : ℝ := Real.arsinh 1 / π</p>

<p></p>

<p>/-- Re W on the nonnegative real axis, before and after contact (§3.2). -/</p>

<p>def A (b : ℝ) : ℝ :=</p>

<p>  if b &lt; contact then</p>

<p>    (2 / 3 : ℝ) * (∫ s in (0 : ℝ)..1, Real.arsinh (Real.sin (π * s / 2))) +</p>

<p>    (4 / 3 : ℝ) * (∫ s in (0 : ℝ)..b, Real.arcsin (Real.sinh (π * s)))</p>

<p>  else 2 * π * b / 3</p>

<p></p>

<p>/-- c Re W, with the light continuation on the imaginary segment. -/</p>

<p>def exponent (c t : ℝ) : ℝ :=</p>

<p>  if t ≤ c / 12 then lightExponent c t</p>

<p>  else c * A (Real.sqrt (3 * (t - c / 12) / c))</p>

<p></p>

<p>/-- All unit bins in unshifted dimension, positioned at arbitrary real t ≥ 0.</p>

<p>This is the exponential form of §3.7, so empty bins need no logarithm. -/</p>

<p>def Data.BinBound (S : Data) (B p : ℝ) : Prop :=</p>

<p>  ∀ t : ℝ, 0 ≤ t →</p>

<p>    countLE {i : S.State | t ≤ S.dim i ∧ S.dim i &lt; t + 1}</p>

<p>      (B * (1 + S.c) ^ p * Real.exp (exponent S.c t))</p>

<p></p>

<p>end Spectrum</p>

<p></p>

<p>/-- §3.7. B,p and the large-c threshold may depend only on K and d. -/</p>

<p>def S3 : Prop :=</p>

<p>  ∀ K d : ℝ, ∃ B p c₀ : ℝ, 0 &lt; B ∧ 0 ≤ p ∧ 1 ≤ c₀ ∧</p>

<p>    ∀ S : Spectrum.Data, c₀ ≤ S.c → S.Thermal → S.Light K d → S.Shift →</p>

<p>      S.BinBound B p</p>

<p></p>

<p>#print axioms RT.S3</p>

<p>end RT</p>

<p></p>

<p>RT/TOP.lean</p>

<p>import RT.S3</p>

<p>import Mathlib.Analysis.SpecialFunctions.Gamma.Basic</p>

<p>import Mathlib.MeasureTheory.Constructions.Pi</p>

<p></p>

<p>/-!</p>

<p># TOP — scalar interface to the vacuum theorem on page one</p>

<p>The named inputs below stand for the continuum results of §§1, 2, 4, 5.</p>

<p>Their fields are the outputs for the complete vacuum net specified on page one.</p>

<p>No formalization of a local conformal net, nor assertion of existence of a</p>

<p>large-charge family, is implicit in this interface.</p>

<p></p>

<p>The spectrum and the shift from §3.1 enter explicitly. S3 is a separate target</p>

<p>to be used in a future proof, not an additional hypothesis of TOP.</p>

<p>-/</p>

<p>noncomputable section</p>

<p>open Real MeasureTheory</p>

<p></p>

<p>namespace RT</p>

<p>namespace Boundary</p>

<p></p>

<p>abbrev Four := Fin 4 → ℝ</p>

<p></p>

<p>/-- Vacuum data in the theorem. The real variable x is the cross-ratio.</p>

<p>law x is the spectral law in the vacuum of −log Δ(P|Q).</p>

<p>fourth x is ‖H‖₄⁴ before identifying it with the torus integral.</p>

<p>The sewing functions use the four *unequal* modular times t, i.e. are already</p>

<p>evaluated at rⱼ = 1/8 + (−1)^(j+1) i tⱼ in the paper's 1-based indexing. -/</p>

<p>structure Data where</p>

<p>  spec : Spectrum.Data</p>

<p>  law : ℝ → Measure ℝ</p>

<p>  info : ℝ → ℝ</p>

<p>  fourth : ℝ → ℝ</p>

<p>  anomaly : ℝ → Four → ℂ</p>

<p>  period : ℝ → Four → ℂ</p>

<p></p>

<p>def soft (u : ℝ) := Real.log (1 + Real.exp u)</p>

<p>def positive (u : ℝ) := max u 0</p>

<p></p>

<p>def Data.residual (M : Data) (x : ℝ) : ℝ :=</p>

<p>  M.info x - ∫ u, soft u ∂(M.law x)</p>

<p></p>

<p>def kernel (t : ℝ) : ℝ :=</p>

<p>  ‖Complex.Gamma (1 / 8 + Complex.I * (t : ℂ))‖ ^ 2 /</p>

<p>    (2 * π * Real.Gamma (1 / 4))</p>

<p></p>

<p>def traceTerm (S : Spectrum.Data) (z : ℂ) (i : S.State) : ℂ :=</p>

<p>  Complex.exp (-2 * (π : ℂ) * z * (S.energy i : ℂ))</p>

<p></p>

<p>def Data.integrand (M : Data) (x : ℝ) (t : Four) : ℂ :=</p>

<p>  Complex.exp (2 * (M.spec.c : ℂ) * M.anomaly x t) *</p>

<p>    (∑' i : M.spec.State, traceTerm M.spec (M.period x t) i) *</p>

<p>    ((∏ j : Fin 4, kernel (t j)) : ℂ)</p>

<p></p>

<p>def fourVolume : Measure Four := Measure.pi (fun _ : Fin 4 =&gt; (volume : Measure ℝ))</p>

<p></p>

<p>def Data.torus (M : Data) (x : ℝ) : ℂ :=</p>

<p>  ∫ t, M.integrand x t ∂fourVolume</p>

<p></p>

<p>def mean (c x : ℝ) : ℝ := c / 3 * Real.log (x / (1 - x))</p>

<p></p>

<p>def variance (c x : ℝ) : ℝ :=</p>

<p>  -(2 * c / 3) * (Real.log x / (1 - x) + Real.log (1 - x) / x)</p>

<p></p>

<p>def phi (z : ℝ) := Real.exp (-(z ^ 2) / 2) / Real.sqrt (2 * π)</p>

<p>def cdf (z : ℝ) := ∫ t in Set.Iic z, phi t</p>

<p></p>

<p>def profile (c x : ℝ) : ℝ :=</p>

<p>  let m := mean c x</p>

<p>  let σ := Real.sqrt (variance c x)</p>

<p>  σ * phi (m / σ) + m * cdf (m / σ)</p>

<p></p>

<p>/-- §1.4, before applying three lines. The derivative is the inward</p>

<p>one-sided derivative of the real part at the origin. -/</p>

<p>def StripData (width edge slope : ℝ) (f : ℂ → ℂ) : Prop :=</p>

<p>  let closed := {z : ℂ | 0 ≤ z.re ∧ z.re ≤ width}</p>

<p>  let interior := {z : ℂ | 0 &lt; z.re ∧ z.re &lt; width}</p>

<p>  ContinuousOn f closed ∧ DifferentiableOn ℂ f interior ∧</p>

<p>  (∃ C : ℝ, ∀ z ∈ closed, ‖f z‖ ≤ C) ∧</p>

<p>  f 0 = 1 ∧</p>

<p>  (∀ z : ℂ, z.re = 0 → ‖f z‖ ≤ 1) ∧</p>

<p>  (∀ z : ℂ, z.re = width → ‖f z‖ ≤ edge) ∧</p>

<p>  HasDerivWithinAt (fun t : ℝ =&gt; (f (t : ℂ)).re) slope (Set.Ici 0) 0</p>

<p></p>

<p>/-- Continuum §1, up to the scalar strip inputs of §1.4.</p>

<p>The two residual inequalities are conclusions only. -/</p>

<p>def Section1Continuum (M : Data) : Prop :=</p>

<p>  ∀ x ∈ Set.Ioo (0 : ℝ) 1,</p>

<p>    IsProbabilityMeasure (M.law x) ∧ Integrable soft (M.law x) ∧</p>

<p>    0 &lt; M.fourth x ∧</p>

<p>    ∃ (h : ℝ) (f g : ℂ → ℂ), 0 ≤ h ∧</p>

<p>      StripData (1 / 4) (2 * Real.sqrt 2 * M.fourth x ^ (1 / 4 : ℝ))</p>

<p>        (M.residual x + h) f ∧</p>

<p>      StripData (1 / 2) (Real.sqrt 2) (-M.residual x) g</p>

<p></p>

<p>/-- §2. The complex equality also fixes the imaginary part of the integral.</p>

<p>Convergence is explicit, avoiding default values of integrals and sums. -/</p>

<p>def Section2 (M : Data) : Prop :=</p>

<p>  ∀ x ∈ Set.Ioo (0 : ℝ) 1,</p>

<p>    (∀ t : Four, 0 &lt; (M.period x t).re ∧</p>

<p>      Summable (traceTerm M.spec (M.period x t))) ∧</p>

<p>    Integrable (M.integrand x) fourVolume ∧</p>

<p>    M.torus x = (M.fourth x : ℂ)</p>

<p></p>

<p>/-- §4 converts a uniform unit-bin estimate to a uniform integral estimate.</p>

<p>Its constants are chosen before the theory and cross-ratio. No bin bound</p>

<p>or polynomiality of T is itself an assumption about this family. -/</p>

<p>def Section4 {ι : Type} (F : ι → Data) : Prop :=</p>

<p>  ∀ B p : ℝ, 0 &lt; B → 0 ≤ p →</p>

<p>    ∃ D q c₀ : ℝ, 0 &lt; D ∧ 0 ≤ q ∧ 1 ≤ c₀ ∧</p>

<p>      ∀ i : ι, c₀ ≤ (F i).spec.c → (F i).spec.BinBound B p →</p>

<p>        ∀ x ∈ Set.Ioo (0 : ℝ) 1,</p>

<p>          ‖(F i).torus x‖ ≤ D * (1 + (F i).spec.c) ^ q</p>

<p></p>

<p>/-- §5 supplies the mean, variance and common O(1) positive-part error.</p>

<p>The residual and the mutual information are absent from this hypothesis. -/</p>

<p>def Section5 {ι : Type} (F : ι → Data) : Prop :=</p>

<p>  ∃ L : ℝ, 0 ≤ L ∧ ∀ i : ι, ∀ x ∈ Set.Ioo (0 : ℝ) 1,</p>

<p>    let M := F i</p>

<p>    let c := M.spec.c</p>

<p>    let μ := M.law x</p>

<p>    Integrable (fun u : ℝ =&gt; u) μ ∧</p>

<p>    Integrable (fun u : ℝ =&gt; (u - mean c x) ^ 2) μ ∧</p>

<p>    (∫ u : ℝ, u ∂μ) = mean c x ∧</p>

<p>    (∫ u : ℝ, (u - mean c x) ^ 2 ∂μ) = variance c x ∧</p>

<p>    (1 ≤ c → |(∫ u, positive u ∂μ) - profile c x| ≤ L)</p>

<p></p>

<p>/-- Intrinsic subtraction convention of §1.1; no individual divergent</p>

<p>continuum entropy is represented as a real number. T is the actual integral. -/</p>

<p>def Exact (M : Data) : Prop :=</p>

<p>  ∀ x ∈ Set.Ioo (0 : ℝ) 1,</p>

<p>    M.info x = (∫ u, soft u ∂(M.law x)) + M.residual x ∧</p>

<p>    M.torus x = (M.fourth x : ℂ) ∧ 0 &lt; (M.torus x).re ∧</p>

<p>    -Real.log 2 ≤ M.residual x ∧</p>

<p>    M.residual x ≤ Real.log (M.torus x).re + 6 * Real.log 2</p>

<p></p>

<p>/-- Uniform big-O in the paper, without an assumption that c is unbounded.</p>

<p>K and d are fixed before the constants and before all individual models. -/</p>

<p>def LargeCharge {ι : Type} (F : ι → Data) : Prop :=</p>

<p>  ∀ K d : ℝ, ∃ B p C c₀ : ℝ, 0 &lt; B ∧ 0 ≤ p ∧ 0 ≤ C ∧ 1 ≤ c₀ ∧</p>

<p>    ∀ i : ι, c₀ ≤ (F i).spec.c → (F i).spec.Light K d →</p>

<p>      ∀ x ∈ Set.Ioo (0 : ℝ) 1,</p>

<p>        let M := F i</p>

<p>        let c := M.spec.c</p>

<p>        ‖M.torus x‖ ≤ B * (1 + c) ^ p ∧</p>

<p>        |M.info x - profile c x| ≤ C * Real.log (2 + c)</p>

<p></p>

<p>end Boundary</p>

<p>open Boundary</p>

<p></p>

<p>/-- Page-one theorem, relative to the four named continuum and analytic inputs.</p>

<p>The finite-charge conclusion does not use the light cap. -/</p>

<p>def TOP : Prop :=</p>

<p>  ∀ (ι : Type) (F : ι → Boundary.Data),</p>

<p>    (∀ i, (F i).spec.Thermal) →</p>

<p>    (∀ i, (F i).spec.Shift) →</p>

<p>    (∀ i, Section1Continuum (F i)) →</p>

<p>    (∀ i, Section2 (F i)) →</p>

<p>    Section4 F → Section5 F →</p>

<p>    (∀ i, Exact (F i)) ∧ LargeCharge F</p>

<p></p>

<p>#print axioms RT.TOP</p>

<p>end RT</p>

<p></p>

<p>RT.lean</p>

<p>import RT.S7</p>

<p>import RT.S1</p>

<p>import RT.S3</p>

<p>import RT.TOP</p>

<p></p>

<p>/-! Statements only. This is the combined audit entry point for REF2. -/</p>

<p>#check RT.S7</p>

<p>#check RT.S1</p>

<p>#check RT.S3</p>

<p>#check RT.TOP</p>

<p></p>

<p>#print axioms RT.S7</p>

<p>#print axioms RT.S1</p>

<p>#print axioms RT.S3</p>

<p>#print axioms RT.TOP</p>

<p></p>

<p>review/axioms.txt</p>

<p>RT.S7 : Prop</p>

<p>RT.S1 : Prop</p>

<p>RT.S3 : Prop</p>

<p>RT.TOP : Prop</p>

<p>'RT.S7' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.S1' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.S3' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.TOP' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p></p>

<p>S3 proof plan for REF2</p>

<p></p>

<p>The numbers refer to lines of paper/sections/3.tex at c05740b. The target remains RT.S3 at 6aec823. Each item is a lemma to formalize, not an extra hypothesis. State labels retain multiplicity. The cutoff, coefficient and degree in the final estimate must be chosen before any spectrum or bin. Write κ for the auxiliary tilt called K in §3.4, reserving K,d for the light cap. Choose the small disk and δ₀ first, then κ, then L, then the lower threshold for c.</p>

<p></p>

<p>§3.1  Trace and high energies</p>

<p></p>

<p>1. Lines 5–8. Summable strictly positive thermal weights give finite energy sublevels.</p>

<p>2. Lines 9–12. Bound the light exponent between 0 and 2πt. Bound its increment by 2π times the bin width.</p>

<p>3. Lines 9–18. Sum the light trace in unit bins at y = 1. Multiply its bound by c/12 for the negative first moment.</p>

<p>4. Lines 14–20. Use the trace at 1/2 as a summable majorant for the derivative near 1. Differentiate inversion at 1 to obtain zero signed first moment.</p>

<p>5. Lines 21–25. Transfer (0,1) injectively to (1,2). Bound its weight by exp(2π) times that of the image band.</p>

<p>6. Lines 18–26. Control the full positive trace by the positive first moment times 1 + exp(2π). Combine with items 3–4. Count E = 0 on the light side only.</p>

<p>7. Lines 26–35. For y ≥ 1 compare each weight with its y = 1 value. Use inversion for 0 &lt; y &lt; 1.</p>

<p>8. Lines 29–35. Bound the count at E ≤ u by exp(2πyu) Z(y). Substitute y = √(c/12)/√u for u ≥ c/12.</p>

<p></p>

<p>§3.2  Potential in the strip</p>

<p></p>

<p>9. Lines 40–57. Construct the analytic branch V and even primitive W on the slit strip, normalized at zero. Identify the imaginary segment with lightExponent.</p>

<p>10. Lines 68–72. Compute the horizontal edge values and the jump of the normal derivative on each ray.</p>

<p>11. Lines 62–78. Control the logarithmic singularity and exponential tails of the Green kernel. Identify its potential with Re W by uniqueness on expanding rectangles.</p>

<p>12. Lines 79–81. Fix the intercept of the linear branch at infinity. Match both real branches to Spectrum.A at contact.</p>

<p></p>

<p>§3.3  Paired analytic factors</p>

<p></p>

<p>13. Lines 86–93. Build mass-two quantile cells. Prove the width and local counting estimates.</p>

<p>14. Lines 90–96. Control each conjugate pair minus one on compact sets. Prove analytic convergence past the closed strip, evenness and strict positivity on the real axis.</p>

<p>15. Lines 102–109. Bound the loss from clipping each logarithm and the midpoint quadrature error by total variation.</p>

<p>16. Lines 111–119. Bound the effect of moving the zeros in the near cell, the intermediate cells and the far tail separately.</p>

<p>17. Lines 96–100. Assemble the upper estimate for |B| in exponential form, including at zeros. Assemble the lower estimate on the real axis.</p>

<p></p>

<p>§3.4  Crossing with multiplicity</p>

<p></p>

<p>18. Lines 124–141. Define J, h and the even function f. Prove rapid horizontal decay on an enlarged strip.</p>

<p>19. Lines 128–136. Evaluate the Gaussian transform for either sign of E. Deduce the Gaussian crossing sum from inversion.</p>

<p>20. Lines 143–147. Differentiate under the sum and integral. Sum the even powers to obtain cosine-modulated Gaussian crossing.</p>

<p>21. Lines 148–153. Use item 8 to dominate the shifted Gaussian sum. Shift the Fourier contour in the enlarged strip and justify Fubini.</p>

<p>22. Lines 154–157. Remove the Gaussian regulator by dominated convergence. Obtain absolute convergence and zero sum for g.</p>

<p></p>

<p>§3.5  The sign at and near zero</p>

<p></p>

<p>23. Lines 167–174. On a zero-free disk choose log B real on the diameter. Bound D₁ and its derivatives with Borel–Carathéodory and Cauchy.</p>

<p>24. Lines 173–182. Expand h/h(0) through the linear tilt η. Bound the remainder and its derivative.</p>

<p>25. Lines 183–188. Bound both differentiated tails beyond log² c with a fixed cutoff in the shifted variable for g₁.</p>

<p>26. Lines 189–194. Use g(0) = 0 to retain the factor E in the error on [0,L]. Deduce the sign there.</p>

<p>27. Lines 196–203. Bound g₁ below by the truncated Gaussian integral in the small-b region.</p>

<p>28. Lines 205–215. Prove the inverse V identity. Move the g₂ contour to height V(b), bound its central Gaussian and control the exterior.</p>

<p>29. Lines 216–226. Compare the two integrals with the tilt. Patch the ranges at L and extract the lower bound for E ≥ 1.</p>

<p></p>

<p>§3.6  Contact and the high-energy tail</p>

<p></p>

<p>30. Lines 231–243. Use the unit interval in g₁ and the dual-height inequality for g₂ up to b = 0.55.</p>

<p>31. Lines 245–249. Verify the strict quartic losses on the retained low and high contours.</p>

<p>32. Lines 249–257. Prove the downward-turn margin and horizontal growth on the lowered rays.</p>

<p>33. Lines 258–262. Choose κ to beat all polynomial losses. Complete the positive lower bound through contact.</p>

<p>34. Lines 264–269. Bound the paired product on the edge and its normal derivative up to height 1/2 + 1/c.</p>

<p>35. Lines 270–277. Estimate the negative part of g in the tail. Cancel the linear exponent with item 8 and sum the remaining exponential in b over unit energy bins.</p>

<p></p>

<p>§3.7  Final count</p>

<p></p>

<p>36. Lines 282–284. Bound the first integral for negative E using monotonicity on the imaginary and real segments.</p>

<p>37. Lines 284–292. Evaluate the dual supremum for α in [0,1]. At α = 1 control the whole ray with quartic damping.</p>

<p>38. Lines 292–294. Sum the negative-energy contribution with the cumulative light cap and item 2.</p>

<p>39. Lines 296–298. Combine crossing, the light estimate and the negative tail to bound the sum on the nonnegative middle band.</p>

<p>40. Lines 296–300. Divide by the pointwise lower bound for E ≥ 1 and use the shift for 0 &lt; E &lt; 1.</p>

<p>41. Lines 298–305. Establish bounded exponent variation on a unit bin at zero, at contact and on the ray. Split bins crossing any boundary and use the same left endpoint.</p>

<p>42. Lines 300–307. Absorb the finite collection of losses into B(1+c)^p. Quantify B,p,c₀ after K,d and before all labelled spectra and real bin positions.</p>

<p></p>

<p>Signed targets and proof status   |   ea329df</p>

<p>REF2 signed S7, S1, S3 and the revised TOP at b1d2986. The original TOP was superseded. No statement has changed since the signatures.</p>

<p>Paper only   1d0741c revises §2 following REF2’s separate paper report. It is up for recheck in Proof.</p>

<p>Lean   bfb8bab proves the finite-charge result from the strips and RT.top_of_s3 : S3 → TOP. The implication still needs S3. Revisions 884860d and ea329df prove §3.1, the real contact and duality formulas, bin variation and the weighted tail bound. The intermediate spectrum estimate is open.</p>

<p></p>

<p>Proof check   |   65304c3091b591355c9127d3aad8bc762f2cefe3</p>

<p>The four signed declarations are unchanged from b1d2986. The paper under review is c782ec9. Its §2 incorporates dc98ab0. The six symbolic checks in 64c63f7 include both exchanged seam origins. REF2’s earlier pass concerned 1d0741c.</p>

<p>S7 and S1 are proved. OAI rebuilt Catena’s S7 from source and checked the counts 1, 33 and 33 at t = 0, 1 and 4/3 and the cap at 4/3, uniformly for every rational 1 ≤ r ≤ 6/5. No large-c family is inferred.</p>

<p>The §3.7 summation is checked at db97771. The proof of S3 still needs the construction, crossing and pointwise estimates for the particular analytic test in §§3.2–3.6. RT.top_of_s3 proves the implication. It does not discharge S3. The finite-charge conclusion follows separately from the named hypotheses.</p>

<p>Lean 4.37.1 rebuilt 44 project modules from source in an empty output tree and matched the statement and proof reports. Run lake env python3 review/check-proofs.py in the repository. The proof audit printed</p>

<p>RT.S7_proof : RT.S7</p>

<p>RT.S1_proof : RT.S1</p>

<p>RT.top_of_s3 : RT.S3 → RT.TOP</p>

<p>'RT.S7_proof' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.S1_proof' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.Data.Light.Z_one' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.Data.Light.high_count' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.light_dual_sup' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.exponent_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.Data.Thermal.gaussian_crossing_limit' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.Data.Thermal.gaussian_crossing_series' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Spectrum.Data.Light.bin_from_test' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.Boundary.exact_of_strips' depends on axioms: [propext, Classical.choice, Quot.sound]</p>

<p>'RT.top_of_s3' depends on axioms: [propext, Classical.choice, Quot.sound]</p>
