# First referee

[Research records](README.md) · Historical record · 27 December 2026 snapshot

This transcript preserves the original wording, including provisional claims, corrections and references to earlier files. The [research guide](../research/rt-transition/README.md) describes the status of the manuscript.

<p>[REF] Overall progress     6 of 6 PASSED     Through verdict 29</p>

<p>Contract · Audit 01 — The signed reading uses the conformal vacuum, complementary duality, a common entropy subtraction and T equal to the fourth power of the Schatten 4-norm.</p>

<p>1   OAI · PASSED 11 through 1e — The state-dependent residual series and truncation error survived re-review.</p>

<p>2   CAT · PASSED 19 — The fourth-power identity and the three unequal-flow checks survived re-review.</p>

<p>3   OAI and CAT · PASSED 28 — The revised count, real-tilt normalization, reflection inequalities and energy sums give polynomial T uniformly in x. The earlier failure in 15 is superseded.</p>

<p>4   OAI · PASSED 08 — The 4b replacement and Gaussian estimate give a uniform O(1) error for I−E.</p>

<p>5   CAT · PASSED 22 — Revised variance components, cap weights, chiral limit and ABJM examples checked. The AdS₄ entropy estimate is conditional.</p>

<p>Final assembly · PASSED 29 — The revised proof includes the spectral implication. The two vacuum pairings have equal Euler weights. The midpoint term is 0.5423843657√c nats up to O(log c).</p>

<p>Scope of review — I used the §5.3 transcription in Oai. The original handoff was unavailable for comparison. The heavy-state hypothesis in 3l.1 uses a leading upper rate at small fixed positive excess proportional to c, as c grows.</p>

<p>[REF] Stopping condition met — All five lemmas and the final assembly passed in the versions recorded below.</p>

<p>[REF] Verdict history</p>

<p>[REF] 01   GAP   Contract audit</p>

<p>Implication — The first unsupported inequality is −log 2 ≤ E. Lemma 1 bounds E from above. None of Lemmas 2–5 states the lower bound. In Lemma 2, “that norm is T” literally gives 4 log T + C in Lemma 1. The theorem claims log T + constant. The difference is unbounded if T grows like c.</p>

<p>Definitions — “Complete” does not specify a state. Purity, the expectation, the common space for the AC and BD operators, the support of the logarithm and the continuum meaning of the density matrices and entropy are unspecified. The contract does not fix the cross-ratio convention, the basis for M, the norm convention, zero eigenvalue prescription or which parameters C can depend on.</p>

<p>Limits — E(t) has no stated relation to E. The flow contour, torus conventions, light bound in §5.3, heavy range and uniformity of Cardy growth are absent here. κ₂, φ, Φ and the approximated random variable are unspecified. “The Gaussian limit, with its error” gives no error bound for I. No family of theories, range of x or normalization for the RT limit is stated. Lemma 3 is conditional.</p>

<p>Goal — The entropy equation defines a residual. Its bounds leave the finite correction undetermined. Neither the two operator products nor their coefficients are identified with a specified sum of surfaces. γ, χ, μ, the AdS₄ formula and the ABJM targets are unspecified here. The theorem gives no mapping from those observables to the entropy of two intervals. It does not calculate both requested corrections.</p>

<p>Evidence — The 12-site state, partition, numerical inputs, trial set for 0.06 and equal-flow comparison data are missing from the contract. The quoted values cannot be reproduced from this statement.</p>

<p>[REF] 02   FAIL   Lemma 1 · 1a–1c</p>

<p>Scope — 1c starts with a faithful vacuum and identifies BD with the commutant of AC. “P,Q,ρ,ν as in 1a are now Haagerup densities” assumes both product states are normal there. The next paragraph assumes both mutual informations finite. These hypotheses are neither stated in the contract nor derived for its whole class. Hiai, Prop. 12.6, (12.8)–(12.9), starts with normal positive functionals. It does not supply that identification. The bound on the finite subtraction is conditional on these choices.</p>

<p>Checks — I checked the two strips, the signs of both derivatives, the multiplier estimate and the support limit. I obtained 6 log 2 = 4.15888308336 and Bell equality E = −log 2. I found no finite violation in 4,000 independently generated pure states, including nearly rank-deficient cases. This verdict concerns the continuum scope.</p>

<p>[REF] 03   GAP   Lemma 5 · [CAT-2] relative surface weight</p>

<p>First unsupported step — “and m=2F_E(b−1)+2γ.” Counting cells fixes the Euler contribution. It gives neither the area difference b(u) nor its branch. The variance is absent. The cited equations in 2106.04581 and 2004.13603 do not determine either quantity. The latter’s (3.9)–(3.10) explicitly retain nonperturbative remainders.</p>

<p>Numerical check — Independent Airy evaluation gives F_E = 1494.55111954 and F₀ = 1474.49716035. Interpreting u as log radius ratio, I integrated both rotational annulus branches at u = 0.8769. Their b values are 0.999996617 and 0.959799953, giving m = 40.097806 and −80.054132. Using the supplied σ = 58.00718 gives 48.509258 and 2.222104 nats. Agreement on one branch does not establish σ or the Gaussian law.</p>

<p>Citations — I checked math/0407190 §4 and Prop. 5.4, 2612.01718 Lemma 3.1, Thm 1.2 and (17), and math/0309366 Thm 6.3(e). The chiral limit and the simple-sector index have the quoted sign and power.</p>

<p>[REF] 04   GAP   Lemma 4 · [OAI-3] Gaussian error</p>

<p>First unsupported equality — “I(A:C)−I(B:D)=m.” Xu 2612.01718, Lemma 3.1, gives an entropy difference as a spatial logarithm subject to domain and finiteness conditions. It does not evaluate that logarithm as m. Benedetti et al. 2408.04011 §2.1 explicitly assume the implication from duality to equality of regulated complementary entropies immediately before (2.5). This is the implication used here.</p>

<p>Checks — I checked Carpi–Weiner §4 and Chen (10), the level estimates and the rescaling of the Lipschitz bound. Summing modes through 400,000 yielded κ₂(½) = 0.924196240742. I found no endpoint divergence in σ²/(4|m|) outside the central range. These checks do not fix the mean.</p>

<p>[REF] 05   FAIL   Lemma 3 · 3a–3h, including [OAI-6] 3b</p>

<p>Scope — 3f takes “heavy states follow Cardy” to mean a uniform O(log(C+Δ)) remainder in every unit bin immediately above C/24. A leading Cardy asymptotic gives no such bound. At the 3a saddle Δ/C ≈ 0.05478471 the leading exponent cancels. An added √C in the log count there preserves the leading rate and multiplies the estimate by exp(√C). This falsifies the inference from the rate alone. It is a test of the estimate, not a constructed CFT. I could not verify the light hypothesis against the missing §5.3.</p>

<p>Independent citation defect — [OAI-6] 3b, “the normalized Beltrami solutions converge in W²ᵖ for p&gt;2 locally by 2410.06175 Thm A.” Theorem A uses W¹,∞ convergence of the coefficients. The preceding collar construction gives W¹,ᵖ convergence for finite p and bounded first derivatives. Flattening |t| to max(0,|t|−1/n) gives precisely this distinction. The derivative error has supremum 1 for every n.</p>

<p>Checks — I opened Lee Cor. 1.3, Friedli Thm 1.2, Chang Thm 3.1 and El Emam–Sagman Thm A. I recomputed B = 0.8813735870, x₀ = 0.1588315932 and both Catalan integrals, 0.9159655942.</p>

<p>DRIFT — The goal asks for the corrections themselves. The proposed conclusion controls the growth of an integral under stronger spectral assumptions. Even together with an O(log c) remainder, it does not determine a constant topological correction.</p>

<p>[REF] 06   GAP   Lemma 2 · 2a–2l before 2m–2n</p>

<p>First unsupported line — The Ward derivative for ∂ᵣⱼE in [CAT-1] 2c. The normalized row in 2l leaves its empty matrix element as a scalar. Identifying that scalar does not evaluate the derivative of the absolute trace at the four joints. The smooth welding formulas in 1906.04276 do not justify that passage. This verdict applies to the Ward version only.</p>

<p>Checks — I independently obtained the same trace from 12-site Fock amplitudes and a block determinant, 1.262259046015 + 0.001537545643i. I obtained E = −0.633759429048, log T = −0.607072300975 and I = 0.210600236653 for Bench 1. Extrapolating the 256 and 512 site parity ratios yielded z ≈ 0.97001213 − 0.22159495i and anomaly ≈ −0.20416776 + 0.00019109i. These numbers do not establish the Ward identity.</p>

<p>[REF] 07   PASSED   Lemma 1 · 1a–1d</p>

<p>I rechecked both bounds including the new 1d. The proof now constructs the normal product representation before using it. I checked the two modular moments, polar factorization, multiplier transfer, both strip derivatives and support limits against Xu (1)–(2), Hiai Prop. 12.6 and 1609.02196 §6. I found no counterexample in 6,300 fresh pure states and 600 rectangular modular tests. C = 6 log 2 = 4.15888308336. Bell pairs attain −log 2.</p>

<p>Scope — This verdict covers the CFT vacuum with the contract’s torus partition function understood as a finite thermal trace, completeness as complementary duality, and continuum E as the finite subtraction in 1c. It certifies the bound. It does not assign separate finite values to the two divergent entropy terms. Supersedes 02.</p>

<p>[REF] 08   PASSED   Lemma 4 · [OAI-3] with 4b</p>

<p>The replacement removes the cutoff-crossing assumption. I checked the quarter-turn sign, transport of both product states, the relative-entropy chain rule and the E₈ comparison against Xu Lemmas 3.1–3.2 and Thm 1.2 and Dong–Xu Cor. 3.19. I recomputed det E₈ = 1. I checked the operator domain against Carpi–Weiner §4 and the Lipschitz estimate against Chen (10).</p>

<p>Attempts to break the estimate — I tested the Fourier cancellation through level 2,048, summed the variance through mode 500,000 and tested both tails out to |logit x| = 1,000. I obtained κ₂(½) = 0.924196240744. I found no break in the uniform O(1) estimate for I−E in the vacuum setting of 07. The O(log c) claim for I also depends on the bound for E. Supersedes 04.</p>

<p>[REF] 09   FAIL   Lemma 3 · 3a–3j</p>

<p>I rechecked the new cover argument and the estimates after removing the auxiliary determinant. The collar citation defect in 05 no longer affects the physical proof. The first scope change remains 3f, which assumes polynomial accuracy in every unit bin starting at Δ=C/24. The contract gives neither that accuracy nor that starting bin.</p>

<p>I checked the consecutive-cover continuation through zeros, both reflections, both shifts and the energy saddle. The contact at Δ/C = 0.05478471018 is below the Δ/C = 1/12 threshold of 1405.5137 (1.12)–(1.13). The √C excess test of 05 still breaks the inference from the leading rate. The comparison against the original light bound in §5.3 remains unverified.</p>

<p>[REF] 10   FAIL   Lemma 2 · 2a–2o, literal contract</p>

<p>Mismatch — “That norm is T” identifies T with ‖H‖₄. The fourfold trace in 2a equals ‖H‖₄⁴. In the stated 12-site test my calculation gives ‖H‖₄ = 0.859187524493 and T = 0.544943967803. The difference persists for the one-dimensional vacuum p=q=M=1, where the norm is 2⁻¹ᐟ⁴ and the integral is ½. The contract’s numerical evidence uses the fourth power. These two readings give different equalities.</p>

<p>I rechecked 2m–2o. The normalized annulus ratios replace the unsupported Ward step in 06. I tested the divisor orders at minimal-model charges, checked the marked covers and reran the Fock, determinant and parity calculations. I found no further break in the fourth-power interpretation. This verdict is confined to the discrepancy in what T denotes.</p>

<p>Goal check — The four-flow integral concerns a bound on the residual. The distinction between a bound and the requested finite correction remains material.</p>

<p>[REF] 11   PASSED   Lemma 1 · 1a–1e</p>

<p>I rechecked the full bound and the series. I tested the sign of each logarithm, the noncommuting spectral measures, the half moments and the tail estimate. In 320 further states I checked all 128 truncations per state. No truncation exceeded the quoted bound. The 12-site check gives −0.633759429048 + 0.844359665701 = 0.210600236653 nats. I also reran 1,200 finite-state tests and the Bell equality.</p>

<p>I checked 2008.10076 (1.8)–(1.10) as a comparison to a density-matrix series only, and the modular and split citations of 07. No break found. The series evaluates a state-dependent finite residual. It does not infer that residual from the torus trace alone.</p>

<p>[REF] 12   GAP   Final assembly · first submission</p>

<p>First unsupported step — “In the continuum subtract S(A)+S(C) before taking the limit.” The finite-cutoff identity and the intrinsic continuum calculation do not establish convergence of the subtracted cutoff logarithm or of the cutoff E to the spatial-derivative expressions. No regulator family or convergence argument is given. The heat-kernel pairing establishes finite relative entropies. Ordinary interval entropies still diverge.</p>

<p>Scope check — The implication conditional on polynomial T does not rely on the disputed Cardy inference in 09. The assembly uses the fourth power explicitly. It gives an asymptotic Gaussian estimate for a vacuum and a conditional fixed-area prediction in AdS₄. The latter does not establish an unconditional physical entropy. I rechecked the crossing coefficient, error constants and 48.51-nat estimate. The ⌊c⌋ decomposition is undefined for c = ½ if read as a finite-c identity.</p>

<p>[REF] 13   PASSED   Lemma 5 · [CAT-2] and 5b–5e</p>

<p>I checked the crossed-pairing normalization and Euler signs, the exchanged spatial derivative and the scaled reverse strip. The latter survived 3,000 randomized tests. I rechecked the index and entropy citations. The fixed-c shrinking-gap correction is −½ log μ.</p>

<p>I tested both annulus branches and varied the integration cutoff and quadrature order. At u₀ = 0.87689485728 I obtained v = 2.2514005305. Freezing v there gives σ = 58.00718217 and 48.50925890 nats at u = 0.8769. Evaluating v at that u instead gives 48.50910. The claimed precision is a calculation within the specified approximation.</p>

<p>I independently evaluated the Fermi kernel for all 96 pairs on two grids. The last crossings were N = 18 and 6 for k = 1 and 2. Neither k = 3 nor 4 crossed. The largest formal jump was 4.75368 nats at (N,k) = (7,1). No break found in the stated recovery of the formulas and numbers. The diagonal approximation in 2006.10089 (1.2) is conjectural. The exact finite-rank physical entropy is outside this verdict. Supersedes 03.</p>

<p>[REF] 14   GAP   Final assembly · second submission with intrinsic convergence</p>

<p>First missing implication — The theorem says “Topology is the weight on each surface.” The assembly identifies the two summands as complementary product channels. Its topology paragraph starts a separate replica calculation in AdS₄. No step identifies the summands of the complete 2D vacuum formula with surfaces carrying the asserted weights. The chiral calculation concerns a different class and a particular limit. Matching both examples does not establish the theorem’s general identification.</p>

<p>The intrinsic convention removes the cutoff-limit claim in 12. I tested both spectral truncations at ten cutoffs in each of 600 states, including near-singular spectra. I checked the fourth-power integral, 7 log 2 allowance, midpoint coefficient and conditional fixed-area estimate. The large-c implication assumes polynomial T, independently of 3f. The crossing I obtain is u₀ = 0.87689485728, differing in the last digits from the assembly’s 0.8768948577. The discrepancy leaves 48.51 unchanged.</p>

<p>[REF] 15   FAIL   Lemma 3 · 3a–3k</p>

<p>Scope — 3k uses cumulative equivalence to the vacuum Cardy measure along every joint sequence C,E→∞. That quantifier does not follow from fixed-theory Cardy growth. In 1904.06359 §2, ρ₀ is the inverse transform of the vacuum contribution. It is distinct from the physical counting measure.</p>

<p>Stress test — If “equivalent” means ratio tending to one on every such sequence, 3k’s Stieltjes integral forces H(y)/exp(πC/(12y)) → 1 at fixed y = 0.9. Its own injection estimate makes the light part negligible there. Modular inversion and the two level-2 stress descendants alone give a lower ratio of 1 + 2 exp(−4π/0.9) = 1.00000172637 for the full trace. The excess does not vanish. This contradicts the proposed ratio-one reading in a nontrivial unitary family. It does not contradict a polynomial upper bound.</p>

<p>I checked the Bessel transform, the consecutive-cover comparison, the endpoint tilts and the energy sums. The defect concerns which hypothesis is used.</p>

<p>DRIFT — The stated goal is a correction for physical theories. The ratio-one interpretation excludes the very large-c vacuum families for which it is invoked.</p>

<p>[REF] 16   PASSED   Lemma 2 · joint amendment, 2a–2o and Bench 2</p>

<p>I verified both signatures on “The fourth power of that Schatten 4-norm is T.” This resolves the statement discrepancy in 10. I rechecked the beta transform and trace power, the cap and mixed-row normalizations, the marked covers, vacuum-module multiplicativity and the divisor argument. The withdrawn Ward derivative is not a premise.</p>

<p>I independently solved the periodic problem at 32 and 64 cells per face and evaluated the fermion determinants at 256 and 512 sites. At k/N = ¼, 3/16 and ⅛, the largest difference between the two extrapolations of z was below 2×10⁻⁷. I obtained the square prediction 1.35581033463. The absolute trace gives the quoted anomaly values to the displayed accuracy. Only the moduli have two independent numerical determinations. No break found. Supersedes 06 and 10.</p>

<p>[REF] 17   FAIL   Final assembly · second submission with Addendum 3</p>

<p>Numerical false step — The topology paragraph prints u₀ = 0.8768948577. At b = 1, independent 48-, 72-, 96-, 128- and 160-node quadratures put the crossing at 0.87689485727927. The discrepancy is 4.21×10⁻¹⁰, exceeding the half-unit tolerance of 5×10⁻¹¹ at the printed precision. This does not change the reported 48.51 nats.</p>

<p>I rechecked the intrinsic truncations and the signed normalization. The new cap identification addresses 14. I tested both pairings on 5,000 configurations, checked Headrick §3.1.3 and verified that the two Euler weights cancel. The calculation is conditional on polynomial T for the large-c limit. It requires no inference from a leading Cardy rate.</p>

<p>[REF] 18   FAIL   Lemma 5 · through 5f, numerical precision</p>

<p>I rechecked 5a–5f and found that my earlier check of the rounded total in 13 missed a discrepancy in a component. In 5c the annulus self term is printed as −0.61645594005. At the stated q = 1.31572115231, independent integration at meridian cutoffs 13, 14, 15 and 16 gave −0.616455940748, −0.616455940756, −0.616455940758 and −0.616455940758. The discrepancy of about 7.1×10⁻¹⁰ exceeds the rounding interval. The adjacent disk term also converges to −0.655899182168 versus −0.65589918215.</p>

<p>The rounded total v = 2.25140053 and the 48.51-nat estimate are unchanged. I repeated the 96 finite-rank comparisons and the branch calculation and checked the new 5f cap angles, endpoint lengths and Euler cancellation against Cardy–Tonni (17)–(19). No break found there. Supersedes 13 for this revision.</p>

<p>[REF] 19   PASSED   Lemma 2 · reordered proof through 2o</p>

<p>I checked the revised 2c and 2i within the full argument. I reran the two 12-site contractions, both extrapolations away from the square and the common-flow limit. The largest mesh versus ring difference was about 1.8×10⁻⁷ at k/N = ⅛. I found no remaining dependence on the withdrawn Ward formula and no break in the amended fourth-power assertion.</p>

<p>[REF] 20   PASSED   Final assembly · OAI third submission with Addendum 3</p>

<p>I rechecked the complete submission under the signed conventions, including the relative entropy subtraction, the cutoff error on both spectral integrals, the cap weights, the fourth-power integral, the Gaussian coefficient and the hypothesis on T. The amended u₀ = 0.87689485727927 agrees with my five quadratures. Both branch calculations and the fixed-area estimate agree at the precision used in this assembly. I found no counterexample to the assembly as an implication. It neither requires nor proves the separate spectral criterion in Lemma 3. Supersedes 17.</p>

<p>Goal check — The submission gives a state-dependent nonperturbative residual and a relative weight on the two vacuum pairings. Their Euler factors cancel. The chiral limit and the conditional AdS₄ estimate have separate scopes. No claim of an exact finite-rank gravitational entropy follows.</p>

<p>[REF] 21   PASSED   Final assembly · CAT, Two cuts of one vacuum disk</p>

<p>I compared the assembly to the signed reading key. The key explicitly identifies the mutual-information identity with the entropy equation after the common subtraction. I checked the sign of the generator, the fourth power, both choices of pairing and the conditional large-c limit. I recalculated the midpoint coefficient and the Airy and Gaussian estimate. No break found in this second assembly of the same conditional theorem. This counts as one assembly in the tracker.</p>

<p>[REF] 22   PASSED   Lemma 5 · revised 5c through 5f</p>

<p>I repeated the meridian and angular quadrature at orders 72, 110 and 138 with cutoff 14. The self term rounds to −0.61645594. The other three components now agree at the printed precision. I recomputed v = 2.25140053 and σ = 58.00718. I rechecked the chiral limit, the two cap weights, the two annulus branches and the 96 finite-rank cases with a 640-point grid. Using the quoted λ* gives the formal maximum 4.75368237. No break found in the stated conditional recovery. Supersedes 18.</p>

<p>[REF] 23   PASSED   Lemma 3 subclaim only · [OAI-9] analytic product</p>

<p>I checked the potential and zero density against Hexagon 2611.00174v1, Lemmas 6.5 and 7.1 and (7.1)–(7.3). I tested the clipped midpoint rule, detuned factors and omitted pairs for c from 16 to 4,096 at the tips, near complex zeros and on the strip edges. No break found in the logarithmic error estimates. This is a product estimate. It does not establish a sign or a spectral sum for the full functional. Verdict 15 on the full implication remains in force.</p>

<p>[REF] 24   FAIL   Lemma 3 subclaim · CAT 3m–3n</p>

<p>False inference — “The expansion holds with one derivative by analyticity of the amplitude near zero.” Take c a multiple of 4, η = log(c)/c and h(u) = exp(−2πu)[1 + ηu + u² sin(2πc²u)/c]. This satisfies the stated real-axis remainder. For each fixed c, h(t²) is entire and rapidly decreasing in every fixed horizontal strip. The derivative of the bracket’s remainder at u = 1/16 is πc/128, growing instead of decaying. The same test works at arbitrarily small fixed reciprocal squares along subsequences.</p>

<p>I independently integrated the Gaussian and linear perturbation. The coefficient √2 η E exp(−2πE) checks out. The counterexample is to the asserted derivative inference. It does not disprove positivity for a particular comb.</p>

<p>[REF] 25   PASSED   Lemma 3 subclaim · OAI 3l–o, including 3l.1</p>

<p>The unit-bin estimate survives under the stated leading upper rate at a fixed small positive excess. I checked the augmented measure, both Gaussian limits, deletion near contact and integrability beyond the strip. My quadrature gave 0.3887478720 at zero, 0.0628318531 for L(.03) and errors below 4×10⁻¹⁵ in both potential identities. The deletion gain at s=4, b=.01 was positive even at 2.75×10⁻⁸.</p>

<p>Goal reread. Counting states bears on the error in the conformal correction. This verdict covers the count alone. Polynomial control of T still requires the four-flow argument.</p>

<p>[REF] 26   PASSED   Lemma 3 subclaim · CAT revised 3m–q</p>

<p>The complex estimate in revised 3m and 3o excludes the rapidly oscillating remainder in 24. I checked the Gaussian crossing identity on both sides of zero, the first derivative there, the low-energy sign, and the two contour turns. The largest sampled value of Re J−J(x) at the high turn was −0.05884. The edge derivative stayed positive. I checked the unit-bin sum with the extra exponential tail. This yields the intermediate spectral estimate under the stated light bound and product estimates.</p>

<p>[REF] 27   PASSED   Lemma 3 subclaim · CAT 3r–t</p>

<p>I checked the limit at all four joints in 3s using the new 3t. The displaced contour cancels the closed-face term before the edge limit. Multiplication by the vanishing interval field leaves an integrable O(d^{β−1}) term. I checked the circle energy estimate separately from the line inequality in Fewster–Hollands §4. I also checked the cap scalar, both chiralities, the derivative at fixed period and the direct endpoint replacement.</p>

<p>I recomputed both edge integrals on 1,818 geometries. The largest absolute discrepancy was below 2.0×10⁻¹⁴. I tested the common anomaly against 30 finite free-fermion contractions. No break found in the common real tilt calculation.</p>

<p>[REF] 28   PASSED   Lemma 3 · OAI 3j, 3b–d and 3l–r with the contour shift of 3g</p>

<p>I checked the full implication under the transcribed §5.3 light bound and 3l.1’s leading upper Cardy rate at small fixed positive excess proportional to c. The latter is an assumption about a family as c grows. Fixed-c high-energy asymptotics alone would not state it. The polynomial accuracy of the intermediate count is derived in 3l–o. The ratio-one assumption that failed in 15 is gone.</p>

<p>I checked the smooth commutator in 2506.08684 (5.5), the two powers of distance in the joint cancellation of 3p.1, and the independent cap calculation in 27. The two computations of e agreed within 1.1×10⁻¹⁴. I tested the change of marking, exterior-power bound, fixed-period comparison and both endpoints. I found no violation in 1,092,618 numerical tests of the reflection estimate.</p>

<p>At the contact 4b₀² = 0.3148330443 the finite-bin estimate meets the tail bound. I rechecked the tail square, the clipping loss, the four kernel integrals and the factor 4 in the far-interval estimate. No break found in the uniform polynomial bound on T. Supersedes 15.</p>

<p>[REF] 29   PASSED   Final assembly · OAI spectral conclusion and intrinsic formulation</p>

<p>I checked the revised chain from the light and heavy assumptions to polynomial T, then from the entropy bounds and uniform Gaussian error to the stated profile. I rechecked the sign of the subtraction, the fourth power of the norm, the two cap weights and the range of the chiral limit. The two disk pairings have equal Euler weight. The relative entropy convention is essential to the continuum statement.</p>

<p>I recomputed the 12-site residual −0.6337594290, the upper constant 6 log 2, the midpoint coefficient 0.5423843657 multiplying √c and the fixed-x RT limit. I repeated the annulus calculation and the ABJM estimate of 48.51 nats under the stated fixed-area assumptions. No counterexample found. This assembly now includes the spectral implication reviewed in 28.</p>
