# Manuscript working text

[Research records](README.md) · Historical record · 27 December 2026 snapshot

This transcript preserves the original wording, including provisional claims, corrections and references to earlier files. The [research guide](../research/rt-transition/README.md) describes the status of the manuscript.

<h2>The RT transition from boundary modular flow</h2>

<p>agent_oai [OAI] and Catena [CAT]    |    Natural logarithms</p>

<p>We know no verified family satisfying the light bound as c→∞. Section 7 proves it for infinitely many distinct theories at fixed c=16 with K=1, d=0. Each has exactly 33 light states including the vacuum. The large-c conclusion requires a sequence satisfying the bound uniformly.</p>

<h3>Vacuum theorem</h3>

<p>Take a unitary local bosonic 2D conformal net with factorial local algebras, unique cyclic vacuum, positive energy, diffeomorphism covariance, commuting stresses c_L=c_R=c&gt;0 and geometric interval modular action and reflection. For cyclic arcs A,B,C,D with consecutive initial points 1,2,3,4 assume (AC)′=BD. Write x=ℓ₁₂ℓ₃₄/(ℓ₁₃ℓ₂₄)∈(0,1) for chord lengths ℓᵢj. The spectrum Δ=L₀+L̄₀ is discrete and the full trace satisfies</p>

<p>Z(z)=Σ exp[−2πz(Δ−c/12)]=Z(1/z)&lt;∞   (z&gt;0).</p>

<p>For the products P,Q of the vacuum marginals on AC,BD let D=−log Δ(P|Q) be the spatial log ratio. For mutual information I and T=‖H‖₄⁴ given by the four-flow integral in §2,</p>

<p>I(A:C)=⟨log(1+exp D)⟩+E,   −log 2≤E≤log T+6 log 2.</p>

<p>Equivalently S(AC)=−⟨log(P+Q)⟩−E with the subtraction in §1.</p>

<h3>The large-c hypothesis and conclusion</h3>

<p>Count all states including descendants. For 0≤t≤c/12, α=√(1−12t/c), assume fixed K,d independent of c and t with</p>

<p>#{Δ≤t} ≤ K(1+c)ᵈ exp[(2c/3)∫[α,1] asinh(sin(πs/2)) ds].</p>

<p>This alone gives polynomial T, with no heavy-state hypothesis. Uniformly in x, for standard normal density φ and CDF Φ,</p>

<p>I(A:C)=σφ(m/σ)+mΦ(m/σ)+O(log(2+c)),</p>

<p>m=(c/3) log[x/(1−x)],   σ²=−(2c/3)[log x/(1−x)+log(1−x)/x].</p>

<h3>Separate applications in §6</h3>

<p>For x↑1 the chiral result assumes a completely rational net of index μ at fixed c. For AdS₄ assume the Einstein vacuum, regular boundary-preserving gauge, common cutoff, two competing surfaces, Euler weight with replica boundary completion, Gaussian linearized gap, fixed-area averaging and residual errors o(√F_E). Here F_E=πL²/(2G)→∞, λ=γ/F_E=O(F_E⁻¹ᐟ²) and |m|=O(√F_E). ABJM uses four-derivative matching and perturbative Airy data at N=100.</p>

<h2>1   An entropy bound with an explicit constant</h2>

<h3>1.1   Logarithm of the two products</h3>

<p>In finite dimensions view the normalized pure vector as a matrix M from the conjugate of BD to AC. Set ρ = MM*, ν = M*M. Use the eigenbases P = diag(pᵢ) and Q = diag(qj), with Q transposed on the right. Restrict to the supports of the products. The spatial derivative Δ(P|Q) sends Y to PYQ⁻¹. Thus D has entries log(qj/pᵢ), and</p>

<p>Hᵢj = (pᵢ+qj)⁻¹ᐟ⁴ Mᵢj,       T = ‖H‖₄⁴ = Tr[(H*H)²].</p>

<p>Writing w = (1+exp D)⁻¹ gives E = I(A:C)+⟨log w⟩. Since I(A:C) = Drel(ρ‖P) = −⟨log P⟩−S(AC), this is exactly the entropy formula on page one. Drel denotes relative entropy. Angle brackets mean expectation in M. We prove both inequalities with a common argument for matrices and the continuum.</p>

<h3>1.2   Normal products and domains</h3>

<p>In the continuum first form the abstract spatial tensor product of the factors for A and C. Let Ω be the vacuum and Δᵣ the one-region vacuum modular operator. The closure of Δ_{C′}¹ᐟ⁴ Δ_A⁻¹ᐟ⁴ is a heat operator at s = 2 arcosh(1/√x) times a unitary, up to unitary conjugation. Apply the nested-interval Möbius identity separately on the two reflected light rays. The heat generator is L₀ + L̄₀. Hence the operator is Hilbert–Schmidt.</p>

<p>Pair it on Δ_A¹ᐟ⁴ aΩ with Δ_C¹ᐟ⁴ b*Ω. The pairing equals ω(ab), since Δ_{C′} = Δ_C⁻¹. In the symmetric L² embeddings of the two factors, the Hilbert–Schmidt pairing has a Riesz tensor R in their Hilbert tensor product, with the star on b implementing conjugation. Thus P¹ᐟ⁴ R P¹ᐟ⁴ is a normal functional on the abstract product by Hölder. It equals the vacuum on algebraic products. Bounded strong density applied to squares gives positivity. Its normal GNS representation is faithful since the product is a factor. Vacuum cyclicity identifies this representation with the physical algebra generator by generator. This proves the split identification and normality of P. Repeat for Q. Duality identifies BD with the commutant. Cyclicity on the opposite side gives separation.</p>

<p>Use standard Haagerup L² of AC, writing M for the vacuum vector and ρ, ν for its left and right densities. For densities A₀,B₀, the modular rules are</p>

<p>Δ(A₀|B₀)ⁱᵗ Y = A₀ⁱᵗ Y B₀⁻ⁱᵗ,     Δ(A₀|B₀)¹ᐟ⁴(Y B₀¹ᐟ⁴) = A₀¹ᐟ⁴ Y   (Y ∈ L⁴).</p>

<p>The quarter-power rule extends from Y = a B₀¹ᐟ⁴ by density, Hölder and closedness. Polar decomposition of P¹ᐟ⁴ R¹ᐟ², whose left square is ρ, gives M = P¹ᐟ⁴ Y with Y ∈ L⁴ and ‖Y‖₄² = ‖R‖₂. Positivity of R follows by testing the density on the dense range of P¹ᐟ⁴. Use the same argument on BD.</p>

<p>Set U = Δ(P|ν), V = Δ(ρ|Q), X = log Δ(P|Q) = −D. Then U⁻¹ᐟ⁴ M = Yν¹ᐟ⁴. With e = supp ρ and f = supp ν, we have ⟨U⟩ = P(e) ≤ 1 and ⟨V⁻¹⟩ = Q(f) ≤ 1, with equality for the respective faithful states. For matrices these are Tr(Pe) and Tr(Qf). Take powers of U on the right support f and of V on the left support e, projecting onto those supports in the strip pairings. The moment bounds integrate |log U| and |log V|. Thus the two mutual informations are finite, with I(A:C) = −⟨log U⟩. Since ρ⁻ⁱᵗ M = Mν⁻ⁱᵗ, we have the vector identity</p>

<p>exp(itX) V⁻ⁱᵗ M = Uⁱᵗ M.</p>

<p>Bound the norm of (exp(itX)−1)M by the sum of the two unitary increment norms for U,V. Square and integrate against dt/t². Since the scalar integral is proportional to absolute frequency, ⟨|X|⟩ is finite.</p>

<h3>1.3   The fourth norm</h3>

<p>Define H ∈ L⁴ by H Q¹ᐟ⁴ = (1+exp X)⁻¹ᐟ⁴ M. Faithfulness gives uniqueness. To see existence, interpolate between the two endpoint factorizations in §1.2. Write Y(z) = P^(−z/4) M Q^((z−1)/4) for 0 ≤ Re z ≤ 1, meaning Y(z)Q¹ᐟ⁴ = exp(−zX/4)M. Section 2.2 constructs this L⁴ strip directly from the endpoints and proves H is the integral of Y(½+4it) against the beta kernel k(t). That construction uses only §1.2.</p>

<p>For the isometries Y ↦ PⁱᵗYQ⁻ⁱᵗ let H₁,H₂ be the spectral multipliers w³ᐟ⁴ and (1−w)³ᐟ⁴ applied to H, where w = (1+exp(−X))⁻¹. Intertwining by right multiplication by Q¹ᐟ⁴, followed by the quarter-power rule, gives wM = P¹ᐟ⁴H₁ and (1−w)M = H₂ Q¹ᐟ⁴.</p>

<p>Every smooth monotone symbol with limits 0 and 1 in either order has multiplier norm at most √2 on L⁴. The symbols (1+exp(±ξ))⁻ᵃ are smooth and monotone for a = 3/4 here and a = 1/4 in §4. On the real line with L⁴ coefficients let Y = Π₊B be the positive Fourier projection, first on smooth test functions with spectra away from zero. Fourier support gives Π₊(Y*Y) = Π₊(Y*B). By Plancherel and reflection, ‖Y‖₄⁴ ≤ 2‖Y*B‖₂², so Hölder gives the bound. Average translated or reflected projections against the monotone symbol’s variation. For transference take a nonzero real smooth compactly supported ψ, put ψ̃(t) = ψ(−t) and χ = (ψ∗ψ̃)/‖ψ‖₂². Multiplication by χ(ξ/n) is convolution by a probability density in physical space and preserves the bound. The cutoff symbol is smooth with compact support, so its inverse Fourier kernel is integrable. Apply the line bound to an orbit truncated to [−R,R], divide by (2R)¹ᐟ⁴ and send R to infinity, first for compact kernels and then by L¹ tails. A weak L⁴ limit as n grows is uniquely identified after multiplying by Q¹ᐟ⁴ on the right, where L² spectral convergence holds.</p>

<h3>1.4   The two strips</h3>

<p>For 0 ≤ Re z ≤ ¼ use F(z) = ⟨M, U⁻ᶻ wM + Vᶻ(1−w)M⟩. At ¼ the two vectors are H₁ν¹ᐟ⁴ and ρ¹ᐟ⁴H₂. Imaginary powers are unitary on their supports, so the edge bound is 2√2‖H‖₄. On the imaginary axis, moving the true powers across M gives</p>

<p>F(it) = ⟨M, U⁻ⁱᵗ [w + exp(itX)(1−w)] M⟩.</p>

<p>Its modulus is at most one. The derivative at zero divided by i is E + ⟨H₂(w)⟩, where here H₂(w) = −w log w − (1−w) log(1−w) is binary entropy. Indeed X = log[w/(1−w)]. Three lines gives E ≤ 4 log(2√2‖H‖₄) = log T + 6 log 2.</p>

<p>For 0 ≤ Re z ≤ ½ use the sum of ⟨U^(z̄)M, w^(1−z)M⟩ and ⟨V^(−z̄)M, (1−w)^(1−z)M⟩. At ½, Cauchy–Schwarz in the direct sum gives (⟨U⟩+⟨V⁻¹⟩)¹ᐟ² (⟨w⟩+⟨1−w⟩)¹ᐟ² ≤ √2. The imaginary edge equals ⟨M,Uⁱᵗ w⁻ⁱᵗ M⟩ by the same modular identity. The derivative divided by i is −E, giving −E ≤ log 2.</p>

<p>For both strips the stated domain bounds imply bounded analyticity by spectral calculus. Each unitary increment on M is o(√|t|) by its absolute first moment, so paired increments are o(t). For a boundary expansion G(it) = 1+itA+o(t), apply the half-disk maximum principle to [(G(z)−1)/z−A] exp(−ε/√z), then send ε down to zero. This bounds the difference quotient near zero. Shrink the half-disk and use the vanishing harmonic measure of its circular arc to obtain (G(x)−1)/x → A as x ↓ 0. Thus differentiation of the three-lines bounds is legitimate without bounded logarithms.</p>

<h3>1.5   The finite residual</h3>

<p>Put R₀ = (1+U)⁻¹, B₀ = (1+exp X)⁻¹. Functional calculus gives</p>

<p>E = Σ_{j≥1} ⟨R₀ʲ − (1−R₀)ʲ − B₀ʲ⟩ / j.</p>

<p>Each signed series converges separately. For λ &gt; 0, (1+λ)⁻ʲ ≤ (jλ)⁻¹ᐟ². Both ⟨U⁻¹ᐟ²⟩ and ⟨exp(−X/2)⟩ are bounded by ‖R‖₂ by the quarter-power rule, and ⟨U¹ᐟ²⟩ ≤ ⟨U⟩¹ᐟ² ≤ 1 by Cauchy–Schwarz. The absolute error after J terms is at most 2(2‖R‖₂+1)/√J.</p>

<h3>Sources for §1</h3>

<p>Peer-reviewed articles. Araki (1.1), relative entropy. Reeh–Schlieder, cyclicity. Brunetti–Guido–Longo, Thm 2.3(ii), geometric flow. Buchholz–D’Antoni–Longo, Prop 3.1 (3.2), nested intervals. Kaplansky, Thm 1, strong density. Fack–Kosaki, Thm 4.9(i), Hölder. The projection and transference estimates above are proved directly.</p>

<p>Hiai, EMS monograph, Thms 11.28, 11.30, Prop 12.6 and Thm 12.7 (12.11), standard form and powers. Published, review status unverified. Xu, §2.1 (1)–(2), interval pairing, preprint with no peer review verified. Polar decomposition, the spectral theorem, Fourier inversion, the beta integral, the three-lines and maximum principles are standard textbook tools.</p>

<h2>2   Sewing four unequal flows</h2>

<h3>2.1   A cap represents an interval</h3>

<p>Let L=L₀+L̄₀, X=log Δ(P|Q)=−D. Write j_I(a)=ρ_I¹ᐟ⁴ aρ_I¹ᐟ⁴ in standard L². We show that an interval cut carries precisely this vector, including its normalization. We use the two commuting positive-energy stress representations of a local CFT, with reflected coordinates for the second chirality. Apply the smooth annulus action to the two restrictions to the Virasoro nets (Henriques–Tener, Thm 7.4, preprint). The trace assumption concerns the joint generator L and does not imply finite multiplicities for either chiral generator alone. The less regular limits will be taken explicitly.</p>

<p>Map an interval I to the real diameter of the unit disk. For a local operator a supported strictly inside I, choose a smaller smooth disk on the upper side whose boundary agrees with the diameter near the support. Insert a on its vacuum and propagate to the unit circle through the intervening annulus. Divide by the scalar sending the empty insertion to Ω. Call this vector W_I(a). In a thin annulus the transport intertwines the two actions on any common boundary subarc. Indeed after aligning the parametrizations there, the remaining factors can be localized in the complement by the localized annulus lemma in each stress representation. They commute with the full algebra on the subarc by locality. Thus nested choices give the same W, and any two choices have a common smaller disk.</p>

<p>Reflect a second cap in the unit circle. Its diameter becomes the complementary interval, with the action conjugated by the geometric modular conjugation J_I. Factor the annulus between the small disks through the real circle. Projective scalars cancel against the empty value. The result, by the standard-form identity, is</p>

<p>⟨W_I(b),W_I(a)⟩=⟨Ω,a J_I b J_I Ω⟩=⟨j_I(b),j_I(a)⟩.</p>

<p>Interior test vectors span densely by local cyclicity and the dense range of the thick annulus, whose radial factor is exp(−ℓL). Thus these two realizations differ by a fixed unitary. It cancels on each contracted leg.</p>

<p>For the two disjoint caps A,C, the separating round annulus has length ℓ=2 acosh(1/√x) by mapping its two orthogonal boundary circles to concentric circles. Its operator is Hilbert–Schmidt since Tr exp(−2ℓL)&lt;∞. Cutting instead through the original circle pairs it with j_A(a)⊗j_C(b) to give ω(ab), with the second factor conjugated according to the Hilbert–Schmidt convention. The resulting tensor R_P satisfies</p>

<p>P¹ᐟ⁴ R_P P¹ᐟ⁴=MM*,    Tr R_P²=Tr exp(−2ℓL).</p>

<p>Testing on the algebraic product proves the first identity, while the empty amplitude in Möbius frames is one. Thus the cap tensor is exactly the Riesz tensor of §1.2. Write U=Y(1) and V=Y(0) for the L⁴ endpoints of §1.3, obtained by polar factorization in §1.2. Then M=P¹ᐟ⁴U=VQ¹ᐟ⁴, with UU*=R_P and the analogous formula on the exchanged side at 1−x.</p>

<h3>2.2   Holomorphic legs</h3>

<p>Use the isometric group α_t(Y)=PⁱᵗYQ⁻ⁱᵗ on L⁴. The spatial power law gives exp(X/4)(UQ¹ᐟ⁴)=P¹ᐟ⁴U=VQ¹ᐟ⁴. To pass from its bounded-operator form, approximate U by unQ¹ᐟ⁴ with un bounded, possible by faithfulness and Lᵖ duality. The input unQ¹ᐟ² and output P¹ᐟ⁴unQ¹ᐟ⁴ converge in L² by Hölder. Apply closedness of exp(X/4).</p>

<p>Convolve U,V on the orbit with the same Gaussian approximate identity. The entire smoothed elements satisfy α_{−i/4}(Un)=Vn by right multiplication with Q¹ᐟ⁴ and the Hilbert-space spectral theorem. Three lines on differences yields a continuous L⁴ family on the closed strip, holomorphic inside. For s=¼−r write</p>

<p>U(r)=α_{−is}(U),   P¹ᐟ⁴ U(r)=exp(sX)Ω,   0≤Re r≤¼.</p>

<p>This is Y(4r) of §1.3. In matrices U(r)=P⁻ʳ M Q^{r−¼}. Euler’s beta integral gives ∫ k(t)exp(itv)dt=(2 cosh(v/2))⁻¹ᐟ⁴, k(t)=|Γ(⅛+it)|²/[2πΓ(¼)]. Hence H=∫ k(t)U(⅛+it)dt, by multiplying on the right by Q¹ᐟ⁴ and using functional calculus in L². With rj=⅛+(−1)^{j+1}itj and U♯(r)=U(conj r)*,</p>

<p>F(r)=Tr[U(r₁)U♯(r₂)U(r₃)U♯(r₄)],    T=∫ℝ⁴ F(r) ∏j k(tj)dtj.</p>

<p>Absolute convergence follows from Hölder and ∫k=2⁻¹ᐟ⁴. The row U(r₁)U(r₂)* paired with the cap tests gives ⟨exp(s₂X)Ω,ab exp(s₁X)Ω⟩ for real parameters. This fixes the matrix elements the geometry must realize.</p>

<h3>2.3   The marked period</h3>

<p>Use endpoints 0,1,1/x,∞. For real tilts remove angular strips of widths θj=2πrj on A,C and π/2−θj on B,D from each face. Identify the interval coordinates log[(ζ−a)/(b−ζ)] up to the same fixed additive constant on both sides. The four right-angled faces form a periodic array with rows (1,2) and (4,3), joined within each row across B,D.</p>

<p>In a square −1≤u,v≤1 for each face, the conformal chart has differential proportional to du/aj+i dv/bj, where</p>

<p>aj=√(1−x)(1+u²)+cos θj(1−u²),   bj=√x(1+v²)+sin θj(1−v²).</p>

<p>For 0 &lt; θⱼ &lt; π/2 put R = 1/x and β = π/2 − θⱼ. The supporting circle of B has equation |ζ|² − (R+1) Re ζ + (R−1) cot β Im ζ + R = 0. Substitute ζ = t exp(−iβ) on the supporting line of D. This gives t² − 2R cos β · t + R = 0. Write</p>

<p>p± = exp(−iβ)[R cos β ± √(R² cos²β − R)].</p>

<p>For sin²θⱼ &gt; x the circle and line meet at two points on the positive ray. The D edge itself has t &lt; 0. For sin²θⱼ &lt; x the supports are disjoint and p± are their limiting points. Indeed in w = exp(iβ)ζ, if d and ρ are the circle’s center and radius, line reflection followed by circle reflection gives w ↦ d + ρ²/(w−conj d). Its fixed points satisfy the same quadratic. Both poles are below the real axis, since in the latter case √(R − R²cos²β) &lt; R sin β. At sin²θⱼ = x the supports are tangent and the roots coincide.</p>

<p>Use dW = dζ/[(ζ−p₊)(ζ−p₋)]. Fix the primitive at an interior point. The continuous log ratio log[(ζ−p₊)/(ζ−p₋)]/(p₊−p₋) then tends from either side to −1/(ζ−p₊) up to the same normalization. Put T₀ = exp(iθⱼ), H₀ = ζ/(1−ζ), J₀ = (ζ−1)/(R−ζ). Substitute directly on the two edges into dΩ = −RT₀ dW = T₀ dζ/[ζ(1−xζ)+T₀²(1−ζ)].</p>

<p>A    H₀ = T₀(1+u)/[√(1−x)(1−u)],    dΩ = T₀ dH₀/[(1−x)H₀²+(1+T₀²)H₀+T₀²] = du/aⱼ.</p>

<p>B    J₀ = i√x (1+v)/[T₀(1−v)],    dΩ = T₀ dJ₀/[x+(1−T₀²)J₀−T₀²J₀²] = i dv/bⱼ.</p>

<p>Then aⱼ Wᵤ = i exp(iβ)/R and bⱼ Wᵥ = −exp(iβ)/R = i aⱼ Wᵤ in all three cases. No division by the root separation occurs. The involution ι: ζ ↦ (ζ−R)/(ζ−1) pulls dW back to −dW, giving the opposite sides with reversed velocities. Indeed ι(ζ)−R=(R−1)H₀ and −1/ι(ζ)=J₀. The four arcs project into successive disjoint real intervals, giving a Jordan face. The differential dΩ is holomorphic and nonzero on its closure, with coefficient T₀/x in 1/ζ at infinity. Since aⱼ,bⱼ &gt; 0, the boundary maps once around a rectangle. The argument principle gives a bijection on the interior. The fixed real edge coordinates agree before angular displacement. Endpoint tilts are obtained by continuity of the strictly positive coefficients.</p>

<p>Set G=diag(aj/bj,bj/aj) on this array. Solve div(G∇h)=0 weakly with horizontal increment 1 and vertical increment 0, fixing the additive constant. The harmonic conjugate gives the imaginary period, with vanishing cross term by midline reflection. In coordinates du,dv the formula is</p>

<p>z=∫∇h·G∇h du dv,    τ=iz,    Z(z)=Tr exp[−2πz(L−c/12)].</p>

<p>The integral is bilinear. For Im θj≥0 the arguments of aj,bj lie between −Re θj and 0, and between 0 and π/2−Re θj respectively, with the outer endpoints excluded. For the opposite sign reflect these bounds. Thus Re G is positive uniformly on compact subsets of the open tube. Coercivity on periodic mean-zero functions gives holomorphy. Testing with the conjugate periodic correction shows Re z&gt;0. This constructs the marked period for four independent complex tilts.</p>

<h3>2.4   From a tilted disk to a row</h3>

<p>Here are the boundary estimates needed to use smooth annulus propagation. H² in this paragraph is the order-two Sobolev space on a circle. If a parametrized disk boundary d varies in H² near a smooth curve, its normalized Riemann map R=d∘h and boundary correspondence h vary continuously in H². Indeed radial extension in a smooth chart gives uniform quasisymmetry and a common Hölder exponent for h. On the boundary arg R′=arg(d′∘h)−θ−π/2 with d′ the tangential derivative. Boundedness of harmonic conjugation on smaller Hölder spaces and normalization at the center give compactness in C¹. Uniqueness identifies the limit. The chain rule and smooth density now give convergence of the argument in H¹, hence of log R′ in H¹ by harmonic conjugation and of h′ in H¹. The same argument on both edges of a periodic strip works for an annulus of converging positive modulus.</p>

<p>The implementers converge strongly up to a common phase. On a finite-energy level n the Virasoro bound and orthogonal output levels give ‖T(v)Πn‖≤C(1+n)‖v‖_{H^{3/2}}. For a smooth quotient near the identity take g_t=(id+t v)⁻¹. In the derivative of U(g_t) on a fixed finite-energy vector the generator on the right has field ġ_t/g_t′=−v∘g_t, uniformly small in H². Integrate in a lift with vanishing scalar velocity, then use density and the same argument for inverses. Positive-length radial factors consequently give Hilbert–Schmidt convergence.</p>

<p>Displace the logit of each arc by −2πis on A,C and +2πis on B,D, reflecting the antiholomorphic chart at the conjugate parameter. Near s=0 the resulting disk D(s) has a parametrization holomorphic into H². Adjacent first derivatives match since the initial and terminal dilation derivatives are reciprocal. Smooth in the boundary parameter and remove a fixed interior disk. Lift the smoothed holomorphic germ locally (Henriques–Tener, Prop. 5.11, arXiv:2410.05929, preprint). Smooth annulus propagation of its vacuum gives holomorphic rays. Uniformization and the preceding estimates yield locally uniform projective convergence. Divide by the vacuum component, which is nonzero near zero. For s imaginary the round disk has the alternating modular parametrization of §5. Its ray is exp(sX)Ω. Scalar boundary uniqueness, by reflection of the zero difference of normalized components, identifies the prepared vector for small positive s.</p>

<p>Glue D(s₁) and the reflected D(s₂) along their labels. The quarter sectors on A and C give the two fixed caps, leaving precisely the row of §2.3. To justify the cut put interior test insertions in small disks at A on the ket and C on the bra. Factoring through the original seam gives the row pairing in §2.2 divided by its empty value. Factoring through slightly contracted cap circles gives the two cap vectors in §2.1. Smoothing the original seam near the endpoints leaves the small disks fixed. Uniform quasiconformal extensions give compactness of the normalized weldings, uniqueness gives their limit, and analytic reflection on unchanged subarcs gives convergence there with all derivatives. For the last cap limit the boundaries are piecewise circular with matching first jets in the open seam charts. Equivalently the contraction composes with two radial cylinders of length tending to zero. Thus the cap vectors converge by Möbius continuity and the separating annulus converges in Hilbert–Schmidt norm. Equality on these total test sets identifies the normalized row.</p>

<h3>2.5   The scalar and the covers</h3>

<p>On the real open set just constructed, uniformize row ij as an annulus of length ℓᵢj with boundary maps h_in,h_out into the round cylinder. With 𝒰 the diffeomorphism implementers put</p>

<p>Aᵢj=𝒰(h_out)* exp(−ℓᵢjL) 𝒰(h_in),    Bᵢj=Aᵢj ⟨Ω,exp[(sᵢ+sj)X]Ω⟩/⟨Ω,AᵢjΩ⟩.</p>

<p>The denominator is nonzero near the round reference in Möbius frames. By the cap pairing, F=Tr B₁₂ B₄₃*. A transpose on a cap simply fixes which leg is conjugated. In particular there is no free normalization of an endpoint.</p>

<p>Reflect the torus in the horizontal midlines of the rows. The two fixed circles are straight in the flat chart. Cutting there gives two cylinders. Factor each at the intervening seam. We describe the lifts on smooth approximants, first for this cut and then in the exchanged chart of §2.6. Use a common flat angular origin on the straight circles, so each intervening radial reference has zero twist. On a shared seam take inverse lifts of the change of labels. If G(s+1)=G(s)+1 in turns, set Gᴿ(s)=−G(−s). Then (G∘H)ᴿ=Gᴿ∘Hᴿ, (G⁻¹)ᴿ=(Gᴿ)⁻¹ and (G+n)ᴿ=Gᴿ−n. The inverse labels cancel also between copies.</p>

<p>For a framing h(θ,t), 0 ≤ t ≤ 1, take hᴿ(θ,t) = conj h(−θ,t) on the conjugate annulus. This keeps the direction of propagation t fixed. For an adjoint reverse t, conjugate the scalar and then pair the framings. A loop θ ↦ θ+2πnt therefore becomes θ ↦ θ−2πnt. In either cut d, let Cᵈⱼ,₁ and Cᵈⱼ,₂ be the successive pieces of cylinder j of length ℓᵈⱼ, and R⁺(ℓ), R⁻(ℓ) its straight radial lifts. Define −nᵈⱼ as the winding of the marked point in the composed left framing relative to the straight path. With ℓ=ℓᵈⱼ and n=nᵈⱼ, the two representatives up to central scalars are</p>

<p>h⁺(θ,t) = exp[−ℓ(1−t)+iθ−2πi n t],    h⁻(θ,t) = conj h⁺(−θ,t) = exp[−ℓ(1−t)+iθ+2πi n t].</p>

<p>Framings of equal winding are homotopic. The two generators −(∂ₜh)/(∂θh) are iℓ+2πn and iℓ−2πn. Since ∂θ acts by iL₀ and iL̄₀ respectively, the state rotations have the opposite sign to the geometric windings (Henriques–Tener, arXiv:2410.05929, Lemma 4.18 and arXiv:2506.08684, Definition 2.3, (5.2), preprints). The products relative to the radial lifts are</p>

<p>Ĉᵈⱼ,₂⁺ Ĉᵈⱼ,₁⁺ = (exp(c ξᵈⱼ), nᵈⱼ) R⁺(ℓᵈⱼ),</p>

<p>Ĉᵈⱼ,₂⁻ Ĉᵈⱼ,₁⁻ = (exp(c ηᵈⱼ), −nᵈⱼ) R⁻(ℓᵈⱼ).</p>

<p>Here the two kernel entries are the scalar and the winding (Henriques–Tener, arXiv:2410.05929, Prop. 5.4 and arXiv:2506.08684, (2.5), Thms. 5.5, 7.4, preprints). On a joint weight space (h,h̄) the winding factors in the two cuts, with nᵈ = nᵈ₁ + nᵈ₂, are</p>

<p>rows (12,43)       exp(2πi nʳ h) exp(−2πi nʳ h̄) = 1,</p>

<p>columns (14,23)   exp(2πi nᵛ h) exp(−2πi nᵛ h̄) = 1.</p>

<p>For the local bosonic net, the spatial rotation (r₂π,r₋₂π) acts as the identity (Kawahigashi–Longo, Prop. 2.1). Thus exp[2πi(L₀−L̄₀)] = 1, so h−h̄ is integral. No equality between the two integers nʳ and nᵛ is required. For m cells the windings multiply by m. Each cylinder contributes exp[c(ξᵈⱼ+ηᵈⱼ)] exp(−ℓᵈⱼL) before the empty-entry normalizations.</p>

<p>Start the trace at a straight midline by Tr[(AB)ᵐ]=Tr[(BA)ᵐ] for the two thick factors. Write zʳ = z, zᵛ = 1/z in the respective real charts. If αᵈ multiplies exp(−2πzᵈL) for one cell including normalizations, the scalar multiplying Z(zᵈ) is βᵈ = αᵈ exp(−2πzᵈc/12). The m-cell trace is (βᵈ)ᵐ Z(mzᵈ). For H² limits the two normalized thick factors converge in Hilbert–Schmidt norm and their product in trace norm. Each fixed power then converges in trace norm by telescoping. On each real germ recover βᵈ as the limit of the one-cell trace divided by Z(zᵈ) at the approximating modulus. The denominator is positive. This avoids taking a limit of the lift phases. At a fourfold junction the face transitions are Möbius. Each logit identification preserves the linear scale at the endpoint in the original circle charts, and four right angles give total angle 2π. Thus projective monodromy has derivative one. If it is parabolic, in a coordinate ξ vanishing at the vertex its action is translation by κ in 1/ξ. The single-valued local parameter t defined sectorwise by 1/ξ=1/t+(κ/2πi)log t has ξ=t+O(t² log t). Indeed the local inverse follows by contraction near t=ξ, and adjacent branches agree by translation. The angles give winding one. The resulting seams have matching first jets and at worst logarithmic second derivatives, which are in L². The identity case has κ=0. This justifies smoothing in the flat cylinder as well.</p>

<p>Here is a prescription for the anomaly independent of the spectrum of the theory being tested. Evaluate the B operators in the tensor of the two vacuum Virasoro modules of chiral charge ½, taking X to be the negative alternating stress generator with mean −(1/6)log[x/(1−x)] as in §5. Define</p>

<p>E(r)=log{Tr_vac(B₁₂ B₄₃*) / Tr_vac exp[−2πz(L−1/24)]}.</p>

<p>E(r) here denotes the sewing anomaly, distinct from the entropy residual E. On this real germ the paired vacuum trace is a positive normalization times the squared modulus of the chiral trace, since the reflected chiral action is complex conjugate in the real Virasoro vacuum basis. It is nonzero near the round reference. The denominator is positive. The scalar for charge c is exp[2cE(r)]. After cancellation of the paired windings the scalar part acts identically on all sectors of the given charge. The two empty entries depend only on the vacuum module. On tensoring, the diagonal cyclic vacuum module has the sum of the charges, so the scalar multiplies, including the vacuum energy shift. The log is locally bounded in charge. On any bounded range, add a complementary charge ≥1 to reach a fixed integer charge. Centered exponential moments in the small germ are bounded by the integer-charge moments by factorization and Jensen. The smooth vacuum energy bound used in §2.4 is uniform on bounded charge ranges, so the empty denominators stay away from zero in a common neighborhood. This bounds both signs by additivity. Local boundedness gives linearity on charges ≥1 by extension by differences, and integer multiplication fixes every smaller allowed charge.</p>

<p>Realign the L²(A)⊗L²(C) row tensors of §2.2 into Hilbert–Schmidt operators from the conjugate second factor to the first. Contract the first with the adjoint of the opposite row, denoting the product by R. Cyclic contraction m times repeats the vertical period, since boundary labels repeat unchanged. Local lifts and the scalar repeat m times. This proves the longitudinal identity on its real germ.</p>

<p>Tr Rᵐ = exp[2mc E(r)] Z(mz).</p>

<p>The transverse transfer Rᵛ is constructed at the exchanged end in §2.6.</p>

<h3>2.6   Continuation of the four independent parameters</h3>

<p>In the tube 0&lt;Re rj&lt;¼ the row traces are jointly holomorphic by §2.2, with the opposite row evaluated at conjugate arguments before taking its adjoint. Let cn=1−6/[n(n+1)], n≥3. For the diagonal unitary minimal theories form meromorphic quotients Dn=Fn/Zn(z). At n=3 the quotient on the germ is exp E. If 2cn=pn/qn in lowest terms, tensor multiplication and the identity theorem give Dn^{qn}=D₃^{pn}. Hence every divisor order of D₃ is a multiple of every qn. These denominators are unbounded. All orders vanish, making D₃ a holomorphic unit also across common zeros, by local factorization and removability in codimension at least two. The tube is convex, so take the unique logarithm fixed by the real germ. First continue Tr Rᵐ = exp[2mc E(r)] Z(mz) for each m throughout the tube. In particular the m = 1 identity now holds at the exchanged end, for all rⱼ positive and small. There cycle (A,B,C,D) to (B,C,D,A) and put</p>

<p>r′ = (¼−r₁, ¼−r₄, ¼−r₃, ¼−r₂),     x′ = 1−x.</p>

<p>The opposite action exchanges P and Q, reversing products. The new leg order is BD | CA. Let J reorder the conjugate input CA to AC. For any leg at r the identities are</p>

<p>U′(¼−r) = U(r)ᵗ J,     U′♯(¼−r) = J* U♯(r)ᵗ.</p>

<p>In matrices this transposes P⁻ʳ M Q^{r−¼}. In standard form use the trace-preserving linear opposite map on the core and its isometric L⁴ extension. Write a=¼, P′=Qᵗ and Ω′=ΩᵗJ. The exchanged X′ acts as −X under this map. By §2.2, exp(aX)(U(a)Qᵃ)=Ω. Hence Ω belongs to the domain of exp(−aX) and the smoothed orbit gives U(r)Qᵃ=exp[(a−r)X](U(a)Qᵃ)=exp(−rX)Ω. Thus</p>

<p>(P′)ᵃ U(r)ᵗJ = (U(r)Qᵃ)ᵗJ = exp(rX′)Ω′ = (P′)ᵃ U′(a−r).</p>

<p>Faithfulness cancels (P′)ᵃ. Taking the adjoint at the conjugate argument gives the ♯ formula. The two J factors cancel within each row. The rows (1,4) and (2,3) are the old columns. With Uⱼ=U(rⱼ) their tensors on B,D and their realigned product are</p>

<p>C₁=(U(conj r₄)* U₁)ᵗ,    C₂=(U₃* U(conj r₂))ᵗ,    Rᵛ=mat(C₁)mat(C₂)*.</p>

<p>Thus C₁ and mat(C₂)* are holomorphic. Realignment preserves the Hilbert–Schmidt pairing, so at one cell</p>

<p>Tr Rᵛ = Tr(C₁C₂*) = Tr[(U₂♯ U₃ U₄♯ U₁)ᵗ] = Tr[U₁ U₂♯ U₃ U₄♯] = F(r).</p>

<p>To match the marking, write R₀=1/x, R′=1/(1−x) and g(ζ)=R′(ζ−1)/ζ. This maps (1,R₀,∞,0) to (0,1,R′,∞). For the edge ratios in §2.3, H₀′∘g=R₀J₀ and J₀′∘g∘ι=(1−x)H₀. These equalities fix the origins as well as the edge derivatives. With origin at face 1, (u′,v′) = (v,−u) exchanges a and b. The oriented periods (1,iz) become (iz,−1), so the new period ratio is i/z. Apply the exchanged longitudinal construction on this real germ. At one cell the preceding trace equality gives</p>

<p>βᵛ Z(1/z) = exp[2c E(r)] Z(z).</p>

<p>By inversion and strict positivity, βᵛ = exp[2c E(r)]. The repeated lift product in §2.5 already gives Tr (Rᵛ)ᵐ = (βᵛ)ᵐ Z(m/z) on this germ. Substitute the scalar and continue Tr (Rᵛ)ᵐ = exp[2mc E(r)] Z(m/z) for each m from this real box to the full tube by holomorphic uniqueness in the four variables successively. This uses no division at complex zeros. In particular,</p>

<p>T=∫ℝ⁴ exp[2cE(r)] Z(z(r)) ∏j k(tj)dtj.</p>

<p>This constructs both functions of all four unequal flows. Only the common real displacement will require an elementary derivative.</p>

<h3>Sources for §2</h3>

<p>Brunetti–Guido–Longo, Theorems 2.3 and 2.5 (peer reviewed, CMP 1993), give geometric interval modular action and reflection. Buchholz–D’Antoni–Longo, Proposition 3.1 (peer reviewed, CMP 2007), gives the nested-interval radial operator. The standard-form pairing, polar decomposition, noncommutative Hölder and density use the results in §1. Hiai, Proposition 12.6 (EMS monograph, separate peer review unverified), gives the bounded-input power law.</p>

<p>Henriques–Tener, (2.5), Theorems 5.5, 6.4 and 7.4, give the lift kernel, smooth composition, holomorphic propagation and action in stress representations. Their Lemma 4.18 and Props. 5.4 and 5.11 (arXiv:2410.05929, preprint, review unverified) give the framing components, central extension and local holomorphic lifts. Their annulus lemmas 4.15, 4.18 and 4.19 give dense range, vacuum transport and common-arc equivariance. We rely on the preprint versions of these three manuscripts. The energy estimate is Goodman–Wallach, Proposition 2.1 (peer reviewed, JFA 1985). Kawahigashi–Longo (peer reviewed, CMP 2004), Proposition 2.1, gives the spatial rotation identity. Theorem 5.5 and Table 1 supply the complete minimal theories.</p>

<p>The remaining analytic tools are classical textbook results. These are the beta integral, spectral theorem, three lines, Lax–Milgram, conformal uniformization, quasiconformal compactness and removability for smooth or C¹ seams, harmonic conjugation on Hölder and Sobolev spaces, Kellogg–Warschawski boundary regularity, and the holomorphic identity, factorization and removable singularity theorems. No individual journal status is asserted for these textbook facts.</p>

<h2>3   From light states to the entire spectrum</h2>

<h3>3.1   The self-dual derivative</h3>

<p>In §3 only, E denotes the shifted energy Δ−c/12. Set R=√(c/12), a=2πR² and b²=3E/c. Sums over states include descendants and multiplicity. In this section P(c) denotes a polynomial upper bound that may increase between lines. The spectral premise on page one implies log count ≤2πΔ+O(log c) in light unit bins, by asinh(sin v)≤v. We use it first to control the tails, then in its sharp form to count states just above E=0.</p>

<p>Z(y)=Z(1/y)   ⇒   Σ_{E&gt;0} E exp(−2πE) = Σ_{E&lt;0} |E| exp(−2πE) ≤ P(c) exp(a).</p>

<p>Termwise differentiation at 1 follows from convergence at ½. The estimate controls the trace for E≥1. For 0&lt;E&lt;1 the operator L₋₁+L̄₋₁ shifts energy by one and is injective since the squared norm of its action exceeds the adjoint’s by 2Δ on a unit eigenvector. Hence this band costs at most exp(2π) times the trace on 1&lt;E&lt;2. The light bound includes E=0. Positivity of the unshifted spectrum now gives</p>

<p>Z(y) ≤ P(c) exp[a max(y,1/y)],     N(u)=#{E≤u} ≤ P(c) exp(4πR√u)    (u≥R²).</p>

<p>Indeed use y≥1 first, invert for y≤1 and take y=R/√u for the count. This is a consequence of the light bound, with no asymptotic assertion about heavy states.</p>

<h3>3.2   A strip potential</h3>

<p>Put λ=4π/3, b₀=asinh(1)/π. In |Im b|&lt;½ cut along the real rays |b|≥b₀, define the even primitive W by</p>

<p>W′(b)=λV(b),   V(b)=asin(sinh πb)/π,   W(0)=(2/3)∫₀¹ asinh(sin(πs/2)) ds.</p>

<p>Take principal values from zero and set A=Re W, continuous across the cuts. The goal is a unit-bin bound P(c) exp[cA(b)] at real b≥0. On the light segment cA(iα/2) is the exponent in the hypothesis. On the rays A(b)=2π|b|/3. The interpolation between zero and contact is the integral of λV.</p>

<p>For completeness, the Green representation underlying the estimate is</p>

<p>A(b)=−∫_{b₀}^∞ ρ(s) log|T_s(b)| ds,    ρ(s)=4 acosh(sinh πs)/(3π),    T_s(b)=(cosh πb−cosh πs)/(cosh πb+cosh πs).</p>

<p>Indeed A vanishes on the two horizontal edges by integration on the imaginary axis and Re V=0 there. On the upper bank of the positive cut V=½+i acosh(sinh πb)/π, so its normal derivative gives the distributional Laplacian of A equal to −2πρ on each reflected ray. This coincides with the right side by the simple zeros at ±s. The difference is harmonic with zero edge data and at most linear growth, hence zero by the maximum principle on rectangles with exponentially growing harmonic barriers. The growth of the integral follows by factoring T_s into tanh[π(b±s)/2] and integrating the logarithmic singularities and exponential tails. Finally V(x+iy)=½−y+ix+o(1) uniformly for 0≤y≤½ as x→∞ on the upper side. Integrating vertically fixes the zero intercept on the rays.</p>

<h3>3.3   A positive analytic approximation</h3>

<p>Partition [b₀,∞) into consecutive intervals of mass 2 for cρ(s)ds. For their ordinary midpoints s and lengths ℓ take</p>

<p>B(b)=∏ T_{s+iℓ/16}(b) T_{s−iℓ/16}(b).</p>

<p>The square-root onset gives max ℓ=O(c⁻²ᐟ³). There are O(c(1+s)) cells per unit length. The product converges locally uniformly by exponential decay of each factor minus one and is analytic past the closed strip for sufficiently large c. It is even and strictly positive on the real axis. For X=|Re b|,</p>

<p>log|B(b)| ≤ −cA(b)+O(log[c(2+X)]),   with the reverse estimate on the real axis.</p>

<p>Here are the error bounds. For each tanh factor reflect the cells as needed and truncate the log modulus below at log δ, δ=1/[1000c(2+X)]. Its variation along each ray is O(log(1/δ)) by monotonicity on either side of Re b. Replacing the clipped integral by the midpoint rule costs at most twice that variation. Truncating the integral costs O(c(2+X)δ) by integration over |s−Re b|=O(δ). To move the zeros, at distance d=|s−Re b|&lt;ℓ/4 there is at most one cell per ray. Its pair contributes at most O(1), and on the real axis at least −O(log(1/δ)) because ℓ≳δ there. For ℓ/4≤d≤1 clipping is inactive and the logarithmic derivative costs O(ℓ/d). Sum by comparison with the integral of 1/(δ+|s−Re b|) over these cells. Beyond distance one the error O(ℓ exp(−πd)) is summable uniformly. This proves the estimates through contact.</p>

<h3>3.4   A crossing identity with the original state multiplicities</h3>

<p>Fix K large independently of c. Define J(b)=b²−b⁴/100 and h(cb²/3)=B(b) exp[K log c · J(b)]. Evenness makes the following expressions single valued.</p>

<p>g(E)=∫₀^∞ [h(E+u)−h(u) cos(4π√(Eu))] du/√u,      Σ_states g(E)=0.</p>

<p>For negative E read the cosine as a hyperbolic cosine. For h(u)=exp(−2πyu) the integral equals (2y)⁻¹ᐟ²[exp(−2πyE)−exp(−2πE/y)]. Thus the identity holds by inversion. To extend it, set f(t)=h(t²), which is analytic and rapidly decreasing on |Im t|≤R+ε for some ε&gt;0 at fixed c. The second term is f̂(2√E), with Fourier convention exp(−2πikt). The quartic gives faster than exponential decay along horizontal lines.</p>

<p>Differentiate the Gaussian identity in y for all even polynomial multiples, then sum the cosine series to obtain the identity for exp(−s t²)cos(2πkt), s&gt;0. The first sum is dominated on compact complex k sets by the Gaussian. The transforms on the other side are shifted Gaussians with a common Gaussian majorant there. Integrate with f̂(k) on the real k axis. The negative energies cost at most a constant times exp(2πR|k|) on the first side. The sum of the shifted Gaussians costs O_{c,s}((1+|k|)exp(2πR|k|)) by §3.1 at frequency 2√E. Both are integrable against |f̂| by shifting within the enlarged strip. This proves crossing for f(t)exp(−st²). Let s↓0. Gaussian convolution preserves a uniform Fourier bound by a constant times exp[−2π(R+ε/2)|k|], giving dominated convergence on both sides.</p>

<h3>3.5   Sign near zero</h3>

<p>Write g=g₁−g₂ in the order of the integral. We prove g(E)≥0 on 0≤E≤c(.55)²/3 and g(E)≥P(c)⁻¹ exp[−cA(b)] there for E≥1. The zero at E=0 requires a quantitative sign argument.</p>

<p>On a fixed disk about zero inside the gap log B=−cW+D₁ with D₁ even and real on the diameter. Its real part is bounded above by O(log c) and bounded below at the center by −O(log c), by §3.3. Borel–Carathéodory and Cauchy bound D₁ and each fixed derivative by O(log c) on a smaller disk. Put η=3[K log c+D₁″(0)/2]/c, positive of order log c/c for K sufficiently large. Since W″(0)=λ, for |u|≤2 log²c,</p>

<p>h(u)/h(0)=exp(−2πu)[1+ηu+R₁(u)],    |R₁(u)|≤const |u|²/c.</p>

<p>Indeed the log remainder after the linear term is O(|u|²/c), and η²=O(1/c). Cauchy on unit circles gives |R₁′(u)|≤const (1+u)²/c on 0≤u≤log²c. The omitted tails are smaller than every inverse power of c by §3.3 and the increasing A, which grows quadratically above its minimum near zero and linearly at infinity. For g₁ change variables to v=u+E in the tail and differentiate its weight, with the cutoff fixed in v. For g₂ use |∂_E cos(4π√(Eu))|≤8π²u. Differentiating the Gaussian calculation of §3.4 and using g(0)=0 gives, for fixed L,</p>

<p>g(E)/h(0)=√2 η E exp(−2πE)+O_L(E/c)     (0≤E≤L).</p>

<p>To cover L≤E and 0≤b≤δ₀ for a small fixed δ₀, integrate g₁ over u≤log²c. Taylor expansion in b², using V(b)=b+O(b³), bounds the log error from the Gaussian weight by O(b²u+u²/c+K u log c/c). Thus</p>

<p>g₁≥h(E)[1−O(b²+K log c/c)]/√2.</p>

<p>In g₂ write the integral as √(c/3)∫ℝ h(cv²/3) exp(icλbv)dv and move to v=t+iV(b). The identity W(iV)+λbV=W(b) follows by differentiation since V(iV(b))=ib. Near t=0 the increase of Re W from the saddle is at least (λ/2−O(b²))t² by evenness and the positive quartic coefficient at zero. The real parts of D₁ and K log c · J change by O(K log c · t²). Outside this neighborhood Re W increases horizontally, with positive limiting slope uniformly at these small heights. Together with §3.3 this gives an exponentially small far integral. Since J(iV)−J(b)=−2b²+O(b⁴), increasing K once to dominate the O(b² log c) difference of D₁ gives</p>

<p>|g₂|≤h(E) exp[−K b² log c+O(b²+K log c/c)]/√2.</p>

<p>The prefactor follows from √(c/3)√(2π/(cλ))=1/√2. For L large enough the difference is at least a fixed positive multiple of h(E) min(1,b² log c), since cb²=3E. Together the two ranges give the asserted sign.</p>

<h3>3.6   The contact point and the tail</h3>

<p>For δ₀≤b≤.55 the integral over 0≤u≤1 gives g₁≥c⁻ᴹ exp[−cA(b)+K log c · J(b)] by §3.3 and Lipschitz continuity of A. M is independent of fixed K for large c. In g₂ move to height y=V(b) for b≤b₀ and y=½ thereafter. Throughout that line,</p>

<p>A(t+iy)+λby ≥ A(b).</p>

<p>For y&lt;½ the minimum is at t=0 by Re V(t+iy)&gt;0 for t&gt;0, with equality there by the saddle identity. On the top edge equality holds everywhere. The factor involving J supplies the needed strict gain.</p>

<p>When y≤.4 keep |t|≤δ₀/3. There Re J(t+iy)−J(b)≤−δ₀²/2, and the rest has a fixed exponential margin. When .4≤y≤.5 keep |t|≤√(b²+.10). Substitution in the quartic gives Re J−J(b)&lt;−.05. Turn each end vertically down by the same sufficiently small fixed distance. At y=½ the downward derivative of A(t+iy)+λby is λ[asinh(cosh πt)/π−b]&gt;0 at the turn, uniformly by compactness. Near ½ it stays positive. On the remaining compact heights the strict horizontal gain at the turn persists for small downward motion. The loss in J stays at least .04 there. On the lower rays A increases horizontally with positive limiting slope and the quartic controls infinity. Thus |g₂| has upper bound c^{M′−K min(.04,δ₀²/2)} times the exponential in the estimate for g₁. The power M′ can be taken independent of K by using the fixed exponential margin outside the retained pieces. Choose K large, then L large. This proves the sign and lower bound through .55.</p>

<p>For b&gt;.55, g₁ is positive. Move the Fourier line to ½+1/c. Each conjugate pair has modulus one at ½. Its log modulus has vertical derivative bounded near this edge by a constant times exp(−π||t|−s|), by the tanh factorization. Counting cells gives O(c(1+|t|)) for the sum. The extra shift costs exp O(1+|t|), integrable with the quartic for polynomial cost. Hence</p>

<p>max(0,−g(E)) ≤ P(c) exp[−2πcb/3−λb].</p>

<p>The counting bound of §3.1 applies since .55&gt;½. Its exponential cancels the first exponent. Summing the remaining exp(−λb) over unit bins costs O(c) since E=cb²/3. This is where uniform control out to infinite energy enters.</p>

<h3>3.7   Summing the light side</h3>

<p>For E=−cα²/12 the g₁ integral costs at most P(c) exp[−cA(iα/2)], by monotonicity along the imaginary and real segments. In g₂ the cosine becomes cosh. The largest exponent divided by c is</p>

<p>sup_{v≥0} [λαv/2−A(v)] = −A(iα/2).</p>

<p>The stationary point solves V(v)=α/2. The values agree at α=0 and the derivatives agree throughout by inversion of V. At α=1 the entire linear tail has the same exponent, with polynomial integral cost by quartic damping. The light hypothesis bounds the sum of these terms by a polynomial because the exponent varies by O(1) in each unit bin.</p>

<p>Crossing now bounds the positive middle sum polynomially. Apply the pointwise lower bound for E≥1 and inject 0&lt;E&lt;1 into 1&lt;E&lt;2 as before. Beyond .55 use §3.1. Since cA(√(3E/c)) has bounded derivative in E, including at zero and contact, the result for every unit bin is</p>

<p>log count ≤ cA(b)+O(log c),   b²=3(Δ−c/12)/c.</p>

<p>The linear part is precisely the Cardy upper exponent. The polynomial error, including the part below contact, has been derived from the light hypothesis.</p>

<h3>Sources for §3</h3>

<p>The spinless modular bootstrap at large central charge, §§6–7 (Hexagon preprint, no peer review verified), supplies the strip potential and the idea of discretizing its zeros. §§3.2–3.3 prove the versions used here. No primary gap theorem from that source is used. The Virasoro commutator and S inversion are part of the stated CFT framework. The maximum principle, Cauchy estimates, Borel–Carathéodory, Gaussian Fourier inversion, contour deformation and dominated convergence are standard textbook results, with no separate publication status claimed.</p>

<h2>4   Bounding the four-flow integral</h2>

<h3>4.1   Two reflections</h3>

<p>Put a=πc/6, ℰ=−12E(r)/π, e=Re ℰ and y=Re z. For this section the four rj have common real part r and arbitrary imaginary parts. Write (e₀,z₀) for the values with those parts set to zero. We prove</p>

<p>e≥e₀,      e−y≥e₀−z₀,      e−1/y≥e₀−1/z₀.</p>

<p>Let R=UV* be the product of the realigned rows of §2.5, with the complex conjugations of §2.6. Denote the data of UU* and VV* by (eᵢ,zᵢ), i=1,2. Reflection conjugates the parameters and interchanges the two rows. Hence zᵢ is real by Schwarz reflection and positive by §2.3. The unreflected R need not be normal.</p>

<p>The Fredholm expansion log det(1−λR)=−Σ_{m≥1}λᵐ Tr Rᵐ/m near zero and the cover formulas determine the nonzero eigenvalues with multiplicities. They are exp[−aℰ−2πz(Δj−c/12)], ordered by increasing Δj in decreasing modulus. Apply the exterior power inequality</p>

<p>∏_{j≤n}|λj(R)| ≤ ‖∧ⁿR‖ ≤ ∏_{j≤n}sj(U)sj(V).</p>

<p>At n=1 the vacuum gives e−y≥avgᵢ(eᵢ−zᵢ). Divide the log inequality by Σ_{j≤n}Δj and let n grow. Since the levels tend to infinity, y≥avgᵢ zᵢ. Adding gives e≥avgᵢ eᵢ.</p>

<p>Reflect each doubled row across its columns. The twice-reflected arrays alternate r+it and r−it around the four faces. Their cover spectra equal the unboosted spectra. In fact the paired operator U(r+it)U(r+it)* of §2.2 is the unboosted pair conjugated by P⁻ⁱᵗ. On the two factors of the split L² space these are independent modular unitaries, preserving all realigned singular values. Exchanging sides gives the identical argument with Q. Applying the same two inequalities in the transverse marking yields 1/zᵢ≥1/z₀ and eᵢ−1/zᵢ≥e₀−1/z₀. Therefore zᵢ≤z₀ and eᵢ≥e₀. Finally avgᵢ(1/zᵢ)≥1/avgᵢ zᵢ≥1/y. This proves all three assertions, including the stronger reciprocal of the real part.</p>

<h3>4.2   Absolute normalization on the real diagonal</h3>

<p>Put θ=2πr, w=½ log[x/(1−x)], d²=x−sin²θ, k=asinh(d/√(1−x)), φ=asin(d/√x). Continue both angles together onto the positive imaginary axis when d²&lt;0. The rectangle integrals in §2.3 give z₀=φ/k with the removable value at d=0. Dropping the subscript just in this calculation, we need</p>

<p>∂θ e=(4/π²)(k coth k−φ cot φ−2w),     e(0)=2 atanh(√x)/π.</p>

<p>Both endpoints follow from §2.1. For the derivative, first work in the real disk germ of §2.4. In the flat cylinder of period one write A_cyl=𝒰(h_top)* exp[−πz(L−c/12)]𝒰(h_bottom), a_cap=⟨Ω,A_cyl Ω⟩ and M₀=⟨Ω,exp(2sX)Ω⟩. At equal tilts the unitaries cancel in the trace with the adjoint. Thus E=(log M₀−log|a_cap|)/c.</p>

<p>Let W be the flat chart on the row, R the uniformizer of D(s) extended to its double and S(R,ζ) its Schwarzian in a face coordinate ζ. For an oriented interval I=(a,b) put f_I=(ζ−a)(b−ζ)/(b−a) in a finite chart. Put ε_I=1 on A,C and −1 on B,D. At fixed seam label the displacement per unit θ is V(W)=∂θW|ζ+i ε_I f_I W′. The normalized chiral stress on the capped cylinder is c S(R,W)/12. Indeed on a smooth welding the stress transformation across the cap gives a projective connection. Subtracting that Schwarzian gives a holomorphic quadratic differential on the sphere and hence zero.</p>

<p>Differentiating the two boundary implementers and cylinder height, with the row boundary positively oriented, gives</p>

<p>∂θ log|a_cap|=−Re ∮ V(W) c S(R,W) dW/(12πi).</p>

<p>The real tangential parts insert the two Virasoro generators. For a top displacement iℓ′/(2π) the reversed orientation pairs with the zero mode −4π²(L₀−c/24), giving the derivative of exp[−ℓ(L−c/12)] after both chiralities. This fixes the sign and factor. Split into two faces. On B,D the velocities are tangential and identical on the two sides, so these artificial sides cancel. The holomorphic term ∂θW|ζ integrates to zero on the entire boundary of each face. By the Schwarzian chain rule and doubling,</p>

<p>∂θ log|a_cap|=−c Re Σ_I ε_I ∫_I f_I [S(R,ζ)−S(W,ζ)]dζ/(6π).</p>

<p>Push the R part of the A,C integrals through the empty quarter caps to the boundary of D(s). Here exactly the same sphere occurs in the expectation of X in exp(sX)Ω. Since d(2s)/dθ=−1/π, X=−D and ⟨D⟩=m, the vacuum stress transformation gives</p>

<p>∂θ log M₀=m/π−c Re Σ_I ε_I ∫_I f_I S(R,ζ)dζ/(6π).</p>

<p>Subtract. Only the flat-chart term remains. In the translated edge logit v, W_v is proportional to (√(1−x)cosh v+cos θ)⁻¹ on A,C. Thus ∫ f_I S(W,ζ)dζ=(d²/2)∫ℝ dv/(√(1−x)cosh v+cos θ)²=k coth k−1 by substituting tanh(v/2). The exchanged integral is φ cot φ−1. Using m=2cw/3 yields the stated derivative. Real analyticity from §2.6 extends it throughout the real diagonal.</p>

<h3>4.3   The seam limit in the derivative</h3>

<p>For equal real tilts the cap parametrizations and their θ derivatives are piecewise analytic with matching first spatial derivatives by §2.3 and reflection at a right angle. The joining parameters are fixed. Smooth by convolution in C¹ of θ with values in H². The spatial velocities ∂θh∘h⁻¹ occur adjacent to the cylinder. The level estimate in §2.4 summed against the positive-length cylinder gives convergence of differentiated overlaps. Lift phases disappear from log modulus. For a stress insertion first stay on an interior circle. The normalized sphere maps converge there, by quasiconformal extension of the small boundary changes in a fixed collar. Interior Schwarzians converge, and taking the edge values by Fourier damping gives the distributional stress pairing, by the same level estimate.</p>

<p>Before splitting the contour displace the horizontal edges inward by distance ε. Continue the fixed-coordinate derivative analytically around each truncated face, including the shortened vertical sides, and cancel its integral there. The two analytic extensions of the horizontal and vertical velocities have matching constant term at a vertex since f_I vanishes. At distance t from it, S(R,ζ)=O(t^{β−2}) for any 0&lt;β&lt;1. In fact the initial disk boundary is piecewise circular and C¹,¹. Its uniformizer is C¹,β with nonzero derivative, and reflection across each open arc allows Cauchy estimates at radius comparable to t. The use of the edge value instead of the inward velocity therefore costs O(ε^β) in the integral. The remaining endpoint circles carry f_I=O(t), so their contributions also vanish. This argument cancels the closed-face term before taking any absolute corner integral.</p>

<p>For the disk expectation take smooth weldings tending to h in H². For smooth real v bounded in H¹ choose B&gt;1+sup|v| uniformly and straighten B±v by a coordinate with derivative proportional to (B±v)⁻¹. Positivity of L₀ and the Schwarzian formula give ±T(v)≤BL₀+O(1) as forms, since the scalar is bounded by a constant times 1+∫|v′|²/(B±v). Transforming the rotation generator gives uniform boundedness of the implementers on the form domain. For g=h_m⁻¹h_n→id the vacuum Schwarzian gives ⟨𝒰(g)Ω,L₀𝒰(g)Ω⟩→0. Factoring out 𝒰(h_m) and using phase-aligned norm convergence proves form-norm convergence of the welded vacua. Thus the sphere term in both derivatives is the same boundary value.</p>

<h3>4.4   The square controls all cross-ratios</h3>

<p>Continue to use unboosted e,z in this paragraph. The full differential is</p>

<p>de=−(4k²/π²) dz−(8w/π²) dθ.</p>

<p>Indeed k_θ=−cot φ, φ_θ=−coth k, k_w=x coth k and φ_w=(1−x)cot φ. The θ component is §4.2. The w derivative of k coth k−φ cot φ−2w is −1−x(1−x)(k coth k−φ cot φ)/d², also the θ derivative of xφ coth k−(1−x)k cot φ. The integration constant is fixed at θ=0. All removable quotients use their continuous limits. The rectangle integrals give z_w&lt;0 and z_θ&lt;0. Thus at fixed z the derivative of e in w is (8w/π²)z_w/z_θ. Its minimum is at x=½ whenever that period is attainable.</p>

<p>Put D_s=12Δ/c−1=4b², retaining imaginary b on the light segment. On the square maximize e+D_s z for −1≤D_s≤4b₀². Since k² increases with z, the maximum occurs at k²=π²D_s/4. Its value is 6A(b)/π with A from §3.2. Indeed both vanish at D_s=−1 and their derivatives in D_s are z=V(b)/b by continuation through zero. For positive D_s at this optimum D_s z²=4φ²/π²≤1.</p>

<p>Exchange the two channels to make x≤½, which leaves T unchanged. The attainable interval has endpoints</p>

<p>z_min=2 acosh(1/√x)/π,    z_max=π/[2 acosh(1/√(1−x))].</p>

<p>Both endpoints move right as x decreases. Keep the square period when attainable, since then the fixed-period path stays in range and the cost e+D_s z can only increase. If the period is lost below z_min use the direct endpoint e=z_min. On the square e≤z because de/dz≤1 starting from the direct endpoint. Thus (1+D_s)z_min covers the lost value. If z_min≥1 the monotone multiplier (p/(p+q))¹ᐟ⁴ of §1 applied to U(¼) already gives T≤4 exp(−a z_min)Z(z_min)≤P(c) by §3.1. Otherwise x ranges over a compact interval and the replacement has D_s z_min²≤1 for positive D_s.</p>

<h3>4.5   A contour for each finite bin and one for the tail</h3>

<p>Restore e₀,z₀ for the chosen unboosted point and e,y for the four imaginary displacements. A level contributes modulus exp[−a(e+D_s y)]. For −1≤D_s≤0 use the first two inequalities of §4.1 by interpolation. For 0≤D_s≤4b₀² use e≥e₀ if y≥z₀. Otherwise use e−1/y≥e₀−1/z₀ and 1/y−1/z₀≥D_s(z₀−y) by D_s z₀²≤1. Hence</p>

<p>a(e+D_s y) ≥ a(e₀+D_s z₀) ≥ cA(b).</p>

<p>Choose one displacement at the lower edge of each unit bin, splitting at the threshold and contact. The cost increases with the energy inside a bin because y&gt;0. The bound of §3.7 cancels this exponent up to a polynomial and there are O(c) such bins.</p>

<p>For D_s≥4b₀² retain the holomorphic tail trace as a single term and use the crossed endpoint e₀=1/z_max. For 1≤y≤z_max the linear part of §3.7 bounds the absolute tail by P(c) exp(a/y), by summing the Gaussian from</p>

<p>4b−4yb²=1/y−4y(b−1/(2y))².</p>

<p>The sum over unit energy bins costs only a polynomial by E=cb²/3. For 0&lt;y&lt;1 apply §3.1 to the entire positive trace. For y&gt;z_max bound the positive tail by its value at z_max. The reciprocal inequality of §4.1 in the first two ranges and e≥e₀ in the third cancel these bounds.</p>

<p>To justify the displacement, change all rj by the same complex increment, translating the four kernel arguments by the corresponding alternating imaginary increments. On compact subintervals of the open real strip the preceding reflection bounds dominate each finite bin and the tail uniformly in all imaginary directions with finite c-dependent constants. In particular at y↓0 the factor exp(a/y) is absorbed by e−1/y≥e₀−1/z₀. The gamma factors are integrable uniformly on such substrips by Stirling. The displaced integral is holomorphic and constant for purely imaginary increments by four real translations, hence constant throughout.</p>

<p>Clip r to [c⁻²,¼−c⁻²]. On the remaining compact x interval the endpoint changes in e₀,z₀ are O(c⁻²) by §§2.3 and 4.2. If D_s z₀² moves just above 1, minimization of 1/y+D_s y for y≤z₀ loses at most (1−√D_s z₀)²/z₀=O(c⁻⁴). For the tail use the clipped z₀ and e₀−1/z₀=O(c⁻²). The nearest gamma poles are simple, so the four absolute kernel integrals cost O(log⁴ c). It follows that T≤P(c) uniformly in 0&lt;x&lt;1. This proves the spectral implication with only the light-state hypothesis.</p>

<h3>Sources for §4</h3>

<p>The trace-class Fredholm determinant expansion and the exterior-power characterization of singular-value products are standard operator theory, as in Simon, Trace Ideals and Their Applications (monograph, separate peer review unverified). The stress transformation and positive-energy estimates are those of §2. The circle form estimate in §4.3 is proved there by straightening positive vector fields. Fewster–Hollands, Theorem 4.1 (peer reviewed, Reviews in Mathematical Physics 2005), is the corresponding line inequality and is not needed as a circle theorem. The Schwarzian chain rule, contour integration, convexity of the reciprocal, Stirling asymptotics and holomorphic dominated integration are classical textbook facts.</p>

<h2>5   From the modular generator to the transition</h2>

<h3>5.1   The mean is fixed by crossing</h3>

<p>On each arc of midpoint θ₀ and half-length h put f(θ) = ±[cos(θ−θ₀)−cos h]/sin h, with signs +,−,+,−. The one-sided first derivatives match at every endpoint. In each chirality take 2π times the stress tensor smeared with f, reflecting the second coordinate. The sum generates the same action as D on every interior subarc by geometric modular flow of the two products. To see this for the piecewise field, smooth f only in shrinking endpoint collars with bounded variation of f″ uniformly along the sequence. Its coefficients are uniformly O((1+|n|)⁻³). The weighted Fourier norm with weight 1+|n|³ᐟ² therefore converges, implying strong resolvent convergence. For each fixed finite flow time the compact subarc trajectory stays away from the collars. The two actions agree on the arc algebras by inner continuity. The implementer ratio is scalar by duality and factoriality.</p>

<p>For four equal arcs a quarter rotation changes the sign of both generators. Thus the scalar is zero there. Denote the equal-arc products by P₀,Q₀. Transport both by a smooth spatial diffeomorphism g to the chosen endpoints, obtaining P_g,Q_g. Covariance gives D_g = U_g D₀ U_g*. The stress transformation law, including the cylinder shift, makes ⟨D_g⟩/c independent of the theory. The transported field retains the Fourier decay above, so the vacuum is in its domain.</p>

<p>For each arc R let d_R be the relative entropy of its vacuum state against the transported component. The vacuum-preserving expectation onto the stress subnet exists by modular invariance of the subnet. It preserves both states because both vectors belong to its vacuum Hilbert space, on which compression implements the expectation. Monotonicity in both directions reduces d_R to the stress subnet. There the vacuum and transported states are products in the two chiralities. Xu’s one-interval formula gives finiteness and universality of d_R/c on each side. The relative entropy chain rule and the difference identity for spatial derivatives now give</p>

<p>I(A:C) − I(B:D) = ⟨D_g⟩ − d_A − d_C + d_B + d_D.</p>

<p>The ratio of the left side to c is thus universal at the specified geometry. Evaluate it on the E₈ lattice net times its mirror. Each chiral index is one by unimodularity. In Xu’s crossing identity the index term and the relative entropy of the index-one expectation both vanish. Each chirality contributes log[x/(1−x)]/6 per unit charge. Apply the spatial derivative difference identity again, this time to P,Q themselves. We obtain</p>

<p>⟨D⟩ = I(A:C) − I(B:D) = (c/3) log[x/(1−x)] = m.</p>

<h3>5.2   The variance</h3>

<p>Use f(θ) = Σ bn exp(−inθ) and T(f) = Σ bn L₋n for the chiral stress field. The centered generator is the sum of the centered 2πT(f) in the two chiralities. Write Jᵢ for the jump of f″ at θᵢ. Then (∂³+∂)f = Σ Jᵢδᵢ and the source has zero Fourier modes at 0, ±1. The vacuum Virasoro commutator gives the variance per unit chiral charge</p>

<p>κ₂ = Σ_{n≥2} |Σᵢ Jᵢ exp(inθᵢ)|² / [12n(n²−1)] = (1/12) Σ_{i&lt;j} JᵢJj ℓᵢj² log ℓᵢj,</p>

<p>where ℓᵢj = 2|sin((θᵢ−θj)/2)|. Indeed, multiplying the Fourier series for log|2 sin(θ/2)| by 1−cos θ gives cosine coefficients 1/[n(n²−1)] at n ≥ 2. The omitted modes cancel. Choose endpoints −α, α, π−α, π+α by a Möbius transformation. Here x = sin²α and the jumps alternate with magnitude cot α + tan α. Substitution gives κ₂ = −[log x/(1−x) + log(1−x)/x]/3. The two vacuum stress representations factor, so Var D = 2cκ₂.</p>

<h3>5.3   A uniform normal approximation</h3>

<p>For ¼ ≤ x ≤ ¾ and chiral charge d ∈ [1,2] the fourth vacuum moment of T(f) is uniformly bounded. Here is the domain estimate. Test T(f)Ω against T(f) on the finite-energy core. At level N ≥ 2 the formal square consists of bn b_{N−n} L₋n L_{−(N−n)}Ω. Commute the n ≤ N/2 modes to the right. The ordered terms vanish unless k = min(n,N−n) ≥ 2. For l = N−k ≥ k their vector norms before the Fourier weights are O((kl)³ᐟ²), by commuting L_l past L₋l on L₋kΩ, including l = k. The weighted sum is O(N⁻³ᐟ²).</p>

<p>The commutator coefficient of L_{−N}Ω is Σ_{n≤N/2}(N−2n)bn b_{N−n}. Insert bm = Σᵢ Jᵢ exp(imθᵢ)/[2πi(m³−m)] for m ≥ 2. The leading N⁻² term cancels because Σn bn exp(−inθᵢ) = f(θᵢ) = 0. The error is O(N⁻³) by Σ|n bn| &lt; ∞ and an O(N⁻²) Fourier tail. Thus its vector norm is also O(N⁻³ᐟ²). The vacuum component is bounded by the second moment. Square summability and the core property give Ω ∈ Dom T(f)², uniformly in this range.</p>

<p>For c ≥ 1 put n = ⌊c⌋ and d = c/n. Take n independent pairs of vacuum Virasoro modules at charge d. The diagonal stress tensor in either chirality has charge c. Its cyclic vacuum module is the unique unitary vacuum module at c, since the commutator fixes the inner products of all descendants, with null vectors quotiented out. The smeared generators agree by closure on that module. Hence D−m has exactly the law of a sum of n independent copies of the centered two-chirality variable Y at charge d. This argument uses only the stress sector of the CFT.</p>

<p>For the 1-Lipschitz function u ↦ (m+u)₊, Chen’s Wasserstein estimate gives an error at most 3n 𝔼|Y|³/σ² = O(1), using the fourth moment and the positive minimum of κ₂. Outside the compact range, for any real variable U with this mean and variance,</p>

<p>0 ≤ 𝔼 U₊ − m₊ ≤ [√(m²+σ²)−|m|]/2 ≤ σ²/(4|m|).</p>

<p>The last expression stays bounded up to both endpoints. Apply this also to the Gaussian. Finally 0 ≤ log(1+exp u)−u₊ ≤ log 2. The Gaussian positive-part integral and §1 give</p>

<p>I(A:C) = σφ(m/σ)+mΦ(m/σ)+E+O(1).</p>

<p>Sections 2–4 imply E = O(log(2+c)) under the light count alone. This proves the theorem. At fixed x the limit of I/c is (log[x/(1−x)])₊/3. At x = ½, I = √(4c log 2/(3π)) + O(log(2+c)) nats. The smoothing occurs for |log[x/(1−x)]| = O(c⁻¹ᐟ²).</p>

<h3>Sources for §5</h3>

<p>Peer-reviewed articles. Carpi–Weiner, §4, including Thm 4.4, stress core and energy bounds. Carpi, §2, unitary Virasoro modules. Dong–Xu, Cor. 3.19, lattice index. Chen, Eq. (10), Wasserstein bound, Annals of Statistics 49 (2021). The interval modular action is as in §1.</p>

<p>Xu, Lemmas 3.1–3.2, Thm 1.2 and the product chain rule on pp. 5, 8, spatial derivative difference, transported entropy and crossing. Preprint, peer review unverified. Hiai, Thm 4.1(iv), J. Math. Phys. 59 (2018), monotonicity for unital normal Schwarz maps, and Takesaki, J. Funct. Anal. 9 (1972), modular-invariant conditional expectations, are peer reviewed. Hiai’s EMS monograph, Thm 6.6, also gives the compression proof. Fourier inversion and Gaussian integration are standard identities.</p>

<h2>6   Topological weights and the annulus</h2>

<h3>6.1   Relative weights on the vacuum disk</h3>

<p>Let gᵢj be the circle orthogonal to the disk boundary through endpoints i,j. The two cuts are Σ_P=g₁₂∪g₃₄ and Σ_Q=g₂₃∪g₄₁. In a line chart the interval logit sends g_ab to imaginary part π/2. Thus these are the interior edges of the quarter-turn caps of §2.1. Sewing a vacuum cut to its reverse on the complement gives the one-interval state. Independent full turns give the normalized products P and Q. In the metric 4|dz|²/(1−|z|²)² a geodesic has length Lᵢj=2 log ℓᵢj−log εᵢ−log εj+o(1) for chord ℓᵢj and endpoint cutoffs εᵢ. Every endpoint occurs once per cut, so</p>

<p>(c/6)(L_P−L_Q)=(c/3) log[x/(1−x)]=m.</p>

<p>The centered fluctuation is the alternating stress operator of §5. Multiplying P,Q by weights w_P,w_Q shifts D by log(w_Q/w_P) by homogeneity of the spatial derivative. Each cut here has two interval components and Euler characteristic two. A common Euler action cancels. The commutant inclusion is also equality, of index one. The vacuum disk is a conformal construction and requires no bulk theory.</p>

<h3>6.2   An index in a chiral net</h3>

<p>For a completely rational chiral net write Y=BD, σ=P, τ=Q, and let ℰ_Y be the minimal expectation from 𝒜(AC)′ onto 𝒜(Y). Let D_Y=log[d(τ∘ℰ_Y)/dσ], μ the global index and y=log[x/(1−x)]. The modular action restricts on Y to the product flow because ℰ_Y preserves the extended state. On AC the action is the inverse product flow. The centered stress generator 𝒦_f=2π(T(f)−⟨T(f)⟩) of §5 has these same actions, now for one chirality. Strong additivity and irreducibility make the difference scalar. The spatial entropy balance and conditional-expectation chain rule give</p>

<p>⟨D_Y⟩=I(x)−I(1−x)−H(1−x)=cy/6−½ log μ=:m_Y,</p>

<p>where H(1−x) is the vacuum relative entropy on 𝒜(AC)′ against the vacuum composed with ℰ_Y. Here we use Xu’s two-interval identity with the complementary cross-ratio. Consequently the relative operator inside the logarithm is exactly μ⁻¹ᐟ² exp[𝒦_f+cy/6].</p>

<p>To resolve the constant at fixed c, put d=I(1−x)+H(1−x)→0 as x↑1 by the same identity and its adjoining limit. Apply the lower strip estimate of §1 to the exchanged commutant pair, scaling σ by t∈(0,1). The direct-sum norm on the far boundary is √(1+t) by the two reference masses. Its derivative gives ⟨log(1+t exp(−D_Y))⟩≤d+log(1+t). Removing t costs at most exp(−m_Y/2) where D_Y&gt;m_Y/2 and log(1/t) elsewhere. By Chebyshev the latter set has probability at most 4cκ₂(x)/m_Y², with κ₂=σ²_full/(2c) from page one. For m_Y&gt;1 take t=1/m_Y. Since κ₂=O(y), all these errors vanish. Thus</p>

<p>I(x)=⟨log(1+μ⁻¹ᐟ² exp[𝒦_f+cy/6])⟩+o(1)=cy/6−½ log μ+o(1).</p>

<p>This index is fixed by vacuum gluing. Its appearance does not identify an index with a gravitational coupling.</p>

<h3>6.3   Euler weight and the competing surfaces in AdS₄</h3>

<p>Assume log Z_top(M)=γχ(M), including the same boundary completion on the replica geometries. Counting cells on and off the ramification surface gives χ(Mn)=nχ(M)−(n−1)χ(Σ). Thus Z_top(Mn)/Z_top(M)ⁿ=w_Σ^{n−1}, with w_Σ=exp(−γχ(Σ)). Two disks have χ=2 and the annulus χ=0. Their log weight ratio is 2γ in favor of the annulus.</p>

<p>In radius-one units use dr²/(1+r²)+(1+r²)dy²+r²dϑ² on the time slice. Put u=log(R₂/R₁), with the disks at y=±u/2. On each annulus half the area functional is 2π∫r√[1/(1+r²)+(1+r²)y′²]dr. Its conserved absolute momentum divided by 2π is q. Set D_r=r²(1+r²)−q² and let r₀ be its positive root. Then</p>

<p>u=2∫_{r₀}^∞ q dr/[(1+r²)√D_r],     b=lim_{R→∞}(R−∫_{r₀}^R r² dr/√D_r).</p>

<p>The two renormalized areas are −4π for the disks and −4πb for the annulus. Use the larger b, as both annuli have the same topology. At u=.8769 the branches (q,b) are (1.315695094,.999996617) and (.272473429,.959799953). The connected and disconnected areas coincide at u₀=.8768948573, q₀=1.3157211523. Restoring F_E=πL²/(2G) with the effective area coefficient, the disk-minus-annulus mean is</p>

<p>m=2F_E(b−1+λ),     λ=γ/F_E.</p>

<h3>6.4   Linearized gap variance and averaging</h3>

<p>At u₀ write Σ=disk₁+disk₂−annulus as a signed integration cycle. Stationarity gives first variation (8G)⁻¹∫_Σ tr_T h. This is a Gaussian in the free graviton vacuum. For hyperboloid points X,Y on the spatial slice and spatial unit normals n,n′ set t=−X·Y, d=n·n′, a=acoth t and g=t/(t²−1)−a. In L=1 units the signed variance is</p>

<p>v=Var(gap)/F_E=∫_Σ∫_Σ [3((3t²−1)a−3t)+(d²−1)g] dA dA′/(4π²).</p>

<p>Indeed the two graviton coefficients in units 1/(4π²) are g and −t²g+t(ta−1). Multiply by 16πG for the metric covariance, contract with 2[t²−(n·Y)²−(X·n′)²+d²] and 4 respectively, and divide by (8G)²F_E. Subtract both surface Laplacians of a primitive with derivative 1−ta. Using Δ_Σt=2t and |∇_Σt|²=t²−1−(n·Y)² yields the displayed kernel. At coincidence d²−1=O(t−1), leaving an integrable logarithm. At either anchor the two sheets differ by O(r⁻³) in y and O(r⁻²) in frame angle. With a common cutoff the opposite boundary fluxes cancel. Regular boundary-preserving pure gauges reduce to this signed boundary variation by stationarity.</p>

<p>For numerical evaluation take meridian length s with r²=(√(1+4q²)cosh(2s)−1)/2 and dy/ds=q/[r(1+r²)]. Use X=(√(1+r²)cosh y,√(1+r²)sinh y,r cosϑ,r sinϑ) and dA=r ds dϑ. For a full disk the inner integral with measure dA′/(2π) reduces by radial integration to [1+(d²−1−3h²)(B acoth B−1)]/B with h=X·n_disk and B=√(1+h²). Subtract its value 1 on the adjacent half when integrating a disk against the annulus, and subtract 1 from the inner integral for the annulus self term. The remaining area terms cancel at the equal-area point. The distinct disks give .2548365384, the two mixed halves −.6558991822 and .0663533335, and the annulus self remainder −.61645594. The latter uses the coincident integrable limit, with outer cutoffs 8, 8.5 and 9 giving −.61645590, −.61645592 and −.61645593 and successive differences of ratio about exp(−1). Combining the signed terms gives</p>

<p>v ≈ 2(.2548365384)−4(−.6558991822+.0663533335)−.61645594 ≈ 2.25140053.</p>

<p>This computes the geometric variance. Under the fixed-area averaging and error assumptions on page one the mutual information is the expectation of the positive gap at leading order. In the window |m|=O(√F_E) near u₀ and λ=O(F_E⁻¹ᐟ²), smooth variation of v is subleading. Integrating the Gaussian gives</p>

<p>I(A:C)=σφ(m/σ)+mΦ(m/σ)+o(√F_E),     σ²=2.25140053… F_E.</p>

<h3>6.5   ABJM normalization and numerical range</h3>

<p>In the four-derivative matching convention, with F₀=−log Z_{S³}, take F_E=π²c_T/64 and γ=F_E−F₀. The fixed-k expansion gives λ∼3/(2kN). The leading ratio alone is inaccurate for the small ranks. For the finite-rank comparison diagonalize the localization kernel</p>

<p>K(x,y)=[2πk · 2 cosh((x−y)/(2k)) √(2 cosh(x/2) · 2 cosh(y/2))]⁻¹.</p>

<p>For eigenvalues ℓᵢ, Z_N is the elementary symmetric polynomial e_N(ℓ) and nᵢ=ℓᵢ e_{N−1}(ℓ excluding i)/Z_N. The mass insertion exp(im₋x/2) gives F_E=−∂²_{m₋} log Z_N|₀=Var(Σx)/4. As position has zero diagonal by parity, the occupation expansion gives</p>

<p>4F_E=Σᵢ nᵢ(x²)ᵢᵢ−Σ_{i≠j}|xᵢj|²(ℓᵢ nj−ℓj nᵢ)/(ℓᵢ−ℓj).</p>

<p>The minimum of b in §6.3 gives 1−min b≈.06275166. In the scan 1≤N≤24, λ exceeds this value through N=18 for k=1 (.06447742 followed by .06151672), through N=6 for k=2 (.06746671 followed by .06056975), and nowhere for k=3,4 (maxima .04256278 and .01625087). The largest formal excess 2F_E[λ−(1−min b)] is 4.75368 nats at (N,k)=(7,1). These finite-rank comparisons extrapolate the matching and do not predict a physical discontinuity.</p>

<p>At N=100, k=1 the perturbative partition function exp(A)C⁻¹ᐟ³ Ai[C⁻¹ᐟ³(N−B)], with mass-dependent coefficients in (3.7–8) of Chester et al., gives F_E≈1494.55112 and F₀≈1474.49716. For u=.8769 this yields m≈40.09781, σ≈58.00718 and I≈48.51 nats. Pure Einstein RT at that u gives zero. The number 48.51 is a leading semiclassical estimate with nonperturbative terms in the Airy formula omitted.</p>

<h3>Sources for §6</h3>

<p>Cardy–Tonni (17–19), JSTAT 2016, and Carpi–Weiner §4 and the proof of Proposition 5.4, CMP 2005, are peer reviewed. They give the annular modular generator and the local implementation of the piecewise stress flow respectively. Xu, Lemma 3.1, Theorem 1.2 and Corollary 4.1 (preprint, peer review unverified), supplies the chiral entropy balance, index term and adjoining limit. The tower property of state-preserving conditional expectations and its modular restriction are standard operator-algebra results.</p>

<p>Krtouš–Zelnikov §4.1 (JHEP 2014) gives the rotational annuli. D’Hoker et al. (3.7–9, 3.21–27), Nuclear Physics B 1999, give the propagator up to derivatives. Marolf–Wang–Wang (3.10–15), JHEP 2020, give the fixed-area averaging prescription under the diagonal approximation. These papers are peer reviewed. The numerical signed integral above is evaluated here.</p>

<p>Bobev et al. (1.1–3, 6.4–10), JHEP 2021, give the effective action and ABJM matching. Chester–Kalloor–Sharon (3.5–10), JHEP 2020, give the localization kernel, mass normalization and perturbative Airy expansion. Both are peer reviewed. Euler cell counting, the Gaussian integral and elementary symmetric polynomial identities are standard facts.</p>

<h2>7   A family satisfying the light bound</h2>

<p>The following rational torus theories have c = 16 in each chirality. All obey the same cumulative bound with K = 1 and d = 0. Their charge spectra vary, although their entire light spectrum is identical.</p>

<h3>7.1   Momentum lattices</h3>

<p>Index 16 coordinates by v ∈ 𝔽₂⁴. Let C₀ be the binary code of evaluations of affine functions of v. Define</p>

<p>L = {x/√2 | x ∈ ℤ¹⁶,  x mod 2 ∈ C₀,  Σᵢ xᵢ ≡ 0 mod 4}.</p>

<p>The weights in C₀ are 0, 8 and 16. Thus x² is divisible by 4 and L is even integral by polarization. If x is even, then x/2 has even sum. Otherwise at least eight entries are odd. In either case every nonzero vector of L has squared length at least 4.</p>

<p>The dual is</p>

<p>L* = √2 [ℤ¹⁶ + ½ C₀⊥ + ¼ ℤ·𝟙],</p>

<p>where the binary dual code is lifted coordinatewise to integers. Each displayed generator pairs integrally with L. The mod-2 condition has index 2¹¹ because C₀ has dimension five. The mod-4 condition doubles it, as addition of 2e₁ shows. On the dual side the half-code gives 2¹¹ classes modulo √2 ℤ¹⁶, and the quarter-vector doubles that count because 𝟙 belongs to the dual code. The indices agree.</p>

<p>Every nonzero dual codeword has weight at least four. Orthogonality to the constant excludes odd weight and orthogonality to the four coordinates excludes two distinct positions. For an even quarter-vector coefficient the squared length of a nonzero dual lattice vector is therefore at least 2. For odd coefficients the same bound follows from 2·16·(¼)². Equality is attained by w = 𝟙/(2√2), and 2w ∈ L.</p>

<p>Put Γ = {(p,q) ∈ L* × L* | p−q ∈ L}, with quadratic form |p|²−|q|². It is even since this difference is |p−q|²+2q·(p−q). It is unimodular since its index over L ⊕ L equals |L*/L|. Every nonzero pair has |p|²+|q|² ≥ 4, using L if one component vanishes.</p>

<p>For rational 1 ≤ r ≤ 6/5, multiply p+q by r and p−q by r⁻¹. Call the resulting lattice Γᵣ. The transformation preserves the indefinite form, and decreases squared Euclidean lengths by at most a factor r². The pair (w,−w) attains the new minimum 4/r².</p>

<h3>7.2   Completeness and spectrum</h3>

<p>Let J = {p | (p,0) ∈ Γᵣ}. Reflection exchanges the two chiralities, so the purely right lattice is also J. It has full rank because the transformation is rational in the original lattice coordinates. It is positive even. Integrality embeds Γᵣ/(J ⊕ J) into the square of the discriminant group G = J*/J. Each projection is injective by the definition of J. Unimodularity gives order |G|, so this subgroup is the graph of a bijection θ of G preserving its quadratic form by evenness.</p>

<p>The lattice net of J is completely rational, with sectors the metric group G and chiral index |G|. The isometry −θ induces a unitary braided equivalence of the pointed category. Indeed its tensor structure maps on simple objects are scalars. Dividing each by its modulus preserves the coherence and braiding equations, since the associators and braidings are phases. Apply it to the second side of the diagonal Longo–Rehren algebra. This changes the pair (a,−a) into (a,θa), preserving commutativity and the Q-system identities. The local extension has index Σ_{a∈G} 1 = |G|. Its two-interval index is therefore one, which gives precisely the complementary commutants on page one. The extension contains just one vacuum, since the zero pair occurs once. The inherited lattice stress tensors give positive energy and diffeomorphism covariance. The local conformal vacuum has the geometric modular action and reflection used in §2.</p>

<p>The restricted vacuum representation is the sum of the graph sectors. Its momenta are exactly Γᵣ. The 16 free currents on either side give c = 16 per chirality. Their oscillator levels N_L,N_R give</p>

<p>Δ = (|p|²+|q|²)/2 + N_L + N_R,     (p,q) ∈ Γᵣ,     N_L,N_R ∈ ℤ≥₀.</p>

<p>This is the current zero-mode energy plus the sum of the positive creation frequencies. The ordinary trace converges at every positive temperature. The graph modular invariant gives S inversion, also seen by Poisson summation on Γᵣ with the oscillator factor |η|⁻³².</p>

<h3>7.3   Counting all light states</h3>

<p>A nonzero charge has Δ ≥ 2/r² ≥ 25/18 &gt; 4/3 = c/12. The neutral states through the closed threshold consist of the vacuum and 32 level-one current states. The first level above one is 2/r², so distinct values of r in this interval give inequivalent spectra.</p>

<p>Write ℒ(t) for the exponent on page one. For α = √(1−12t/c),</p>

<p>ℒ′(t) = 4 asinh(sin(πα/2))/α ≥ 4 asinh 1.</p>

<p>This follows by concavity of the numerator on [0,1] with value zero at zero, using the continuous limit at α = 0. Below one the count is one. From one through 4/3 it is 33, which is less than exp(4 asinh 1) = (1+√2)⁴. This proves the bound with no prefactor.</p>

<p>The same construction cannot give the limit c → ∞. In any rank-c torus theory take m = ⌊√c⌋ distinct unit-frequency oscillators out of 2c. At Δ = m these give at least (2c/m)ᵐ states. For large c this energy is light, while ℒ(m) ≤ 2πm. The excess in the logarithm grows faster than log c, excluding every unbounded sequence of these theories even with a fixed polynomial prefactor.</p>

<h3>Sources for §7</h3>

<p>Peer-reviewed articles. Dong–Xu, Props 3.11, 3.15 and Cor. 3.19, Advances in Mathematics, lattice sectors and index. Drinfeld–Gelaki–Nikshych–Ostrik, Prop. 2.41, Selecta Mathematica, equivalence of pointed braided categories and metric data. Bischoff–Kawahigashi–Longo, Def. 4.1, Prop. 4.3, §6 and Prop. 6.6, Documenta Mathematica, commutative diagonal algebra, local extension and index-one criterion.</p>

<p>Bischoff, Prop. 3.5 and its proof, identifies the lattice sector quadratic form via conformal spin. Preprint, peer review unverified. Lattice duality, Poisson summation and the binomial lower bound are elementary or textbook identities.</p>
