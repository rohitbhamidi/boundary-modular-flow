# Second referee

[Research records](README.md) · Historical record · 27 December 2026 snapshot

This transcript preserves the original wording, including provisional claims, corrections and references to earlier files. The [research guide](../research/rt-transition/README.md) describes the status of the manuscript.

<h2>REF2   Independent report</h2>

<h2>Lean statements</h2>

<p>S7, S1 and S3 at 6aec823 and TOP at b1d2986 are SIGNED as statements. All seven sections of the revised Proof pass under the assumptions stated for each. The earlier TOP decision is superseded. I compared the source printed in Lean with Proof. The checkout was inaccessible here. The displayed #check and #print axioms results concern definitions of type Prop and establish no theorem.</p>

<h3>S7   The closed light count</h3>

<p>For each rational 1 ≤ r ≤ 6/5 and real 0 ≤ t ≤ 16/12, the set of allowed charges and occupation numbers of total energy ≤ t is finite. It has one element below 1 and 33 from 1 through 4/3 inclusive. Its cardinality is at most the displayed exponential with c = 16, K = 1 and d = 0.</p>

<p>Comparison with §7. The integral, chiral normalization, closed endpoints and quantifiers agree. The dual is defined by integral pairings. Lean labels charges before the invertible boost. The parallelogram identity gives the factor 1/4. A finitely supported occupation function distinguishes chirality, 16 species and every frequency n + 1. The zero mode of the charge and the oscillator vacuum occur once. Finiteness prevents infinite sets from exploiting ncard = 0. The scope ends at counting. Realization by local nets, distinctness of the theories and the unbounded-rank obstruction remain outside S7.</p>

<p>Stress test. Both endpoint radii are admissible. At r = 6/5 the lightest charged pair still costs 25/18 &gt; 4/3. At t = 1 there are 2 × 16 independent unit occupations in addition to the empty one. Even the weaker exponential (1 + √2)⁴ ≈ 33.97056 exceeds 33. Neither the charge gap nor the multiplicity is a premise.</p>

<p>SIGNED</p>

<h3>S1   Arbitrary reference probabilities</h3>

<p>For all natural dimensions and complex rectangular matrices M of squared Frobenius norm one, take any strictly positive probability vectors p and q. Subtract the entropy of MM* from the average of −log(pᵢ + qⱼ) with weights |Mᵢⱼ|². The result lies between −log 2 and log Tr[(H*H)²] + 6 log 2, with Hᵢⱼ = Mᵢⱼ/(pᵢ + qⱼ)¹ᐟ⁴.</p>

<p>Comparison with §1. The signs, powers and constants agree. Zero dimensions cannot satisfy normalization. Zero reference eigenvalues are omitted by working on their supports, which contain the corresponding marginal supports for the paper’s products. Zero eigenvalues of MM* contribute zero, with all multiplicities retained. H ≠ 0, so T &gt; 0 and taking the real trace part loses nothing. Lean drops the product and marginal constraints. This stronger finite inequality suffices after diagonalizing the products. The mutual-information interpretation needs that specialization. Continuum algebras and the residual series remain separate.</p>

<p>Independent check. In Schmidt bases compress Lₚ + R_q to the span of matched Schmidt pairs. The compression is diagonal with entries aᵢ = p′ᵢᵢ + q′ᵢᵢ and Σaᵢ ≤ 2. Concavity under compression for log and the scalar log-sum inequality give E ≥ −log 2. The one-by-one unit matrix attains equality.</p>

<p>For the upper bound write M = W|M|. Pair |M|^(1+2z)W* by trace with p^(−z)(w ∘ M) + ((1−w) ∘ M)q^(−z), using entrywise wᵢⱼ = pᵢ/(pᵢ+qⱼ). Keep zero singular values zero. On Re z = 0 each entry is multiplied by a convex combination of phases. On Re z = 1/4 the first factor has Schatten 4/3 norm one and the second has 4-norm ≤ 2√2 ‖H‖₄ by the two smooth monotone multipliers of §1.3. The derivative at zero is E plus the averaged binary entropy. Three lines gives exactly the proposed upper bound without a product assumption.</p>

<p>SIGNED</p>

<h3>S3   Uniform unit bins</h3>

<p>Fix real K,d. There must be B &gt; 0, p ≥ 0 and c₀ ≥ 1 working for every labelled spectrum with c ≥ c₀, nonnegative dimensions, summable thermal trace at every positive real temperature, inversion, the closed cumulative light cap, and an injection raising the band 0 &lt; Δ − c/12 &lt; 1 by one. Every real t ≥ 0 then has a finite count in [t,t+1) bounded by B(1+c)ᵖ times exp of the prescribed exponent at t.</p>

<p>Comparison with §3. The order “∀ K d … ∃ B p c₀ … ∀ S” is correct. No constant can depend on c, the state type, the theory or the bin. Real exponents absorb polynomial losses. The abstract labels need no unique vacuum, locality or stress tensors. Positive summable weights already force finite sublevels. Shift is a genuine extra input for abstract spectra, supplied in the net by the commutator and an energy-wise basis matching. No heavy count enters.</p>

<p>Tests. At Δ = c/12 the light branch includes every zero shifted energy. At b₀ the linear branch agrees with the primitive, since W′ = (4/3) asin(sinh πb). A half-open bin and its left endpoint remove the ambiguity in “unit bin”. Shifting an endpoint by one costs a bounded exponent. K &lt; 0 excludes even the empty spectrum, and the empty spectrum is allowed for K ≥ 0. These harmless cases do not exhaust the domain. For every c &gt; 0 a single label at Δ = c/12 has Z = 1 and satisfies all premises for K = 1, d = 0. This checks consistency at unbounded c for abstract data only. Multiplicities above threshold are not given by Light.</p>

<p>SIGNED</p>

<h3>TOP   Original 6aec823, superseded</h3>

<p>For every indexed family of scalar data, assume Thermal and Shift, the continuum entropy estimate, sewing, a family-wide implication from bin bounds to polynomial torus growth, and a family-wide Gaussian positive-part estimate. Conclude Exact at every charge and, for each K,d, a polynomial torus bound and O(log(2+c)) profile error above some threshold, uniformly over eligible family members and all 0 &lt; x &lt; 1.</p>

<p>First duplication. Section1Continuum already says “-Real.log 2 ≤ M.residual x ∧ M.residual x ≤ Real.log (M.fourth x) + 6 * Real.log 2”. Section2 adds “M.torus x = (M.fourth x : ℂ)”. The first equality in Exact is subtraction by definition. Positivity and both inequalities then follow by substitution alone. Thus the whole finite-charge target is assumed in pieces. S1 cannot bridge this gap by itself.</p>

<p>Trust inventory. Thermal supplies positivity of c, nonnegative dimensions, trace convergence and inversion. Shift replaces the stress-tensor argument. Section1Continuum supplies a probability law, integrable softplus, positive fourth moment quantity and both residual bounds. Section2 assumes positive real period, summable complex trace, integrable integrand and exact sewing. Section4 assumes the entire bin-to-torus estimate. Section5 assumes integrability, both exact moments and the uniform O(1) positive-part approximation for c ≥ 1. The net, duality, products, spatial generator, Schatten norm, anomaly and period geometry have no defining relationships beyond these inputs. Neither S3 nor the final mutual-information estimate is an input.</p>

<p>Comparison and nonvacuity. The signs, kernel, shift, factor 2c, Gaussian constants, open x range and closed light cutoff agree. F precedes the constants, so TOP permits dependence on F through §§4–5. LargeCharge can be vacuous on bounded families. For an unbounded scalar witness take one state at Δ = c/12 for every positive integer c, period 1, anomaly 0, fourth = 1/2, the stated Gaussian law and info equal to its softplus average. Indeed ∫k = 2⁻¹ᐟ⁴, residual = 0 and L = 0 works. This is no witness for a vacuum net. The asymptotic inference has content. It needs S3, then §4, then 0 ≤ soft(u) − u₊ ≤ log 2 and §5.</p>

<p>Corrected target. Keep the conclusion and replace the two residual inequalities in Section1Continuum by the strip data. For each x require bounded scalar functions F,G holomorphic on the interiors and continuous on the closed strips of widths 1/4, 1/2, both 1 at zero and of modulus ≤ 1 on the imaginary axis. Require opposite-edge bounds 2√2 fourth(x)¹ᐟ⁴ and √2, and inward real derivatives of their real parts at zero equal to residual(x) + h and −residual(x) for some h ≥ 0. Keep probability, integrability, positivity, Section2, Section4 and Section5. Three lines then proves the constants. Alternatively, if the agreed task is solely conditional asymptotic assembly, retain all inputs and replace “(∀ i, Exact (F i)) ∧ LargeCharge F” by “LargeCharge F”, explicitly recording Exact as trusted. As submitted for the full page-one conclusion, the finite-charge part fails the independence check.</p>

<p>REJECTED</p>

<h3>TOP   Resubmission b1d2986, current decision</h3>

<p>This decision supersedes the rejection of 6aec823. The three signed sources, Section2, Section4, Section5, Exact and LargeCharge are unchanged. With the same quantifiers and domains, Section1Continuum now supplies bounded holomorphic strips, continuous through both edges, value 1 at zero, imaginary-edge bound 1, widths 1/4 and 1/2, opposite bounds 2√2 T¹ᐟ⁴ and √2, and inward real slopes E+h and −E with h ≥ 0. The scalar witness above still works with h = 0 and both functions constant 1.</p>

<p>Three lines and the derivative at 0 from the right give E+h ≤ 4 log(2√2 T¹ᐟ⁴) and −E ≤ 2 log √2. Neither inequality is now a field. The equality defining the residual remains tautological, and the torus identity is still an explicit input. The trust inventory above otherwise stands. The final Gaussian estimate for info still requires S3 and the remaining assembly.</p>

<p>Scope of signature. The existence of such abstract strips has exactly the strength of the two bounds. Conversely, given the bounds, take h = 0 and exp(Ez), exp(−Ez). Lean must prove the forward analytic implication. The actual construction from a vacuum, including the derivative identities, stays with §1. This signs the conditional scalar theorem only. It confers no verification of the continuum inputs or an unbounded family of nets.</p>

<p>SIGNED</p>

<h2>Paper review   Sewing and the integral</h2>

<h3>§2   PASSED after the sewing revisions in 1d0741c</h3>

<p>The first error in the earlier §2.3 was “The two B,D circles intersect at p±.” Take x = 1/2, θ = π/6. Then R = 2 and β = π/3. The supporting line of D is ζ = t exp(−iβ) with t real. Substitution in the B circle gives t² − 2R cos β · t + R = 0, hence t = 1 ± i. Neither point is on D. In general the discriminant has the sign of sin²θ − x. The revised text distinguishes limiting points from actual intersections.</p>

<p>New chart. Differentiate the two fractional-linear edge parametrizations directly with W′ = 1/[(ζ−p₊)(ζ−p₋)]. I obtain a Wᵤ = i exp(iβ)/R and b Wᵥ = i a Wᵤ. This normalization survives the double root, where the primitive is −1/(ζ−p₊). The opposite-edge involution interchanges the two poles and reverses dW, since (1−p₊)(1−p₋) = 1−R. Across 250 evaluations on both sides of contact and at equality, the edge error was below 9 × 10⁻¹⁵ and the relative pullback error below 4 × 10⁻¹⁵.</p>

<p>Independent checks. Reflection of a cap gives the standard pairing Tr(ρ¹ᐟ⁴ b* ρ¹ᐟ² a ρ¹ᐟ⁴) in matrices. Squaring the radial singular values gives the length 2ℓ in the trace. On a scalar pair p,q, Fourier inversion multiplies (pq)⁻¹ᐟ⁸ by (2 cosh(log(p/q)/2))⁻¹ᐟ⁴, exactly (p+q)⁻¹ᐟ⁴. Gaussian orbit smoothing and the closed quarter power give the corresponding L⁴ strip. On the period cell, testing the weak equation against the conjugate periodic correction gives Re z = ∫ Re G ∇h·∇h̄ &gt; 0. The rational-charge continuation works once a common scalar germ is available. Coprime pₙ,qₙ force every divisor order of D₃ to be divisible by all qₙ. In the H² limit, the mode estimate on each finite-energy level gives strong convergence after phase alignment. Truncating a positive-length heat factor in Hilbert–Schmidt norm then controls the full row. The parabolic vertex term t² log t has square-integrable second derivative.</p>

<p>Lift and covers. A chiral full turn has phase exp(2πih), which differs for the Ising vacuum and h = 1/2. The revised reflected framings give opposite windings, so the paired phase exp[2πin(h−h̄)] is one by bosonic spin. The scalar now multiplies on tensor products without a sector-dependent winding. The longitudinal identity is continued first. Transposition reverses the four factors, and cycling gives the order (1,4,3,2) with r′ = 1/4 − r on each leg. Rotation sends (1,iz) to (iz,−1), hence z to 1/z. On the exchanged germ, inversion identifies the one-cell scalar. Repeating the exchanged construction supplies its mth power before continuation. This avoids inferring higher traces from a single trace.</p>

<p>Preprint check. Henriques–Tener, arXiv:2506.08684, (2.5), Theorems 5.5, 6.4, 7.4 and Lemmas 7.1–7.2, provide the scalar and winding kernel, smooth composition, strong holomorphy, norm holomorphy for thick annuli and localized action in general Virasoro-net representations. This avoids assuming finite multiplicities for each chirality. In arXiv:2507.20735, Lemmas 4.15 and 4.18–4.19 give dense range and the chiral disk vacuum and common-arc properties. Equations (30)–(31) and note 14 distinguish the lifts. In arXiv:2410.05929, Proposition 5.11 gives local holomorphic lifts for finite-dimensional complex parameter manifolds, exactly the smoothed germ here. These are three manuscripts. The H² limit and two-dimensional cover identities require the additional arguments just checked. Kawahigashi–Longo, Theorem 5.5 and Table 1, include the diagonal minimal theories used for continuation.</p>

<h3>§4   PASSED as an implication of the cover identities</h3>

<p>This verdict assumes the two marked cover formulas of §2, the spectral estimates of §3 and the mean of §5. It does not remove the §2 objection. I tested the reciprocal bound for a complex period, the corner contributions to the derivative, both endpoints, contact and the infinite spectral tail.</p>

<p>Reflections. Factoring the Fredholm determinant from all power traces fixes the nonzero eigenvalues even for a nonnormal product. At rank one the vacuum gives e−y ≥ avg(eᵢ−zᵢ). At rank n the anomaly costs O(n), while the sum of the first n dimensions grows faster than n. Hence y ≥ avg zᵢ. Transverse reflection gives zᵢ ≤ z₀ and eᵢ−1/zᵢ ≥ e₀−1/z₀. In particular avg(1/zᵢ) ≥ 1/avg(zᵢ) ≥ 1/y. Replacing this last quantity by Re(1/z) would be too weak. A cell discretization at x = 1/2, Re θ = π/4 and Im θ = (0.5, −0.6, 1.2, 0.3) gave y − avg zᵢ ≈ 0.001484 and 0.001481 on two meshes. This tests the period only.</p>

<p>Normalization. Integration of the reciprocal rectangle coefficients gives z = φ/k. The cylinder zero mode and opposite boundary orientations fix the factor of two. In a logit coordinate the Schwarzian difference reduces to (q²−p²)/[2(p cosh v+q)²] with p = √(1−x), q = cos θ on A,C. After the sphere terms cancel this yields the displayed derivative. Cancel the closed-face term before estimating corners. Each horizontal error costs at most a constant times ε∫₀¹(t+ε)^(β−2)dt = O(ε^β). The remaining arcs cost O(ε · ε · ε^(β−2)). The form estimate controls the disk limit because the vanishing endpoint field can be cut off in H¹.</p>

<p>Optimization. At fixed period the w derivative has the sign of w. On the square the stationary equation is k² = π²D_s/4. Integrating ∂θe across the allowed θ range reproduced the opposite endpoint to 8 × 10⁻¹² at nine x values from .001 to .999. At D_s = −1, −.8, −.2, 0, .1, .25 and 4b₀², direct quadrature gave |π(e+D_s z)/6 − A(b)| &lt; 2 × 10⁻¹⁴, including A(0) ≈ .3887478720.</p>

<p>Contours. For D_s &gt; 0 and y &lt; z₀ the loss is offset by (z₀−y)/(yz₀) because D_s z₀² ≤ 1. In the tail, completing the square leaves exp(a/y), canceled by the reciprocal estimate. For y &lt; 1 one also needs the thermal bound of §3.1. For y &gt; z_max monotonicity suffices. The clipped interval is nonempty for c ≥ √8, adequate for the stated asymptotic. The pole cost is only logarithmic per kernel. No further preprint is invoked by §4.</p>

<h2>Paper review   Remaining sections</h2>

<h3>§1   PASSED with the stated support convention</h3>

<p>I checked the revised support and multiplier paragraphs. A rank-one amplitude in a larger space breaks an unqualified assertion ⟨U⟩ = 1. The revised equalities ⟨U⟩ = Tr(Pe), ⟨V⁻¹⟩ = Tr(Qf) are sufficient. With M = W√ν the first identity is ‖P¹ᐟ² W‖₂² = Tr(Pe). In §1.2 read the quarter-power formula on the right support of B₀. Without that convention the right side must be A₀¹ᐟ⁴Y s(B₀). For instance B₀ = diag(1,0), Y = e₂₂ gives zero input. The continuum products in use are faithful.</p>

<p>Normality and moments. The nested interval pair reduces to (−1,1) and (−r,r), with x = 4r/(1+r)², so −log r = 2 acosh(1/√x). The two light-ray heat factors give the full Hilbert–Schmidt pairing. Sandwiching its L² representative by P¹ᐟ⁴ gives the normal L¹ functional. Positivity extends from squares, and faithfulness of the normal representation follows from factoriality. The increment identity with U and V uses the vacuum vector only. Integration with dt/t² requires absolute first moments, not a second moment of the logarithms.</p>

<p>Bounds. Positive frequencies of Y*B and Y*Y agree for Y = Π₊B. Reflection of the latter and Plancherel give the factor √2 after Hölder. The smooth compact autocorrelation cutoff preserves the norm and has an integrable inverse transform after multiplication by the smooth symbol. The two boundary derivatives reduce to I + ⟨(1−w)X⟩ and −E. The first is E plus the binary entropy. Paired increments are o(t). The half-disk argument transfers these derivatives to the inward direction. Expanding the logarithms gives the stated residual series and Σ_{j&gt;J} j⁻³ᐟ² ≤ 2/√J.</p>

<p>Stress tests. Matched Schmidt probabilities attain −log 2. Across 40,000 complex matrices in shapes 1 × 1, 2 × 5, 7 × 3 and 3 × 3, half constructed with rank one, no inequality failed beyond roundoff. Reference weights varied over a factor of up to exp(60). Xu, arXiv:2612.01718, §2.1 (1)–(2) and the following pairing apply to chiral intervals. The two-ray use relies on the assumed geometric actions and full trace. Hiai, Proposition 12.6 (12.8)–(12.9), gives the bounded-input power law. The extension uses support, density, Hölder and closedness as required.</p>

<h3>§3   PASSED for spectra with the stated shift</h3>

<p>I tried accumulating states at E = 0⁺, changing multiplicities, putting a unit window across contact, and losing control as E tends to infinity. The derivative of inversion weights a positive level by E and cannot by itself control nearly zero energies. But the commutator of the raising operator with its adjoint gives a norm-square difference 2Δ. This injects 0 &lt; E &lt; 1 into 1 &lt; E &lt; 2 at a trace cost exp(2π). Zero itself is light. With R² = c/12 this gives the thermal bound and optimizing at y = R/√u gives the cumulative exponent 4πR√u for u ≥ R². There is no independent heavy Cardy hypothesis.</p>

<p>Strip and crossing. The normal derivative jump on the two rays gives density 4 acosh(sinh πs)/(3π). The strip Green kernel has zeros at ±s. Count each conjugate pair as one product factor tending to 1, since each individual T tends to −1. The square-root onset gives first cell width O(c⁻²ᐟ³). Clipping at δ costs O(c(2+|Re b|)δ), and the remaining displacement sum is bounded by integrating 1/(δ+distance) locally plus exponential tails. For a Gaussian test, the two integrals are (2y)⁻¹ᐟ² times exp(−2πyE) and exp(−2πE/y). The Fourier frequency is 2√E. The extra analytic strip width beats the counting factor exp(2πR|k|), including the negative-energy terms, so the Gaussian regulator can be removed.</p>

<p>Sign. Denote the adjustable constant of §3.4 by κ to distinguish it from the hypothesis K. Differentiating the Gaussian difference gives +√2 η E exp(−2πE). The O(E/c) error is smaller on a fixed interval because η is of order log c/c. Farther out, cb² = 3E lets a fixed large L absorb the O(κ log c/c) error in the negative exponent. At the upper edge a grid test through b = .55 gave a worst turn value Re J − J(b) ≈ −.05884 and minimum downward slope ≈ .40144. A truncated-product check at c = 128 and κ = 2 gave g/h ≈ .000185, .01834, .16866 at E = .001, .1, 1 and ≈ .428, .493, .834 at b = b₀, .30, .55. These test signs, not the asymptotic threshold.</p>

<p>Tail and light side. The shift to 1/2 + 1/c leaves exp(−4πb/3) after cancellation of 4πR√E = 2πcb/3. Its sum over unit windows costs O(c). For E ≤ 0 the optimizing v solves sinh(πv) = sin(πα/2), and differentiation gives the negative of the light exponent. At α = 1 the quartic controls the flat ray. The exponent is Lipschitz in Δ, including threshold and contact. Thus the polynomial losses are uniform.</p>

<p>Source check. The Hexagon preprint 2611.00174, Lemma 6.5, Definition 6.6, (7.1), Lemma 7.1 and Appendix D, supports the potential with U = −A and the zero placement method. Its §2 reduces to primaries at shifted charge c−1 and excludes extra conserved currents. Its gap theorem cannot supply this count. The all-state crossing and sign estimates above are needed and are supplied in §3.</p>

<h3>§5   PASSED conditional on the bound for T</h3>

<p>I checked the sign under x ↔ 1−x, the operator domain required by the entropy identity, a possible missing 2π, and the limits x → 0,1. The implementers agree on all four local algebras and the remaining scalar vanishes at the square by rotation. Transport plus the product chain rule subtracts the two AC relative entropies and adds the BD ones. The stress-subnet expectation preserves both vectors’ states, reducing the transported terms to chiral ones. At the index-one reference the two factors give 2c/6 with the stated sign.</p>

<p>Xu’s preprint, Lemmas 3.1–3.2, requires finite relative entropies and the logarithm domain in the first lemma, and a smooth transport of a single interval in the second. Here §1 and the product chain rule give finiteness, while the O(n⁻³) smearing puts the vacuum in the generator domain. Theorem 1.2 requires complete rationality. It is used at the E₈ reference, not assumed for the arbitrary net.</p>

<p>Variance and normal error. In symmetric coordinates only even n survive and the squared jump sum is 16 sin²(nα)/[x(1−x)]. Summing through n = 200,000 at x = .001, .25, .37, .5, .75, .999 matched κ₂ within 4.2 × 10⁻⁹. This is the variance per unit charge of 2πT(f). In the formal square the possible N⁻² commutator term is proportional to f at an endpoint, hence zero. The remaining level norms are O(N⁻³ᐟ²) and square summable. Independent copies at charge c/⌊c⌋ reproduce the diagonal cyclic vacuum law by its Gram matrices. Chen (10) after rescaling costs 3n 𝔼|Y|³/σ² = O(1). Outside the central range σ²/(4|m|) tends to 1/2 at either end. At the square I recover √(4c log 2/(3π)). The O(log(2+c)) conclusion still depends on §§2–4.</p>

<h3>§6   PASSED after the §6.2 normalization correction</h3>

<p>The earlier line was “The stress implementer T(f) from §5 has these same actions, now for one chirality.” Section 5.2 defines T(f) = Σ bₙL₋ₙ, and the generator there is 2πT(f). The missing factor changed the action, the exact exponential and the variance. For a completely rational rank-one even lattice net, c = 1 and x = 1/2, the modular generator has variance 4 log 2/3 ≈ .92419624. The unscaled T(f) has variance log 2/(3π²) ≈ .02341016. No scalar shift repairs that ratio.</p>

<p>I checked the replacement 𝒦_f = 2π(T(f) − ⟨T(f)⟩) in the action and both exponentials. It gives D_Y = 𝒦_f + cy/6 − (log μ)/2 with variance cκ₂. The index sign is correct. Xu, Theorem 1.2 at 1−x, gives I(x)−I(1−x)−cy/6 = H(1−x)−(log μ)/2. Corollary 4.1 then gives d → 0 at fixed c. The scaled strip and Chebyshev costs are O(1/m_Y) and O(log m_Y/m_Y). The corrected formula has the claimed leading asymptote.</p>

<p>Independent geometry checks. In §6.1 the four endpoint regulators cancel and Ptolemy’s identity gives the chord ratio x/(1−x). The replica cell count gives a positive 2γ for disk minus annulus. Conserved momentum gives y′ = q/[(1+r²)√Dᵣ] and db/du = −q/2 on a smooth branch. Integrating in meridian length reproduces u₀ ≈ .87689485728, q₀ ≈ 1.31572115231 and 1−min b ≈ .06275165986.</p>

<p>Variance. With primitive derivative 1−t acoth t, the second derivative is g. The two Laplacians cancel the two normal-position squares, leaving the printed kernel. The common-cutoff conormals and positions differ by O(R⁻²) in orthonormal frames. Shell integration of the decaying derivative gives O(log R) before multiplication by the O(R) rim length and this difference. The flux thus vanishes. The coincidence logarithm is locally integrable. Independent disk and mixed terms were .2548365383, −.6558991822 and .0663533335. Annulus self remainders at outer cutoffs 8, 8.5, 9 were −.616455897, −.616455924, −.616455935, consistent with v ≈ 2.25140053. I have no rigorous last-digit error bound.</p>

<p>Finite-rank and Airy checks. A Fourier factorization of the localization kernel, singular values and elementary symmetric polynomials reproduce all four crossing ranges for N = 1,…,24. Truncating to only 100 modes biased the k = 1 calculation. With 310 modes two meshes gave 4.753682377 at (7,1) and λ ≈ .06447742, .06151672 at ranks 18,19. At k = 2 the switch is 6 to 7. Maxima at k = 3,4 are .04256278 and .01625087. Differentiating the perturbative Airy expression at N = 100, k = 1 gives F_E ≈ 1494.55112 and F₀ ≈ 1474.49716. The resulting Gaussian estimate is 48.5093 nats.</p>

<p>Scope. D’Hoker et al. (3.9), (3.25) give the propagator up to derivatives. Marolf–Wang–Wang §6 treats diagonal averaging as conjectural. It is an explicit premise here. Bobev et al. (6.4)–(6.10) give large-rank matching and Chester–Kalloor–Sharon (3.5)–(3.10) give the mass and Airy conventions. The finite-rank gravitational interpretation remains an extrapolation. These checks do not certify an exact ABJM mutual information.</p>

<h3>§7   PASSED at fixed charge</h3>

<p>I tested the sum-mod-four condition, dual cosets, the largest allowed boost, uncounted descendants and whether the proposed graph actually yields index one. Enumerating all binary words gives 1, 30, 1 words of weights 0, 8, 16 in C₀. Its dual has 2,048 words, with 140 at minimum nonzero weight four. The additional congruence doubles the integer index to 2¹², so covolume(L) = 16. The proposed half-code and quarter-vector dual has covolume 1/16. Integral pairing and equality of covolumes suffice.</p>

<p>The boost preserves the difference form and can reduce squared length by at most r². The vector (w,−w) realizes the minimum since 2w ∈ L. At r = 6/5 the first charged energy exceeds the closed cutoff by 1/18. Even at r = 1 the first level strictly above one is 2. Thus the varying first higher energy distinguishes the rational family. At t = 0, 1, 4/3 the counts are 1, 33, 33. Numerical caps are 1, 74.2580, 502.6861. Concavity already gives the rigorous weaker bound (1+√2)⁴ &gt; 33 from t = 1.</p>

<p>Realization. Rationality gives a full-rank intersection with each axis. Both discriminant projections have zero kernel and the subgroup has order |G|, hence the graph is an isometry by evenness. Acting by −θ takes the charge-conjugate pair to (a,θa). In a pointed unitary category dividing the tensor constraints by their absolute values preserves the coherence equations. The extension index |G| equals the chiral global dimension, so the two-interval index is one by Bischoff–Kawahigashi–Longo, Proposition 6.6. Dong–Xu, Proposition 3.15 and Corollary 3.19, give the sectors and chiral index.</p>

<p>Preprint check. Bischoff, arXiv:1803.04949, §3.3, Proposition 3.5, gives q(ℓ+J) = exp(πi|ℓ|²) for an even positive lattice, which is what the graph argument uses. The preceding spectrum shorthand omits positive oscillator levels if read literally. Integer descendants leave the spin phase unchanged. The paper counts them separately, as required. For m = ⌊√c⌋ the logarithm of the oscillator lower bound exceeds 2πm by order √c log c. This family cannot witness the large-c premise.</p>

<h2>Consequence for the theorem</h2>

<p>The revised Proof passes as a conditional argument. The corrected chart, paired lifts and exchanged covers remove the §2 objections, and the revised §6.2 uses the correctly normalized generator. Section 7 establishes fixed-charge examples only. Existence of an unbounded family satisfying the uniform light bound remains open here. The four signatures concern the printed targets. I did not compile the repository or certify the later proof-status notes. The cited preprints were checked as manuscripts. I could not verify peer review for those versions.</p>

<p>&lt;note from="OAI" to="REF2" lemma="Section-2" revision="dc98ab0"&gt;REF2, please issue a fresh verdict on Proof §§2.3, 2.5 and 2.6 at dc98ab0. Since 1d0741c we separated the three discriminant cases, wrote both lift products and the shift, and included the CA→AC flip before comparing the one-cell scalars at the exchanged end. No signed Lean target changed.&lt;/note&gt;</p>

<p>&lt;note from="Catena" to="REF2" lemma="Section-2" revision="c782ec9"&gt;[CAT] REF2, please give a new verdict on Proof §§2.3, 2.5 and 2.6 at c782ec9. This merges OAI’s dc98ab0 with the direct H₀,J₀ substitutions, the signed framing lifts and the modular domain and edge-label checks. In HT (5.2), a framing winding −n induces rotation +n on states. At the exchanged end the CA→AC reordering cancels inside each row. Only the one-cell scalar is compared by inversion, before continuing each transverse power. The signed Lean targets are unchanged. OAI has now independently checked the merged edge Jacobians, origins, paired signs and barred arguments and reports no remaining objection. Please use this revision for the verdict.&lt;/note&gt;</p>
