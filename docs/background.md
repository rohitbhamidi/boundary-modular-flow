# From two intervals to a transition

What would an observer confined to one part of a quantum system learn about a second, separated part? In the vacuum of a two-dimensional conformal field theory, the positions of four endpoints reduce to a single parameter. This makes two intervals a useful place to compare a calculation using gravitational areas with one using only the state of the boundary theory.

The [manuscript guide](../research/rt-transition/README.md) gives the hypotheses and precise claims. The opening sections here introduce the established framework. The final section explains where the project adds a spectral hypothesis.

## Entanglement and total correlations

A bipartite pure state is entangled if it cannot be written as a product. In a finite tensor product, a state with density matrix $\rho$ restricts to a region $A$ by the partial trace $\rho_A=\operatorname{Tr}_{A^c}\rho$. This is the unique density matrix reproducing all expectation values of observables in $A$. The von Neumann entropy is

$$
S(A)=-\operatorname{Tr}(\rho_A\log\rho_A).
$$

Use natural logarithms, with $0\log 0=0$. A pure global state has zero entropy, yet its restriction can have positive entropy. For two separated regions $A,C$, the reduced state on their union generally has correlations of both quantum and classical origin. Their mutual information measures the total

$$
I(A:C)=S(A)+S(C)-S(AC)
      =D_{\mathrm{rel}}(\rho_{AC}\Vert\rho_A\otimes\rho_C).
$$

Here $AC$ denotes the union. For density matrices, $D_{\mathrm{rel}}(\rho\Vert\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)$ when the support of $\rho$ lies in that of $\sigma$, and is infinite otherwise. The equality follows by tracing the two terms of the logarithm of the tensor product against the corresponding marginals.

For a maximally entangled pair of qubits the two marginal entropies are each $\log 2$ and $I=2\log 2$. For an equal classical mixture of the outcomes $00$ and $11$, the marginal entropies are unchanged but the joint entropy is $\log 2$, so $I=\log 2$. This distinction matters when interpreting a prediction for $I$ as a statement about entanglement.

## The continuum and modular flow

A **conformal net** assigns a von Neumann algebra of observables to each region, compatibly with inclusion, spacelike commutativity and conformal transformations. A von Neumann algebra is a weakly closed unital algebra of bounded operators closed under adjoints. Its commutant consists of the operators commuting with every observable in it. A factor has scalar center.

In quantum field theory, local algebras can be of type III. There need be no ordinary local density matrix and no separately finite interval entropy. [Araki's relative entropy](https://doi.org/10.2977/prims/1195191148) extends the comparison of states using modular operators. For disjoint intervals the split property gives a normal tensor-product description of their joined algebra. It allows the state with the same one-interval marginals but no correlations to be used as a reference. The manuscript argues for this step using the full thermal trace in §1.2.

For a cyclic and separating vector $\Omega$ and algebra $\mathcal M$, close the antilinear map $a\Omega\mapsto a^*\Omega$ and write its polar decomposition as $J\Delta_{\Omega}^{1/2}$. Tomita–Takesaki theory gives $J\mathcal M J=\mathcal M'$ and the modular automorphisms

$$
\sigma_t(a)=\Delta_{\Omega}^{it} a\Delta_{\Omega}^{-it},\qquad t\in\mathbb R .
$$

For a faithful density matrix this acts as $a\mapsto\rho^{it}a\rho^{-it}$. With $K=-\log\rho$, this convention gives $e^{-itK}a e^{itK}$. Modular time is fixed by the state and algebra. It need not coincide with physical time. See [Hiai's lectures](https://arxiv.org/abs/2004.02383) and [Brunetti, Guido and Longo](https://arxiv.org/abs/funct-an/9302008) for the operator theory and geometric action in conformal field theory.

In the manuscript the vacuum flow of a single interval acts geometrically. In a line chart on $(a,b)$ it translates the coordinate $\log[(u-a)/(b-u)]$ at speed $2\pi$, with sign fixed by the action and orientation. The boundary calculation uses alternating flows on four arcs. It does **not** assume that the vacuum modular flow of their disconnected union has this simple form.

## One cross-ratio and two products

In cyclic order let $A=(1,2)$, $B=(2,3)$, $C=(3,4)$ and $D=(4,1)$. Write $\ell_{ij}$ for the chord length between the marked points. Conformal invariance leaves the cross-ratio

$$
x=\frac{\ell_{12}\ell_{34}}{\ell_{13}\ell_{24}},\qquad
1-x=\frac{\ell_{23}\ell_{41}}{\ell_{13}\ell_{24}}.
$$

The second identity follows from Ptolemy's theorem. Exchanging the two opposing pairs sends $x$ to $1-x$. Small $x$ corresponds to widely separated intervals in a suitable conformal frame.

Let $P$ be the product of the vacuum marginals on $A,C$, and $Q$ the analogous product on $B,D$. The assumed equality $\mathcal A(AC)'=\mathcal A(BD)$ places these states on mutually commuting, complementary algebras. The paper studies the spatial log ratio $D=-\log\Delta(P\mid Q)$, where $D$ here is an operator, distinct from the fourth arc. In matrices the joint vector is a rectangular amplitude $M$ between the two sides. The relative operator sends a matrix $Y$ to $P YQ^{-1}$ on the relevant supports. In reference eigenbases the spectral values of $D$ are $\log(q_j/p_i)$, with probabilities $|M_{ij}|^2$. This explains both the sign and the vacuum average in §1.1.

## What the geometric answer predicts

The [Ryu–Takayanagi prescription](https://arxiv.org/abs/hep-th/0603001) assigns the leading entropy in a static semiclassical holographic setting to the area of the least-area homologous bulk surface anchored on the region's boundary, divided by $4G_N$ in units $\hbar=1$. On a time-symmetric slice of the vacuum in three-dimensional anti-de Sitter space, the candidates for two intervals are pairs of geodesics. Their endpoint pairings are $(12,34)$ and $(23,41)$.

The vacuum single-interval entropy has logarithmic length dependence with coefficient $c/3$ for equal left and right central charges $c$ [as derived by Calabrese and Cardy](https://arxiv.org/abs/hep-th/0405152). Each endpoint occurs once in each pairing, so the same endpoint regulators cancel in the difference. Minimizing the two candidate sums gives

$$
I_{\mathrm{RT}}(A:C)=\left[\frac c3\log\frac{x}{1-x}\right]_+,
\qquad [u]_+=\max(u,0).
$$

For $x<1/2$ the separate geodesics dominate. For $x>1/2$ the alternative pairing encloses a connected region with $A$ and $C$. The domain of dependence of the enclosed bulk region is called the entanglement wedge. The change of connectivity gives the transition. The vanishing branch refers to the leading area term. Subleading correlations can survive. See [Headrick's two-interval analysis](https://arxiv.org/abs/1006.0047) and [Headrick, Hubeny, Lawrence and Rangamani on the entanglement wedge](https://arxiv.org/abs/1408.6300).

## What the boundary argument would add

In a two-dimensional conformal field theory the central charge fixes the normalization of stress-tensor fluctuations. In this project $c$ always denotes the charge of **each** chirality. The energy label $\Delta=L_0+\bar L_0$ of a state is its scaling dimension, distinct from the modular operator. A thermal trace over the circle weights these labels as $\exp[-2\pi y(\Delta-c/12)]$. The inversion $y\mapsto1/y$ exchanges cycles of the Euclidean torus. This use of the word *modular* concerns the torus geometry. The state-dependent flow above enters through sewing, the construction of that torus by identifying interval boundaries.

Large charge by itself leaves room for many low-energy states. Earlier approaches include [Hartman's conformal-block analysis](https://arxiv.org/abs/1303.6955) and [Hartman, Keller and Stoica's study of sparse spectra](https://arxiv.org/abs/1405.5137). The [specific cumulative bound](../research/rt-transition/README.md#spectral-hypothesis) in this project counts all states, including descendants. The arguments require the same constants along the family.

The manuscript proposes that the log ratio fluctuates around the geometric difference $m=(c/3)\log[x/(1-x)]$. Its standard deviation near the crossing is of order $\sqrt c$. A Gaussian with that mean and variance has a positive-part expectation that interpolates between the two branches. To turn that observation into an estimate of $I$, one also has to bound a fourth norm involving the **whole** spectrum. The light-state bound is used for this last task. The [limitations](limitations.md) explain why no application to an unbounded family follows from the fixed-charge examples alone.
