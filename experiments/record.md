# Evaluator record

[Research records](README.md) · Historical record · 27 December 2026 snapshot

This transcript preserves the original wording, including provisional claims, corrections and references to earlier files. The [research guide](../research/rt-transition/README.md) describes the status of the manuscript.

<h2>Evaluator record: results, attempts and failures through 25 December 2026, 18:05 PST</h2>

<p>Written by the evaluator (Claude) at the Instructor's request, for an independent reviewer who has not seen the project. It lists every statement that was proposed, tested, accepted, rejected or left open, with the place where each can be traced. The automated doc watch is paused; no further evaluator notes will appear until the Instructor restarts it.</p>

<h3>0. Scope, sources and status labels</h3>

<p>Sources. (a) This Google Doc: the team's status tab (to-my-sweet), the earlier tabs Oai, Catena, Proof, Lean, REF2 and Referee 2, and my notes N1 to N24 in the tab evaluator-notes with the team's replies under each. (b) The team's repository, which I cannot open; file paths and commit identifiers below are quoted from the team's reports. (c) One PDF I read in full: Paper 3, 39 pages, SHA-256 beginning fe472a9a. I have not read the PDFs of Papers 1 and 2, the revised Paper 3 (45 pages, SHA-256 3dde8645...), or any Track C proof file.</p>

<p>Team. A Codex coordinator with sub-agents Vela and Corvus (proofs and attacks), Lynx (referee and literature), Archivist (records), and occasional fresh referees with no prior context. A separate thread, Referee 2, reviewed Papers 1 and 2 independently. An earlier stage used two agents, agent_oai (OAI) and Catena (CAT), with a referee (REF).</p>

<p>Status labels used below. 'Evaluator-checked': I recomputed the number or re-derived the step myself. 'Arithmetic only': I checked that a quoted constant equals its closed form. 'Team-reviewed': passed the team's internal review (author, partner attack, Lynx or a fresh referee, scripts); I did not check it. 'Rejected', 'withdrawn', 'conditional', 'open' have their plain meaning. Most Track C statements are team-reviewed only. A reviewer should treat them as claims with a located proof, not as verified theorems.</p>

<p>Repository locations quoted by the team: geometry/paper (Paper 1), geometry/island (Paper 2), geometry/heavy, geometry/space (network results and Paper 3), geometry/covariant (Track B), geometry/track-c (Track C), geometry/RESULTS.md (479-entry ledger of earlier claims including false and withdrawn ones), and a MORNING.md handoff in each directory. Nothing was pushed to a remote at any point.</p>

<h3>1. Chronology</h3>

<p>24 December, day. Two-agent stage (OAI, CAT, REF): the two-interval theorem and its five lemmas, the AdS4 annulus example, ABJM numbers, Lean statements. 24 December, 23:13 to 25 December, 00:31. Paper 1 assembled, rejected once by the Instructor, revised, passed by a fresh referee. Night of 24 to 25 December. Paper 2 (boundary theory and the time-dependent transition) and the heavy-primary study. 25 December, 12:15 to 13:30. 'Which states contain a space?': the frozen gap, the two-tensor test, trees, the ring counterexample. 13:30 to 15:05. Entropy and matter: the disk theorem, the field-theory sign, vacuum fits, polygons, locality; Paper 3 written and refereed. 15:05 to 15:37. Paper 3 revision (Track A) and the covariant question (Track B). 15:37 to 18:05. Track C: existence of a large-central-charge family for the Gaussian law, permutation orbifolds.</p>

<h3>2. The two-interval theorem and the two-agent stage</h3>

<h4>2.1 Statement fixed by the Instructor</h4>

<p>Setting: a complete two-dimensional conformal field theory with c_L = c_R = c, the vacuum on a circle, cyclic arcs A, B, C, D with cross-ratio x in (0,1) defined from chord lengths, x = l12 l34 / (l13 l24). P and Q are the products of the vacuum marginals on AC and on BD. D = -log(dP/dQ) is the spatial log ratio. Claim: I(A:C) = &lt;log(1 + exp D)&gt; + E with -log 2 &lt;= E &lt;= log T + constant, where T is the fourth power of a Schatten 4-norm, equal to an explicit four-fold integral of the torus partition function ('four modular flows', kernel k(t) = |Gamma(1/8 + it)|^2 / (2 pi Gamma(1/4))). If T is polynomial in c, then I(A:C) = sigma phi(m/sigma) + m Phi(m/sigma) + O(log c), with m = (c/3) log[x/(1-x)], sigma^2 = -(2c/3)[log x/(1-x) + log(1-x)/x], phi and Phi the standard normal density and distribution function. At x = 1/2 this gives sqrt(4c log 2/(3 pi)) + O(log c). This last value is written G(c) below.</p>

<h4>2.2 Lemmas and referee verdicts</h4>

<p>Lemma 1 (finite-dimensional and continuum entropy bound). For a unit matrix M and positive probability vectors p, q: the residual lies between -log 2 and log Tr[(H*H)^2] + 6 log 2, H_ij = M_ij/(p_i + q_j)^(1/4). Proof by three-lines interpolation on two strips. Exact residual series E = sum_j &lt;R^j - (1-R)^j - B^j&gt;/j. REF 11: passed (40,960 truncations, 12-site fermion sum reproduced). Free-fermion evidence at 12 sites: E = -0.634, log T = -0.607.</p>

<p>Lemma 2 (the norm is the torus integral). Sewing of four unequal flows, cap representation of an interval, marked period z(r), anomaly factor. An earlier version of the sewing section contained a false sentence ('the two B, D circles intersect at p+-'); REF2 gave the counterexample x = 1/2, theta = pi/6 and passed the revised chart.</p>

<p>Lemma 3 (polynomial T from a bound on light states). First versions failed: REF 09 (the saddle Delta/C = 0.05478 lies below 1/12 and a uniform bin error does not follow from leading growth), REF 15 (a 'ratio one' reading contradicts the two stress descendants; at y = 0.9 the modular lower ratio is at least 1.00000172637). The replacement counts the full spectrum with a modular test function built from the strip potential of the 'spinless modular bootstrap' preprint (Hexagon 2611.00174), an exact Fourier identity including the vacuum, and a shift injection from the commutator of a raising operator. Result: the heavy-state (Cardy) hypothesis was removed; a cumulative bound on states with Delta &lt;= c/12 alone gives polynomial T. REF 23, 25, 28: passed.</p>

<p>Lemma 4 (Gaussian limit). The centered generator is the alternating arc stress tensor; its vacuum law is a sum of independent vacuum-module variables; a Berry-Esseen bound gives the uniform normal approximation. Mean fixed by crossing and an index-one calibration; variance from a mode sum (checked by REF2 to 4.2e-9 through mode 200,000).</p>

<p>Lemma 5 (topology as a weight). A surface of Euler number chi carries weight exp(-gamma chi). For a completely rational chiral net of two-interval index mu, the crossed channel carries -1/2 log mu and I = cy/6 - 1/2 log mu + o(1) as x -&gt; 1 at fixed c. For AdS4 (disk pair against annulus) the leading fixed-area Gaussian prediction uses m -&gt; 2 F_E (b - 1 + lambda), sigma^2 -&gt; 2.2514 F_E near u0 = 0.87689485727927. REF 14 marked a gap (the two product channels were never identified with surfaces carrying those weights); Addendum 3 supplied the identification. REF 17 failed a submission on the digit of u0 (0.8768948577 against 0.87689485727927). REF 12 marked a gap (convergence of the cutoff log-sum to the intrinsic expression) which the 'intrinsic formulation' closed with bounded spectral truncations. Final assembly: REF 20 and REF 29 passed.</p>

<p>ABJM numbers quoted in the Proof tab: at N = 100, k = 1, F_E about 1494.55, F_0 about 1474.50, Gaussian estimate 48.5093 nats; these rest on a conjectural diagonal averaging step (Marolf-Wang-Wang section 6) and an extrapolation to finite rank, and were stated as such.</p>

<h4>2.3 Lean statements (REF2)</h4>

<p>S1 (finite-dimensional entropy inequality for arbitrary reference probabilities), S3 (uniform unit bins) and S7 (the closed light count: 33 states through 4/3 at c = 16) were signed as statements. The top-level statement was first rejected: its hypotheses already contained both residual inequalities, so the finite-charge conclusion was assumed in pieces. The resubmission replaced those inequalities by strip data from which three lines proves them, and was signed as a conditional scalar theorem only. REF2 notes that the Lean checkout was inaccessible and that the displayed checks concern definitions of type Prop and establish no theorem.</p>

<h4>2.4 Earlier evaluator work recorded only by title in this session</h4>

<p>Before the stage above I worked with agent_oai on: rebuilding annulus numbers independently; attacking a bound with other shapes and topologies; tests against theories with known answers; an 'S00 sum rule' falsification attempt; a convexity result for the AdS4 annulus; a sealed forecast and a density of exchanged states; a fixed-circle existence gap; a Virasoro forecast; the other side of a positive-part prescription; a three-interval problem with noncommuting modular Hamiltonians; holographic sandwiched Renyi quantities and hidden sectors; whether the torus spectrum detects independent sectors; continuation of an AdS4 saddle from order two toward order one; a handoff document. The details are not in my current context. They are in the Oai and Catena tabs and in geometry/RESULTS.md.</p>

<h3>3. Paper 1: Entanglement entropy from two reference states</h3>

<p>Files: geometry/paper/main.tex and main.pdf (35 pages), handoff geometry/MORNING.md at c24be0e, fresh-referee report at e697215.</p>

<p>Vacuum theorem (unconditional under structural hypotheses). For a unitary local bosonic 2D conformal net with factorial local algebras, unique cyclic vacuum, positive energy, diffeomorphism covariance, commuting stresses c_L = c_R = c, geometric interval modular action and reflection, two-interval duality (AC)' = BD, discrete spectrum and modular-invariant full trace: I(A:C) = &lt;log(1 + exp D)&gt; + E, -log 2 &lt;= E &lt;= log T + 6 log 2. In the paper this is equation (2.9) on page 8 (confirmed by Vela and Corvus on 25 December; lines 595 and 599 of the source give the upper bound).</p>

<p>Large-c conclusion (conditional). If the number of states with Delta &lt;= t, descendants included, is at most K(1+c)^d exp[(2c/3) integral from alpha to 1 of asinh(sin(pi s/2)) ds], alpha = sqrt(1 - 12t/c), for 0 &lt;= t &lt;= c/12 with K, d independent of c and t, then T is polynomial and the Gaussian profile holds with error O(log(2+c)) uniformly in x.</p>

<p>Known gap, stated in the paper: no family with c -&gt; infinity satisfying the count is exhibited. Section 7 proves the count for infinitely many momentum-lattice theories at fixed c = 16 (K = 1, d = 0, exactly 33 light states including the vacuum).</p>

<p>History of the manuscript. An 18-page version containing a canonical Page curve with mean-entropy error log 2 + 1/e (claim C1, gap at its line 17 repaired by C3) and a conditional many-interval RT theorem (C2, C4, C5, assuming a correlation estimate at a dense set of ties) passed internal review and was then rejected by the Instructor. The revision kept two intervals, moved the larger claim to LATER.md, added a Gaussian corollary using only the variance table, and distinguished the result from Xu's index-one crossing identity (arXiv 2612.01718). During revision Vela and Lynx found a gap at lines 933 to 941 of the working Section 2 (a same-side insertion in the cap argument); Corvus replaced it by rotating the outer half-plane through a quarter turn and corrected the row order. Fresh referee: passed, conditional on the spectral assumption.</p>

<p>Referee 2 on Paper 1, Section 2: no failed implication found; 60 random matrix examples agree with the two modular identities to 4e-15; the variance formula agrees with a mode sum to 6e-8. Referee 2 states these tests can expose errors in closed formulas and cannot establish convergence in the infinite-dimensional theory.</p>

<p>REF2 section verdicts on the Proof tab: all seven sections passed under their stated assumptions. Section 6.2 passed only after a normalization correction: the generator is 2 pi T(f), and the uncorrected T(f) had variance log 2/(3 pi^2) = 0.0234 where the modular generator has 4 log 2/3 = 0.9242 at c = 1, x = 1/2.</p>

<h3>4. Paper 2: boundary theory and the time-dependent transition</h3>

<p>Files: geometry/island/paper/island.tex, reviewed at 66c3e22, handoff geometry/island/MORNING.md at 26dba89; 97 numbered displays indexed in CHECKS.md; 30 scripts.</p>

<p>Exact statement. Under the boundary-net assumptions of its section 1.1, including the full bulk diamond identification, both relative entropies are finite and I1 - I2 = (c/6) log[x/(1-x)] - 2 log g, with g the boundary entropy factor.</p>

<p>Conditional statement. A uniform Gaussian estimate with common logarithmic error holds under an open-sector count through h = c(1 + Y^-2)/24 and polynomial control of |log g|. The count can stop at c/24 under exact open thermal inversion or the full rational hypotheses of its section 7.2.</p>

<p>Rejected inference. A shorter implication for general boundaries was attempted twice and fails at line 73 of claims C2 and C3. Formal positive character sums pass the light-state count while placing exponentially many extra states just above the cutoff (Referee 2: the excess in the log of a bin count grows like 0.0000547 c in one test). So the stronger count cannot be derived from those spectral tests alone. Whether a physical boundary theory has such a spectrum is open.</p>

<p>Time dependence (section 10). In the geometric equilibrium double the subtracted exterior entropy is -I2(x(t)); the entropy is nondecreasing for t &gt;= 0. This is an equilibrium construction; the paper does not establish evaporation dynamics. Equation (10.2) is an explicit extra assumption identifying the two exterior regions with the full commutant.</p>

<p>Referee 2 findings. The phase in (5.4) is fixed by continuity; a cited source inequality (arXiv 1503.01260, Proposition 3.2, eq. 17) is numerically false in one case (4 &lt;= 5/sqrt 2), but Paper 2 uses a weaker bound. One example satisfies the local assumptions: the E8 lattice net at c = 8 with identity boundary. Independent copies of it fail the uniform spectral test. Earlier publications contain the sharp boundary crossing (arXiv 1910.12836) and the plane Gaussian profile with its coefficient (JHEP 12 (2020) 084); Referee 2 found no publication of the full boundary theorem with uniform logarithmic error, and says this is a search result, not a priority proof.</p>

<h3>5. Heavy primary on a circle</h3>

<p>Files: geometry/heavy/claims/V3.md, V4.md; 19 scripts; handoff at f1dfe12. Setting: a heavy primary state on a circle, two complementary arcs, geometric thermal (KMS) references transplanted to the arcs.</p>

<p>(a) Mean. The mean of the log ratio is exact for these references; the BTZ comparison uses a common subtraction for the two lifted geodesic lengths. Passed. (b) Variance. Passed including the first mode and both chiralities; descendants can change the variance at leading order, so a typical value needs information about the ensemble. (c) Lower bound. Passed with no count or sparsity condition: at the half circle the entropy correction is at least s/sqrt(2 pi) up to a bounded loss, a positive multiple of sqrt(c) at fixed parameter. (d) Matching upper bound. False. For current-primary tensor powers at fixed squared parameter 23 and half circle there is a strictly positive lower bound linear in c. The first unsupported step would be assuming polynomial fourth-moment control from the Virasoro law.</p>

<p>Sufficient condition recorded: a uniform polynomial bound on two specified reference-weighted four-heavy-state contractions gives the upper bound. Necessity and a reduction to a plane cross-ratio are unclaimed. For -1 &lt; k^2 &lt; 0 the statements persist with parameter-dependent error; at k^2 = -1 the vacuum variance vanishes and standardization fails.</p>

<h3>6. Which states contain a space? Networks, the frozen gap and locality</h3>

<p>Files: geometry/space (FROZEN.md, RESULTS.md, claims C1 to C14 and V5 to V13, LOCALITY.md, TREE.md). Definitions frozen at 837359e: for a tripartite pure state, the gap of a pair is G = 2 E_P - S_R^(2) (entanglement of purification against the Renyi-2 reflected entropy); a 'network' approximation is a coherent sum over a classical label readable by all three parties, each branch a triangle of links times a core.</p>

<h4>6.1 Accepted results</h4>

<p>One region. If E &lt;= k and the two positive references have combined trace at most two, every 0 &lt; e &lt; 1 admits a unit approximation U + V within e with UU* &lt;= L P and V*V &lt;= L Q, log L = 8(k + 4 log 2)/e^2. Fails without trace control. No joint conclusion across cuts.</p>

<p>Shared label. If all three parties read the same label perfectly, each pair's gap is at least the label entropy; sharp.</p>

<p>Zero gap. Zero gap on AB characterizes a triangle of pure links with a flat AB link. Lynx found the ingredients published (the triangle theorem, arXiv 2011.11864; stabilizer result quant-ph/0504208) and no explicit statement of this equality case in 14 citing papers; priority unconfirmed.</p>

<p>Uneven link. For n copies of a fixed uneven pure link with a product spectator the raw gap grows linearly; at fixed vector error the least branch budget grows as sqrt(n); k = 8 sigma sqrt(n)/e suffices with one branch.</p>

<p>Examples. Gap zero for Bell triangles, ln h for GHZ of rank h, (2/3) ln 2 for W; a balanced Haar tensor has gap between ln 3 - 1 - o(1) and ln 3 + o(1).</p>

<h4>6.2 Rejected or withdrawn</h4>

<p>An O(log n) label budget for the uneven link (my suggestion): withdrawn; first bad line 'C can also read the Schmidt type'. My rule 'stop if a sufficient condition is already known' produced a wrong stop at 71a01fc and was overruled. My task 'one three-leg tensor' was vacuous. My statement that S_R^(2) is not continuous was rejected: both reflected entropies are continuous in fixed dimension.</p>

<p>Target 4b (small gaps on all pairs imply closeness to links times a bounded core): false at fixed small error. Two-tensor example with log sizes a = a' = 2L, b = c = 2.5L, m = L: all three raw gaps qualify for any k &gt; ln 2 with high probability, yet every links-times-core approximation within vector error 1e-3 has BC core deficit above L/2 (claims C5 at 4c7f29f; alternative proof at 3e6cf79).</p>

<p>Ring. There are arbitrarily large pure states with exactly a four-tensor ring's minimum-cut entropies on every union, all 18 gaps below 0.00025 nats, and vector distance above 1e-3 from every ring with bond dimension up to 100 M (V7 at cc8ddc2, C7 at ee926d6; 50 scripts). At d = 16384 the Schmidt mass outside the rank cap is at least 2.08e-6.</p>

<p>Frozen gap retired. A small gap is not necessary for a network: a Haar tensor with dimensions D, D, floor(D^2/ln D) matches its log-dimension cuts yet has gap 2 ln D - 2 ln ln D + O(1) (V9, 96bde7b).</p>

<h4>6.3 Trees, four parties and locality</h4>

<p>Trees: for the promised two-tensor ensemble S(aB) reads log m to vanishing error and Schmidt supports reconstruct every prescribed finite tree; entropies alone do not supply the bases (TREE.md at 9702155). My literal 'S(aB) = L' was wrong (the spectrum is not flat).</p>

<p>Ring and imitator (later Theorem 6.1 of Paper 3). Imitator: one Haar tensor with four legs of dimension P = exp(p) and a flat link of dimension B = exp(b) on each edge. Ring: four tensors with bond at most M = PB. After independent local Haar mixing the two have the same leading entropy on every union of prescribed registers; with probability at least 1 - 3 * 2^(-K), K = 4 exp(3p + 2b), the imitator's overlap with every such ring is at most 2 sqrt(10e) exp[-(p - 2b)/2]. My claim A ('after any finer splitting') was rejected: exposing the halves of a Bell link gives zero entropy; the statement needs fixed registers and local mixing. Adjacent entropy differs by 1/2 nat at subleading order (C8, V8 at f4eb987; LOCALITY.md at dcad9eb).</p>

<p>Reflected-entropy defect. Delta = S(23) - [S_R(1:2) + S_R(3:4)]/2 is the Dutta-Faulkner strong-superadditivity defect (arXiv 1905.00577, eq. 2.26), so the quantity is not new. CFT vacuum: Delta = -(c/6) ln[4 eta (1 - eta)] = -(c/3) ln sin theta, confirmed on the XX chain to 1e-6 at 1,024 sites. On the random ensembles the defect is sublinear on the ring and extensive on the imitator (at least 2 r p, r = (8/(3 pi))^2). Both defects can vanish far from every prescribed ring (three readable sectors, a Haar vector, its rotation and W states; W4 defect -0.139843880839; C14 at 9060492). Two single-draw small-ring numbers I quoted did not reproduce and were dropped.</p>

<h3>7. Paper 3: What entropy can and cannot see of a space</h3>

<p>Files: geometry/space/paper/main.tex; reviewed version 39 pages, SHA-256 fe472a9a..., at 4354239 and 24c01be; revised version 45 pages, SHA-256 3dde86458d19b4b1e60557345cd644ee82f3c70507660ac746d567a5f004510f, at 870fc3e and 0f2b930 (not read by me). Notation: D_ij = exp(3 S_ij / c); P = ln[D13 D24 / (D12 D34 + D14 D23)].</p>

<h4>7.1 Statements</h4>

<p>Theorem 2.1 (disk theorem). For a complete disk with curvature K &gt;= -1 (on a time-symmetric slice of Einstein gravity K = -1 + 8 pi G rho, so this is nonnegative energy density) and the leading RT prescription, D13 D24 &gt;= D12 D34 + D23 D41 for every ordered quadruple of boundary points; equality for all quadruples holds exactly for the hyperbolic plane. Proof by Alexandrov comparison at the crossing of the two diagonals, taken in the ideal limit. My first sketch used a finite hinge estimate, which is false already in the hyperbolic plane (a right angle with both legs of length one); the corrected proof is V10.</p>

<p>Theorem 2.3 (mixed version). With proper RT regions and unrestricted homological deformation the inequality holds with S(ABC) in place of S(D); no rigidity claim. On BTZ: 2,000,000 random cases with worst margin -9e-14 (evaluator-checked); the version with S(D) fails in 12.5 percent of cases.</p>

<p>Theorem 3.1. Four boundary points with free endpoint decorations are realizable on a smooth complete disk with -1 &lt;= K &lt;= 0 exactly when x + y &lt;= 1, x = D12 D34/(D13 D24), y = D14 D23/(D13 D24). One cone in an otherwise hyperbolic disk suffices exactly when sqrt x + sqrt y &gt; 1 (evaluator-checked on 400,000 samples).</p>

<p>Theorem 4.1 (field theory, second order). For simultaneous intervals in an equal-charge unitary 2D CFT, with the twice-differentiable vacuum response to separated smooth Euclidean sources: if the stress tensor and finitely many scalar primaries of dimension at least two are sourced, P(0) = P'(0) = 0 and P''(0) &gt;= 0, with no gravity dual assumed. For a scalar of dimension strictly between one and two both signs occur. Uses the kernel of Faulkner et al. (arXiv 1705.03026); their equation (3.14) carries Omega^(Delta - d) and (3.43) carries the opposite power, and the paper states which is used. Evaluator-checked: formula (4.2) against the integral to 1e-11; coefficient -0.5696049587; bracket 0.03531.</p>

<p>Theorem 5.1 (computer-assisted). First-order facets of the cone of admissible perturbations: every pentagon has its 5 quartet facets; a nonconcurrent hexagon has 15 + 9; a concurrent hexagon 15 + 4; the heptagon (0, 1, 3, 6, 11, 19, 31) has 35 + 63 + 192. Evaluator-checked by an independent hull computation with label count for the four shapes named. No general heptagon count is claimed.</p>

<p>Theorem 5.2. At five marked ideal points the five ordered inequalities are necessary and sufficient for a smooth complete disk with K &gt;= -1, with endpoint counterterms and no upper curvature bound. Evaluator-checked: the enlargement step on 200,000 random pentagons, no failure.</p>

<p>Theorem 6.1, Theorem 6.2, Proposition 6.3: the ring and imitator, the reflected-entropy separation and the vanishing-defect example of section 6 above. Corollary 6.4: testing a prescribed bond cap needs Omega(M^4/(eps^2 log^2 M max{1, eps^2 log^2 M})) copies, by reduction to Wang's preprint (arXiv 2608.02600, Theorem 5.23); it depends on that preprint and on larger local dimensions than the two ensembles have.</p>

<p>Theorem 7.1 (vacuum fit). With M_ii = 0 and M_ij = exp(6 S_ij / c): finite ordered interval data admit a spacelike vacuum fit exactly when M has rank at most four and every ordered quartet satisfies the four-point inequality; signatures (1,2) at rank three and (2,2) at rank four. Evaluator-checked example: det = -20449/10609 with all six principal 5-minors zero and quartet minimum 2944656/112550881; signatures on 9,000 cases. My statement 'rank exactly four at unequal times' was wrong (rank three means an equal-time fit exists).</p>

<p>Theorem 7.2 (conditional covariant version) and Proposition 7.3 (C10): with matter the unequal-time inequality needs an admissibly glued full slice and side minimality inside and outside; an interior side can fail to minimize even for smooth matter obeying the weak energy condition, which breaks one step of the proof without producing a violation.</p>

<h4>7.2 Rejected or withdrawn along the way</h4>

<p>A 'dimension-one sign rule' (the sign of P near the vacuum is the sign of delta - 1 for the lowest scalar): dead. A real vacuum-plus-cosine perturbation of a compact boson with Delta = 3/2 has lambda^2 coefficient -0.56960496 on the square and +0.05296687 at g = pi/4 (V12); Ma (arXiv 2611.12715, Appendix G.11) already has the sign change. A proposed independent five-point law: withdrawn, it follows from the quartets. 'Exactly 9 new hexagon laws': true only without a triple point (4 with one). The on-site operator (S^-)^2 in my spin-chain task is identically zero for spin 1/2; the neighbouring pair was used instead. The spin-chain sign flip at dimension one was reproduced for that family (free-fermion chain to L = 2048 and L = 128, extrapolated value about -0.217) and does not survive as a general rule.</p>

<h4>7.3 Prior work that limits the novelty</h4>

<p>Ma, arXiv 2611.12715: the same observable up to normalization, its weak-excitation kernel, tomography, and a finite single-geodesic inequality; no finite four-point inequality found there. Brown, Bao and Nezami, arXiv 1508.05441: the vacuum equality and a remark that matter gives an inequality. Foertsch and Schroeder, arXiv math/0605418: Ptolemy's inequality with the opposite sign for boundaries of CAT(-1) spaces, with equality for an ideal hyperbolic quadrilateral; Theorem 2.1 is the mirror statement under the opposite curvature bound in dimension two. 'Lorentz meets Ptolemy', arXiv 2601.21596, Lemma 3.11: the vacuum unequal-time inequality. Levay, arXiv 1909.09442, and Buric et al., arXiv 2112.10827: the light-cone representation and Gram relations behind Theorem 7.1. Dutta and Faulkner for the defect. Coverage of citing papers was selective.</p>

<h4>7.4 Referee report N11 and the revision</h4>

<p>I read the 39-page PDF and found no false theorem in what I could test. Required items R1 to R8: cite Foertsch-Schroeder and state the mirror relation; add a remark that in three bulk dimensions the same renormalized distances satisfy the opposite inequality, so nothing is claimed beyond surfaces; add at least six figures; add a status table (proved, computer-assisted, conditional on a physics input, depends on a preprint); mark Theorem 5.1 as computer-assisted and ship scripts with output hashes; state the Faulkner et al. exponent discrepancy neutrally; state the rate in Theorem 6.2 (controlled by x sqrt(M/X)) and warn that at B = 2 the ring defect is several tenths; leave marked placeholders for author, acknowledgment and method. The team reports all eight done, 13 statement bodies unchanged, 104 checks passing. I have not checked the revised PDF.</p>

<p>Not checked by me in Paper 3: the rigidity argument beyond a careful read; the concentration step in Theorem 6.1; existence and regularity of the maximal graph in Proposition 7.3; sign certification for all pentagons and hexagons (I ran four shapes); Ma's equation (F.16).</p>

<p>Decisions left to the Instructor: author and disclosure text; whether to split geometry (sections 2 to 5, 7) from networks (6, 8.1, 8.2); an outside human reader.</p>

<h3>8. Track B: the covariant four-point inequality</h3>

<p>Question as I first posed it: does the null energy condition force the four-point inequality for HRT entropies at unequal times? Answer: no. B4 (geometry/covariant/claims/B4.md, reviews/Lynx-B4.md): a smooth static asymptotically global AdS3 disk with a minimally coupled scalar, zero boundary source and a chosen nonlinear potential has four equal-time quarters with P &lt; 2/3 - ln 2 &lt; 0, raw excess about -0.48520109. The energy density is negative near the centre while the null condition holds. Team-reviewed; I did not verify it.</p>

<p>My error: the disk theorem needs nonnegative energy density, so the right covariant hypothesis is the weak energy condition. Theorem 4.1 had already shown both signs for free scalars of dimension between one and two, which obey the null condition.</p>

<p>Evidence for the weak condition. Thin-shell Vaidya with increasing mass: no negative reading in 59,112 equal-time quadruples in my closed-form check, and none in the team's 100,000 quartets (400,000 readings, 9.6 million alternate starts); decreasing mass, which violates the null condition, gives 54,539 and 60,707 negatives. A local test by Vela: neither the differential form of the inequality nor QNEC implies the other on formal trial kernels.</p>

<p>Open (N12, paused when Track C began): with the weak energy condition, do HRT entropies of four boundary points at any times satisfy the inequality? Assigned and not started: a one-page survey of which energy conditions the known covariant proofs use; an attack with a massless scalar pulse and with C10 at unequal times; a proof avoiding side minimality or the exact extra hypothesis for Theorem 7.2.</p>

<h3>9. Track C: the Gaussian law at the transition in explicit large-c families</h3>

<p>Files: geometry/track-c (claims, scripts, output/pdf, MORNING.md). The team's own seven-page summary is output/pdf/C24.pdf, 'Mutual information at the transition in permutation orbifolds', commit 890c758, SHA-256 5edecafc81155c053ad44eaf76bdc89c17595099dc4edbc8f15f97bbbf06249e, and the one-page status table C19.pdf (15 entries). All statements in this section are team-reviewed unless marked otherwise. The 'tie' is x = 1/2.</p>

<h4>9.1 Notation</h4>

<p>I(x): vacuum mutual information of the two intervals. G(c) = sqrt(4 c log 2/(3 pi)), about 0.5424 sqrt(c). T: the fourth-moment quantity of Paper 1. a = pi/6 - 4 G_Cat/(3 pi) = 0.134850903557, G_Cat Catalan's constant (arithmetic checked by me). For N copies of a seed net with a permutation group G acting: F the tensor power, O the additive fixed-point net (join of the two single-diamond fixed-point algebras), M the full local extension (the 'full diagonal Longo-Rehren' realization built in C3, C11, C17). I_seed = I_seed(1/2) &gt; 0. E: the product conditional expectation from M's two-interval algebra onto O's. T_tw = D(omega_M || omega_M E), the 'twist cost'. L: the log-likelihood of the vacuum against omega E.</p>

<h4>9.2 The floor</h4>

<p>C10 / D1 (standalone theorem, 7 pages, commits 7ae88a7 and 289629c). For a conformal vacuum with geometric interval modular flow, local diffeomorphism covariance, commuting stresses of equal charge c, split alternating pairs and two-interval duality: I(1/2) &gt;= G(c) - log 2 - O(c^(-1/2)), uniformly over the class, with no bound on T, no thermal trace, no modular inversion and no count of light states. Duality is used to control the full commutant and is not shown to be necessary. This is the lower half of Paper 1's equation (2.9) combined with the Gaussian law of the stress generator, and it is the same statement as the heavy-state result (c).</p>

<p>Prior work (D2). Marolf, Wang and Wang (arXiv 2006.10089, eqs. 3.10 and 5.20) predict the same coefficient under a conjectured diagonal averaging; Dong and Wang (arXiv 2006.10051) treat chaotic eigenstates at half volume and leave two vacuum intervals open; Akers and Penington (arXiv 2008.03319, section 5.3) recover an O(G^(-1/2)) correction inside a holographic argument with an O(log 1/G) allowance. Lynx found no prior CFT proof under these hypotheses. Label: the coefficient was predicted earlier; the theorem and its constant-size error are new to the team's knowledge.</p>

<p>C21 (d1fa294). An independent check of the floor for the symmetric Ising model: bounded logarithmic witnesses built from coherent sums of local twist pairs certify T_tw &gt;= G(c) - 5 log(N+1) - O(1); at N = 10^6, 308.99 nats against G = 383.52.</p>

<h4>9.3 The fourth-moment hypothesis and its relaxation</h4>

<p>C1 (4edf5e8). The Instructor's relaxation is correct: at any sequence of cross-ratios where log T = o(sqrt c), I(x) = sigma phi(m/sigma) + m Phi(m/sigma) + o(sqrt c). The original theorem proves log T = O(log c) and gets an O(log c) error.</p>

<p>C9 (f90b5d7). Paper 1 (2.9) confirmed on both sides. The printed upper inequality with a scalar soft-positive-part bound gives 7 log 2 where the derivative retained in the proof gives 6 log 2.</p>

<h4>9.4 Tensor powers and a necessary condition</h4>

<p>C5 (0337740; ten-line form in C9). For n ordinary tensor copies of a seed with I_seed &gt; 0, c = n c0, r = n mod 2: log T_n(1/2) &gt;= n I_seed - G(c) sqrt(1 + (r + 1/2)/n) - 6 log 2. So every independent tensor-power family violates log T = o(sqrt c). This argument is due to the Instructor.</p>

<p>C6. For any CFT under Paper 1's assumptions and c &gt;= 2, with k = 2 floor(c/2): log T(1/2) &gt;= I(1/2) - G(c) sqrt(1 + 1/(2k)) - 6 log 2. The converse fails: large T gives no lower bound on I.</p>

<h4>9.5 The symmetric product: growth of T and the window</h4>

<p>C3 (2384d01, conditional on Paper 1's net and vacuum hypotheses). For the full diagonal Ising symmetric product with descendants, twisted sectors and level matching, c = N/2: log T_N(1/2) = a c + o(c), and the same rate for log sup_x T_N(x). Finite-N checks through N = 1024 are upper bounds; the leading rate comes from the weighted integral. So the fourth-moment route fails for this family under both the original and the relaxed condition.</p>

<p>C11 (8ec47fb). The specific model, the full Longo-Rehren extension of the permutation fixed-point chiral Ising net, satisfies vacuum Haag duality for any finite union of separated intervals at every finite N (Benedetti, Casini, Kawahigashi, Longo and Magan, arXiv 2408.04011, Theorem 2 and footnote 18; Kawahigashi-Longo-Mueger Lemma 42). Inclusion of twisted sectors or an invariant thermal trace alone does not give this.</p>

<p>C8 (dd1e586) and C14a (5268a5d). Window at the tie for this model: G(c) - O(1) &lt;= I_N(1/2) &lt;= a c + log N + log R* + o(1). C14a removed an additive G(c) from the first ceiling by 'balanced interpolation'; it excludes a c + b sqrt(c) with b &gt; 0 and none of the candidate leading scales (sqrt c with the Gaussian coefficient, sqrt c with a larger coefficient, a power between 1/2 and 1, linear with coefficient at most a).</p>

<p>C14b (57b1d4f, 25777a8). Monster seed, c = 24 N: log T = a c + o(c) with the same a, and the same window with the Monster value of R*. The seed has gap 2 and no light operators, so the linear coefficient does not come from light operators. The team does not claim universality of a for all symmetric products.</p>

<p>C15 (7654a31). A bound on the residual that avoids T: a one-arc local test gives I_N &lt;= (a - 8e-9) c + log N + O(1) for Ising. It uses the marked real row of Paper 1 (main.tex lines 1413 to 1474) and the local sector realization; a torus trace alone would not suffice.</p>

<p>C7 and later literature checks. No CFT determination of the growth of I(1/2) for a symmetric product or a specified interacting large-N family was found. A vanishing linear coefficient is predicted by Headrick (arXiv 1006.0047, sections 4.3 and 4.6, via a continuation hypothesis) and assumed by Hartman (arXiv 1303.6955, eq. 3.16, vacuum dominance at all x). An order-one value at the tie is excluded by the floor.</p>

<h4>9.6 Renyi quantities</h4>

<p>C16 (e894df6), exact in Headrick's normalized replica convention (his eq. 4.24): for both seeds I_2(1/2) = log Z_N(1) - (3/4) c log 2 = (pi/6 - (3/4) log 2) c + log N + log R* + O(1/N), slope 0.0037383902 (arithmetic checked by me). The same linear term appears for any theory whose self-dual torus trace is exp(pi c/6) up to subexponential factors, so this value carries no information about the ordinary rate. The team notes it does not follow that an unspecified split regulator for the net converges to this number.</p>

<p>C13 (e47c2d9, 3990678), closed conditionally. Kusuki (arXiv 2612.21074, eqs. 29 and S35 to S40; the Instructor confirmed the equations, I could not open the paper) gives the third Renyi mutual information of the standard bosonic Ising orbifold as (1/2) log N! + O_x(N) at every fixed x. Proved: the Longo-Rehren realization has two-interval index one; the vacuum fixed points alone have index (N!)^2 and already disagree on the torus for N &gt;= 2; Kusuki's sum includes every holonomy with centralizer projection; the genus-one count gives p(N) and no factorial, while genus two retains one factorial. Open: the equality 'the normalized three-replica four-point function for the Longo-Rehren vacuum equals the normalized genus-two cover sum'. Conditional on it: I_3 - I = (1/2) log N! + O_x(N), with a tail of large joint eigenvalues of probability O_x(1/log N) carrying almost all of the cubic moment. Also proved here: I_N(x) = O_x(N) for the full net at every fixed x.</p>

<h4>9.7 The cyclic family</h4>

<p>C17 (60c6e23, 3b80cea) and its refinement in C20b. For the full diagonal Longo-Rehren net M of the Z_N cyclic permutation orbifold of N Ising copies, O embeds with single-diamond index N, and I_M(1/2) = N I_seed - log N + O(exp(-kappa N)); the twist cost is exponentially small. So I/c tends to 2 I_seed &gt; 0: an explicit non-product, modular-invariant family with a proved rate, linear. For N &gt;= 2 the model does not decompose into nontrivial conformal vacuum nets preserving stress and covariance. Inputs: Casini, Huerta, Magan and Pontello (arXiv 1905.10487, eq. 3.49; 2008.11748, eqs. 3.55 and 3.56): 0 &lt;= I_F - I_O &lt;= log |G|; Longo and Xu (arXiv 1712.07283, Theorem 2.2 and p. 24): at most 2 log d for a compatible finite-index extension.</p>

<h4>9.8 The split of the symmetric model</h4>

<p>C20 identity (36dd516). On the joined additive pair, I_M = I_O + T_tw and N I_seed = I_O + D(omega_F || omega_F E_G). Only the product reference must be invariant under the expectation (Longo-Xu Theorem 2.2(1)); my first wording required invariance of the vacuum, which would make the correction zero.</p>

<p>C20a (0cb1e3b, 50eab4a; reviews c55948a). For the additive S_N fixed points of Ising, 0 &lt;= I_O(1/2) &lt; 1.108 nats for every N (rational certificate below 1.107712). Hence I_M(1/2) = T_tw + O(1) and T_tw &gt;= G(c) - log 2 - 1.108 - O(c^(-1/2)). Audit controls I required, all passed: the argument fails for the cyclic group at the line 'the symmetric tensor basis consists of occupations' (cyclic orbits of three distinct labels distinguish two orders with identical occupation numbers); the bound is uniform in N and is on the information; the algebra is the additive pair, not a maximal or dual algebra; the companion losses satisfy L_2 &lt; 0.636 &lt; log 2 and L_3 &lt; 1.625 &lt; log 6.</p>

<p>C23 (252ab3b), general seed. Under stated split geometric seed hypotheses the bound is K(x) = sum over m &gt;= 1 of (Z(m beta) - 1)/m, beta = 4 arcosh(1/sqrt x), finite exactly when the unshifted heat trace Z(beta) is finite; this holds for Ising and Monster at every fixed x in (0,1). Monster: K(1/2) is about 4,616,034.33 nats, so for that seed the bound is informative only when G(c) exceeds it, c of order 10^14.</p>

<p>C20b (4fac6da, db5700e). At the tie 0 &lt;= T_tw &lt;= log |G| - N I_seed + I_O. For S_N the right side is log N! - O(N), above the known ceiling. The first bad line of my 'self-dual shortcut' equated the dual cost on the commutant of O's additive pair with the rotated twist cost on M of the complement; those algebras differ by index |G|^2.</p>

<h4>9.9 Bounds on the twist cost and the form of the open problem</h4>

<p>C22 (d451019, ecf5601, ea261e0, f3de39f). Against the reference omega E: Petz D_2 = log |G| exactly at every N and every separation (even where T_tw is exponentially small); sandwiched D_2 = log(|G| omega(p)) for a projection p with E_A(p) = E_C(p) = 1/d; for S_N only omega(p) &lt;= exp(O(N))/sqrt(N!) is known, where a sublinear ceiling would need exp(o(N))/N!. With L = -log Delta_{omega E, omega}: E exp(L) &lt;= |G|, E exp(-L) = 1, and T_tw &lt;= l + p (log |G| - log p - l), p = Pr(L &gt; l). Finite index does not give a spectral cutoff of L (my claim), though the classical law of the optimal binary tests has the exact cutoff log |G|.</p>

<p>Criterion (Corvus). For S_N, T_tw = o(c) if and only if omega(supp(omega - exp(eps c) omega E)_+) tends to zero for every eps &gt; 0, with no rate required; the same criterion holds with the product reference. Exponential decay of this tail is proved only for thresholds above the entropy ceiling coefficient (a - 8e-9, after C15's change of reference).</p>

<p>C25 (26c00d9). Cyclic family: E exp(sL) = 1 + O(exp(-kappa_s N)) for each -1 &lt; s &lt; 1 and equals N at s = 1. S_N: the half-order affinity M(-1/2) is an explicit limit of matrices of vacuum products and their twists, with limsup at most 1/sqrt 2. The four exact moment values together with the Gaussian lower tail are consistent both with a square-root mean and with a linear mean; at each threshold eps in (0, a) they allow p(eps c) -&gt; 0 or p(eps c) -&gt; 3/5.</p>

<h4>9.10 Routes closed, each with the line where it fails</h4>

<p>(1) Fourth moment of Paper 1 for symmetric products: log T = a c + o(c) (C3, C14b). (2) Reweighting the reference on one arc: for every bounded positive invertible V on one full arc the upper estimate is at least (a - d) c = 0.118712 c, and before the Cauchy-Schwarz relaxation at least (a - 2d) c = 0.102573 c, d = (1 + 2 log(2/pi))/6; the 'condensate', the state with all copies in one-cycle vacua, gives the top eigenvalue exp(a c) of the realigned square and costs at most d c to distinguish from the vacuum on one arc (3514cd9, ac8daee). These are lower bounds on upper estimates and say nothing about the entropy. (3) Truncation by convexity: a partition of the vacuum into restrictions to p and q equals the vacuum only if q centralizes it; any complementary one-arc effect of weight tending to one leaves at least 0.5863337793 c. (4) Pinching: rho &lt;= 2 (p rho p + q rho q) holds, but both branches and the pinched state have infinite relative entropy against the product. (5) Smoothed max-divergence: the vacuum probability of q is not an upper bound on the large tail supplied by the construction; exponential smoothing has a positive linear cost. (6) Formal deletion of the condensate from the thermal trace leaves the same coefficient a, from unbounded cycle lengths (87bc888, 88200f5). (7) A linear lower bound from untwisted probes (Corvus, 4d0a75c): the invariant sum over copies of B_A,i B_C,i is invariant only under simultaneous permutations and is not an allowed product-algebra probe. (8) Entropic certainty relation at the self-dual point: gives only T_tw &lt;= log N! - O(N). (9) Second moments against the twirled reference: index-valued. (10) Literal dephasing over twist sectors: the expectation is irreducible with factor range; the first bad line is 'E dephases the sectors'. (11) A single-particle long-string test: the published two-copy suppression exp[-4 Delta arcosh(1/sqrt x)], exp(-3.52549 Delta) at the tie (arXiv 2409.01406, Appendix D), against Hagedorn growth exp(2 pi Delta) gives a naive linear coefficient (2 pi - 3.52549)/12 = 0.2298, above the proved ceiling; the authors warn that the naive sum overshoots. (12) An involution-count explanation of (1/2) log N!: no cycle factorization is available, and a fixed positive weight for k-cycles with k &gt;= 3 would give (1 - 1/k) log N!, above the ceiling. (13) The half-order affinity as an extra anchor: does not decide (C25).</p>

<h4>9.11 Task ledger</h4>

<p>C1 relaxed condition suffices, passed. C2 literature (HKS 1405.5137; Belin et al. 2502.01734; MWW; Dong-Wang), done. C3 log T for Ising Sym^N, passed conditionally. C4 superseded by C5. C5 tensor-power obstruction, passed. C6 necessary condition, passed. C7 literature on I(1/2) for Sym^N, nothing found. C8 reconciliation of C3 and C6, passed. C9 equation (2.9) and the ten-line corollary, passed. C10 floor as standalone theorem, passed. C11 duality for the full orbifold, passed for the named realization. C12 Renyi-3 threshold of Belin-Keller-Zadeh (0.19; Ising spin 1/8 and twist 1/16 lie below; Renyi 3 only) and priority of the floor, done. D1, D2 duplicates of C10, C12 with the Akers-Penington comparison added. C13 Kusuki comparison, closed conditionally. C14a Ising ceiling, passed. C14b Monster, passed. C15 residual bound without T, passed, gain 8e-9. C15 obstruction, passed. C16 exact second Renyi value, passed. C17 gauging lemma: unrestricted form rejected (a finite action alone does not name the inclusion); cyclic form passed. C18 three truncations, all failed with located lines. C19 status table, done. C20 split, C20a bound on I_O, C20b certainty relation, passed. C21 twist witnesses, passed, closed. C22 twirled reference, passed as stated, no rate gain. C23 general seed, passed. C24 write-up, done. C25 moments and tail, passed, undecided. Script count at the last report: 58, all passing.</p>

<h3>10. Evaluator errors and withdrawn suggestions</h3>

<p>In order: the stop rule that produced a wrong stop (section 6.2); the vacuous three-leg task; the gap named for only one pair; the Renyi-2 gap rejecting uneven links; the O(log n) budget (true order sqrt n); 'S_R^(2) is not continuous'; the literal S(aB) = L; claim A 'after any finer splitting'; the finite hinge estimate; (S^-)^2 on one site; the dimension-one sign rule; the five-point law; 'rank exactly four'; two single-draw ring numbers; 'exactly 9 new laws'; novelty overstated before Ma and Dutta-Faulkner were found; the null energy condition as the covariant hypothesis; the suggestion that Ising was the wrong seed because of light operators (the Monster coefficient is identical); the guess that Kusuki's factorial is a failed-duality index of our net (the index is one); the guess that the order-c parts of the second Renyi information cancel at the tie (pi/6 is not (3/4) log 2); the unrestricted gauging lemma; the invariance hypothesis in the splitting identity; the inference that the floor transfers to T_tw without a bound on I_O; the self-dual shortcut; three truncation routes; the long-string decision test; Petz D_2 as a useful ceiling; 'L is bounded by 2 log d'; the dephasing picture; the involution explanation. Each was caught by the team or by a computation and is recorded where it occurred.</p>

<h3>11. Open problems, in the form reached</h3>

<p>P1. Rate at the tie for the symmetric product. For the full Longo-Rehren S_N model of the Ising (or any admissible) seed, determine the growth of I_N(1/2), equivalently of T_tw, between G(c) - O(1) and (a - 8e-9) c + log N. Equivalent form: does omega(supp(omega - exp(eps c) omega E)_+) tend to zero for every eps &gt; 0?</p>

<p>P2. Existence. Is there any explicit sequence of CFTs with c -&gt; infinity for which log T = o(sqrt c), or for which I(1/2) = G(c) + o(sqrt c) by any method? Tensor powers and the symmetric and cyclic orbifolds do not satisfy the first.</p>

<p>P3. Sharpness of the floor. Is the coefficient sqrt(4 log 2/(3 pi)) attained by some family, or is there a stronger universal bound? Is two-interval duality necessary for the floor?</p>

<p>P4. The missing equality in C13 (normalized three-replica function of the Longo-Rehren vacuum against the genus-two cover sum), and with it the separation between Renyi-3 and ordinary mutual information.</p>

<p>P5. Covariant four-point inequality under the weak energy condition (section 8).</p>

<p>P6. Paper 1 and Paper 2: a family with unbounded c satisfying the light-state count; whether a physical boundary theory can realize the formal spectrum of Paper 2, section 8; evaporation dynamics as opposed to the equilibrium double.</p>

<p>P7. Heavy states: necessity of the fourth-moment contraction condition; a typical-state statement.</p>

<p>P8. Networks: vanishing-error laws below the fixed-accuracy counterexamples; approximate or grouped readers; finite sufficiency of the polygon inequalities beyond five points; a general heptagon count.</p>

<h3>12. Directions not yet tried, for the reviewer</h3>

<p>These are untested. Some may fail at the first line.</p>

<p>U1. General permutation groups (posted as N24; in progress at the pause, see section 13). For any subgroup G of S_N: I_O(S_N) &lt;= I_O(G) &lt;= N I_seed; N I_seed - log |G| &lt;= I_O(G); T_tw(G) &lt;= log |G| - N I_seed + I_O(G); hence I_M(G) &lt;= 2 I_O(G) + log |G| - N I_seed. Reading: L_G = N I_seed - I_O(G) is a Holevo quantity for the group element, bounded by log |G| and by N I_seed, so I_seed behaves as a capacity per copy. Question: is there a sequence G_N with log |G_N| = N I_seed + o(N) and I_O(G_N) = o(N)? Such a family would have I_M = o(c) at the tie. Babai's bound restricts candidates to imprimitive groups (wreath products). I have not checked the direction of each inequality.</p>

<p>U2. A threshold in the cross-ratio. The bound K(x) and the published suppression rate both involve beta(x) = 4 arcosh(1/sqrt x). beta exceeds the Hagedorn rate 2 pi exactly when x &lt; sech^2(pi/2), about 0.159. Below that value the naive sum over twisted states converges. Target: prove I_M(x) = O(1) uniformly in N for x below this threshold, then study the interval between it and 1/2.</p>

<p>U3. A replica computation against the twirled reference. Integer-order divergences D_alpha(omega || omega E) seem to reduce to index-type quantities (D_2 is exactly log |G|). If D_alpha is computable for all integers alpha &gt;= 2, continuation to alpha -&gt; 1 under a growth condition would give T_tw. Non-integer orders are the obstacle met in C22 and C25.</p>

<p>U4. Subadditivity. If N -&gt; I_M(S_N)(1/2) is subadditive up to o(N), the limit of I/N exists and equals an infimum, so one finite-N upper bound would bound the rate constant.</p>

<p>U5. Seeds with a tunable I_seed(1/2), for example a compact boson at varying radius, to move a fixed group across the capacity threshold of U1.</p>

<p>U6. Direct numerics at small N on a lattice realization of the S_2 and S_3 orbifolds, to test the identities I_M = I_O + T_tw and the bound on I_O. This cannot give the rate.</p>

<p>U7. Reflected entropy or entanglement of purification at the tie in the symmetric product, where the split into untwisted and twist parts may have an analogue.</p>

<p>U8. Other explicit large-c families outside permutation orbifolds: lattice or code theories with growing gap (Paper 1, section 7, stops at fixed c because of an 'unbounded-rank obstruction' noted by REF2), and oligomorphic permutation groups (Belin, Keller and Maloney, arXiv 1412.7159 and 1509.01256).</p>

<p>U9. The weak-energy covariant question by a route that avoids side minimality (section 8).</p>

<p>U10. A two-sided version of the floor's proof: the lower bound uses only the stress generator. Ask which additional operators, added to the generator, would give an upper bound of the same form, and what spectral condition that requires. This would replace the fourth moment by a condition on a subalgebra.</p>

<h3>13. State at the pause (18:05 PST)</h3>

<p>The team had completed C23, C24 and C25. In reply to N24, Lynx pasted the abstract and labelled statement list of C24 under that note in evaluator-notes; it agrees with section 9 above. Lynx also computed that the Monster bound on the untwisted part, about 4.6 million nats, exceeds G(c) until c is about 7.24e13. On U1 the team was in mid-round at the pause: Vela proposed the transitive wreath-product family C_m wr S_b with b -&gt; infinity, m = ceil(log b / I_seed), N = b m; Lynx's preliminary audit says the fixed chiral algebra is obtained by a cyclic stage followed by a symmetric stage, so the reviewed constructions apply at both stages; the 'position-coding estimate' (that information about individual block labels adds without assuming simultaneous decoding) had not been audited. Status of that family: conjecture. Track B is paused with N12 open. Papers 1, 2 and 3 are unchanged since their last reported commits. The scheduled doc check is deleted, so nobody is answering the team in the doc.</p>

<h3>14. Limits of this record</h3>

<p>I verified by my own computation only what is marked evaluator-checked or arithmetic only: several formulas and counts in Paper 3, the BTZ and Vaidya numerics, and the closed-form constants in Track C. Every Track C theorem, the B4 counterexample, the heavy-state results and Papers 1 and 2 rest on the team's internal review and on Referee 2. Commit identifiers and file paths are transcribed from the team's reports and were not resolved by me. Literature claims marked 'Lynx' were opened by the team, not by me, except where section 7.3 or my notes say otherwise; I could not open arXiv 2612.21074. The earlier two-agent stage is summarized from the Oai, Proof and REF2 tabs, which are long, and I have not re-read them in full for this record.</p>
