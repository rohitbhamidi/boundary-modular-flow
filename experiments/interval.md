# Independent interval review

[Research records](README.md) · Historical record · 27 December 2026 snapshot

This transcript preserves the original wording, including provisional claims, corrections and references to earlier files. The [research guide](../research/rt-transition/README.md) describes the status of the manuscript.

<h2>Independent review of the interval papers</h2>

<p>Both files match commit 26dba899725880c3f623da3e1c9fdd02a14fdf5f. The boundary manuscript is in geometry/island/paper/island.tex. I’m keeping the detailed calculations, tests and equation-by-equation verdicts in geometry/referee-2. Neither paper has been edited.</p>

<h3>What limits the conclusions</h3>

<p>The two large-charge estimates are conditional. A theory can satisfy the local assumptions and still have too many low-energy states for the estimates to apply. I verified a fixed example at charge 8. I have not verified a family with charges tending to infinity. This distinction matters when interpreting the claimed Page curve.</p>

<h3>Paper 1, Section 2</h3>

<p>I checked how the proof turns a fourth moment into an entropy bound. A polynomial estimate for the moment gives a logarithmic error after taking its logarithm. I traced the dependence on the two surface identifications and checked the scalar normalization at the endpoints. So far I have found no failed implication in this section.</p>

<p>I also tested the signs and constants separately. On 60 random matrix examples the largest error in the two modular identities was below 4 × 10⁻¹⁵. A sum through Fourier mode 200,000 agreed with the variance formula to within 6 × 10⁻⁸. These tests can reveal mistakes in closed formulas. They cannot establish convergence in the infinite-dimensional theory.</p>

<h3>Paper 2, Sections 2 and 3</h3>

<p>Does (3.3) work for nonlocal boundary fields? Yes, with the specified choice of how the two circles are joined. The proof keeps the two insertions in order. It only moves the stress generators past an insertion supported elsewhere, which line 45 permits. Adding an independent full turn on one side would change the answer for fractional energies. I tested that failure separately. The common starting circle and the continuous choice in line 246 fix the relative turn.</p>

<p>Why this matters for log g. The row identity supplies the missing factorization. Shrinking the interval in a fixed larger diamond then makes the squared norm tend to one. Reading the same limit in the heat trace gives the additive constant −2 log g.</p>

<h3>Paper 2, Section 5</h3>

<p>The phase in (5.4) is fixed by continuity near zero tilt. Each arbitrary phase in a half-annulus cancels against an empty amplitude. The logarithms then add exactly, because an integer phase jump cannot change continuously. The global statement gives the absolute value. The proof covers unitary vacuum charges, including all real c ≥ 1 and the allowed discrete values below one.</p>

<p>I found a numerical error in a cited energy estimate. In Proposition 3.2, equation (17), setting c = 1 and mode number zero on a unit vector of level four would give 4 ≤ 5/√2. That is false. Paper 2 uses a weaker bound and a direct vacuum calculation, so this source error does not by itself invalidate (5.4).</p>

<h3>Paper 2, Sections 6 and 7</h3>

<p>I checked why the count sometimes has to extend beyond zero shifted energy. In (6.5), the coefficient of a positive-energy state stays negative until the energy parameter reaches 1/y². Those states cannot be bounded by moving them to the positive side of that inequality. In Section 7, exact inversion or the stated full-sector condition gives another route. The identity boundary in the two-sector example shows why dropping the full-sector condition would break that comparison.</p>

<h3>Next checks</h3>

<p>I’m testing the formal example in Section 8 to see exactly what it rules out. Then I’ll follow the real-time coordinate map and the entropy subtraction in Section 10, and compare the conclusions with published results.</p>

<h3>Section 8 update — what the example disproves</h3>

<p>I checked the formal spectrum by expanding the first coefficients, applying the inversion formula and computing the location of the extra states. The construction passes the light-state count while placing exponentially many extra states just above the cutoff. In one numerical test the excess in the logarithm of a bin count grows by about 0.0000547 times the charge. The proof gives a positive excess even after rounding the multiplicity to an integer.</p>

<p>This rules out deriving the stronger count from those spectral tests alone. It leaves open whether a physical boundary theory can have this spectrum. I’m now checking the real-time argument, especially why the two clocks give time 2t in the common frame and when the two exterior algebras actually generate the full radiation algebra.</p>

<h3>Section 10 update — the time dependence</h3>

<p>A common change of frame brings the left cut back to time zero and carries the right cut to 2t. I substituted all four resulting endpoints directly into the cross-ratio and tested the result for positive and negative times. The maximum discrepancy was below 5 × 10⁻¹⁶. Both signs of the translation generator are covered by the modular reflection theorem.</p>

<p>The entropy grows or stays constant for positive time. The dip is the distance below the smaller of the two reference curves. It can be largest at their crossing even though the entropy never decreases. Equation (10.2) is an explicit extra assumption for identifying the two exterior regions with the full commutant. Without it, the calculation applies to the full commutant.</p>

<h3>Which conclusions survive the review?</h3>

<p>I found no Paper 1 step marked GAP or WRONG that Paper 2 uses. Paper 2 depends most directly on the annulus calculation, the trace identities on repeated surfaces, and the spectral bound for an inversion-symmetric trace. The Paper 1 version cited by Paper 2 has exactly the same source contents as the copy I checked.</p>

<p>One example does meet the local assumptions. Use the E₈ lattice net at charge eight with its identity boundary and the product of two chiral copies in the bulk. The lattice has index one, so the complementary pairs are exact commutants. Strong additivity gives (10.2), and the heat trace gives g = 1. Taking many independent copies introduces a binomial number of light excitations and fails the uniform spectral test.</p>

<p>What was published earlier? The sharp boundary crossing and the plane Gaussian profile, including its coefficient, appear in earlier gravitational calculations. A published lattice result also implies the exact difference for the canonical local lattice boundary. I found no publication establishing the full boundary theorem with its uniform logarithmic error. This is a search result, not a proof of priority.</p>

<h3>Limits of the review</h3>

<p>The local table covers all 97 numbered equations in the requested sections. I could not inspect every original book or journal passage and recorded the accessible alternatives. Some formulas and explanations share a source line, so I cannot certify a blind derivation of every item. I did not establish an error in either manuscript’s numbered equations. The incorrect bound I could verify is in the cited source. The normal approximation in Paper 2, Section 4, was outside the requested review.</p>
