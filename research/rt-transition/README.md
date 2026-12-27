# The RT transition from boundary modular flow

[Read the 29-page manuscript](paper/rt-transition.pdf) · [Physics background](../../docs/background.md) · [Formal verification](../../docs/formal-verification.md) · [Section 2.3 correction](../../docs/failure-modes.md)

The manuscript credits **agent_oai and Catena**. The [working text](../../experiments/proof.md) and [second referee report](../../experiments/ref2.md) preserve the original discussion of the mathematics. This guide describes the claims in the paper and the scope of the supporting checks. All page references are to the PDF. The estimates use natural logarithms.

For two intervals in a vacuum, a classical area calculation switches abruptly between two ways to connect four endpoints. The paper asks what replaces this switch when quantum fluctuations matter. It approaches the problem by comparing two states built out of single-interval data. The key difficulty is to control the error made when replacing mutual information by a function of this comparison.

**Status.** The large-charge conclusion is conditional. No sequence of conformal nets satisfying all the assumptions at unbounded charge is established here. The [historical formal report](../../experiments/lean.md) covers selected parts of the argument. The [limitations](../../docs/limitations.md) identify outstanding questions, and the [reference audit](../../docs/reference-audit.md) gives alternate links for inaccessible publisher pages.

## Setup and conventions

The vacuum result on p. 1 assumes a unitary, local, bosonic, two-dimensional conformal net. The local algebras are factors. The vacuum is unique and cyclic, energy is positive, and the theory is diffeomorphism covariant. Two commuting stress tensors have equal charges $c_L=c_R=c>0$. Single intervals have geometric modular action and reflection. For cyclic arcs $A,B,C,D$ starting at $1,2,3,4$ the **two-interval duality** assumption is $\mathcal A(AC)'=\mathcal A(BD)$. Locality alone gives only an inclusion.

The chord lengths $\ell_{ij}$ give $x=\ell_{12}\ell_{34}/(\ell_{13}\ell_{24})$ with $0<x<1$. The dimension spectrum $\Delta=L_0+\bar L_0$ is discrete. Assume the ordinary trace over **all** states obeys

$$
Z(y)=\sum_i e^{-2\pi y(\Delta_i-c/12)}=Z(1/y)<\infty,\qquad y>0.
$$

Let $P,Q$ be the product states of the vacuum marginals on $AC,BD$, respectively. Write $D=-\log\Delta(P\mid Q)$ for the spatial log ratio, and $\langle\cdot\rangle$ for vacuum expectation. The fourth arc and the log ratio use the same letter in the paper. The operator $\Delta(P\mid Q)$ is distinct from the dimension spectrum.

## Dependency diagram

Arrows denote mathematical inputs. In particular, the mean in §5.1 enters the sewing normalization. The proof of that mean uses the domain and entropy facts in §1.2 and does not require the large-charge profile.

```mermaid
flowchart TD
  V["Vacuum net, duality and thermal trace"] --> N["§1.2 · Split products and domains"]
  N --> H["§2.2 · Holomorphic legs and fourth norm"]
  N --> M["§5.1 · Mean from crossing"]
  H --> E["§§1.3–1.5 · Residual bounds"]
  H --> S["§§2.1–2.6 · Sewing and both cover identities"]
  M --> S
  M --> G["§§5.2–5.3 · Variance and positive-part estimate"]
  L["Uniform light count"] --> B["§3 · All unit bins"]
  V --> B
  S --> T["§4 · Polynomial bound for T"]
  M --> T
  B --> T
  E --> F["§5.3 · Conditional profile"]
  T --> F
  G --> F
  R["§7 · Rational lattice construction"] --> X["Light count only at c = 16"]
```

The §6 applications have different hypotheses. The example at the bottom of the diagram has fixed charge and supplies no large-charge limit.

## Entropy at finite charge

**§§1.1–1.5, pp. 2–4, and §2.2, p. 6.** In the finite-dimensional model $M$ is a rectangular amplitude matrix of squared Frobenius norm one. In reference eigenbases on the supports, set $H_{ij}=M_{ij}/(p_i+q_j)^{1/4}$ and $T=\operatorname{Tr}[(H^*H)^2]$. For any positive normalized reference probabilities the finite residual is

$$
E=-\sum_{ij}|M_{ij}|^2\log(p_i+q_j)-S(MM^*).
$$

For the product marginals this yields the mutual-information formula below. The continuum claim uses the assumptions above, noncommutative $L^4$ in place of matrices, and $T=\lVert H\rVert_4^4$. It needs no sparseness assumption.

$$
I(A:C)=\langle\log(1+e^D)\rangle+E,\qquad
-\log 2\le E\le\log T+6\log 2.
$$

The argument constructs two analytic functions on strips of widths $1/4$ and $1/2$. The boundary estimates and inward derivatives give the constants by the three-lines theorem. Section 1.5 also gives a residual series with truncation error at most $2(2\lVert R\rVert_2+1)/\sqrt J$ after $J$ terms, where $R$ is the pairing tensor of §1.2.

**Verification boundary.** The historical S1 proof concerns the matrix inequality. The continuum domains, analytic strips and residual series still require the paper's arguments. The mutual-information interpretation requires the product specialization.

### A finite matrix check

The original [numerical script](verification/r3.py) draws complex rectangular amplitudes with each dimension between 1 and 6, masks entries randomly on alternate draws and samples independent positive reference probabilities. From the repository root, after setup, run `python3 research/rt-transition/verification/r3.py`.

In the release-preparation run with Python 3.13.0, NumPy 2.3.5 and seed 3, **39,464 of 40,000** draws survived the norm cutoff of $10^{-9}$. The minimum of $E+\log 2$ was $-4.44\times10^{-16}$, consistent with roundoff at the lower bound. The maximum of $E-\log T$ was $4.44\times10^{-15}$ against an allowance of $6\log 2\approx4.159$. The script prints extrema and does not assert a tolerance. It omits squared singular values at or below $10^{-14}$ when estimating entropy.

This sample uses different matrix shapes from the [second referee’s reported test](../../experiments/ref2.md). It cannot certify a bound in arbitrary dimension. As an exact check, $M=(1)$ and $p=q=(1)$ give $E=-\log 2$ and $T=1/2$.

## Four unequal flows

**§§2.1–2.6, pp. 5–12.** For real $t_j$ let $r_j=1/8+(-1)^{j+1}i t_j$ with $j=1,\ldots,4$. Define $k(t)=|\Gamma(1/8+it)|^2/[2\pi\Gamma(1/4)]$. Write $\mathcal E(r)$ for the sewing anomaly, called $E(r)$ in the paper, to distinguish it from the entropy residual. The proposed identification is

$$
T=\int_{\mathbb R^4}e^{2c\mathcal E(r)}Z(z(r))
       \prod_{j=1}^4 k(t_j)\,d^4t.
$$

Here $z$ is the marked torus period in the convention $\tau=iz$, with $\operatorname{Re}z>0$. Sewing glues the interval boundaries with their flow parameters fixed. For every positive integer $n$ the two transfer operators are claimed to have power traces $e^{2nc\mathcal E(r)}Z(nz)$ and $e^{2nc\mathcal E(r)}Z(n/z)$. The argument uses annulus propagation, bosonic spin to cancel opposite windings, and continuation from two real neighborhoods. One trace alone would not determine the higher powers.

**Verification boundary.** The [edge calculations](../../docs/failure-modes.md) test the revised coordinate formulas. The limiting seam regularity, normalization of the anomaly and analytic continuation of both families of traces require separate justification. The scalar formalization takes the torus identity as input.

## Spectral hypothesis

**Page 1 and §§3.1–3.7, pp. 12–16.** For $0\le t\le c/12$ define

$$
\mathcal L_c(t)=\frac{2c}{3}\int_{\sqrt{1-12t/c}}^1
  \operatorname{arsinh}\!\left(\sin\frac{\pi s}{2}\right)ds .
$$

Assume $\#\{i:\Delta_i\le t\}\le K(1+c)^d e^{\mathcal L_c(t)}$ with **fixed** $K,d$ independent of theory, charge and cutoff along the family. Include the vacuum, descendants, multiplicities and the upper endpoint. For abstract spectral data, assume nonnegative dimensions, the thermal condition above and an injection raising the dimension of each state with $0<\Delta_i-c/12<1$ by exactly one. In the net argument §3.1 obtains this dimension inequality from the stress commutator.

The claimed consequence, called S3 in the formal project, is that for each $K,d$ there are $B>0$, $p\ge0$, $c_0\ge1$ such that every eligible spectrum with $c\ge c_0$ satisfies, for every real $t\ge0$,

$$
\#\{i:t\le\Delta_i<t+1\}\le B(1+c)^p e^{F_c(t)}.
$$

For $t\le c/12$, $F_c(t)=\mathcal L_c(t)$. Above threshold put $b=\sqrt{3(t-c/12)/c}$ and $b_0=\operatorname{arsinh}(1)/\pi$. The continuation on the real axis is

$$
F_c(t)=
\begin{cases}
\mathcal L_c(c/12)+\dfrac{4c}{3}\displaystyle\int_0^b\arcsin(\sinh(\pi s))\,ds,&0<b<b_0,\\
2\pi cb/3,& b\ge b_0.
\end{cases}
$$

The far branch is an upper bound of Cardy form. The argument derives it from inversion, the shift and the light bound. No independent asymptotic equality for the heavy density is postulated.

**Verification boundary.** The historical proof record includes thermal and high-energy estimates and a conditional final summation. Full S3 remains incomplete in Lean. In particular, the specific analytic test in §§3.2–3.6 needs its construction, crossing and pointwise bounds. A Gaussian crossing identity on its own does not cover that test.

## From the fourth norm to the transition

**§§4.1–4.5, pp. 17–21.** The claimed implication of the cover identities, the mean and the bin estimates is $T\le C(1+c)^q$ uniformly in $0<x<1$ for all sufficiently large eligible charges. Reflection bounds control complex displacements. The paper then chooses contours separately for the finite energy bins and jointly for the tail. Section 1 therefore gives $E=O(\log(2+c))$. The formal assembly assumes the implication from bin bounds to polynomial growth. Control of the contour near both endpoints is a substantive part of the analytic argument.

**§§5.1–5.3, pp. 21–23.** Without the light bound, the manuscript derives the following vacuum moments and a uniform $O(1)$ error when replacing $\langle D_+\rangle$ by its Gaussian counterpart for $c\ge1$.

$$
m=\langle D\rangle=I(A:C)-I(B:D)=\frac c3\log\frac{x}{1-x},
$$

$$
\sigma^2=\operatorname{Var}(D)=-\frac{2c}{3}
\left(\frac{\log x}{1-x}+\frac{\log(1-x)}x\right).
$$

The mean uses a crossing identity evaluated on an index-one reference theory. The variance uses the two chiral stress commutators. The approximation is for a specific expectation. It relies on the stress-sector moment argument near the crossing and a variance estimate farther out. With $G$ standard normal, density $\phi$ and distribution function $\Phi$,

$$
\mathbb E[(m+\sigma G)_+]=\sigma\phi(m/\sigma)+m\Phi(m/\sigma).
$$

Since $0\le\log(1+e^u)-u_+\le\log 2$, adding the spectral hypothesis and §§1–4 gives the **conditional** profile

$$
I(A:C)=\sigma\phi(m/\sigma)+m\Phi(m/\sigma)+O(\log(2+c)).
$$

At fixed $x$, $I/c\to[\log(x/(1-x))]_+/3$. At $x=1/2$, $m=0$ and $\sigma^2=8c\log 2/3$, so $I=\sqrt{4c\log 2/(3\pi)}+O(\log(2+c))$. The transition region has $|\log(x/(1-x))|=O(c^{-1/2})$. These are absolute error estimates. They give no small relative error on the vanishing branch.

**Verification boundary.** The reported implication `S3 → TOP` combines scalar hypotheses including the moment and positive-part estimates. Neither the full net construction nor the large-charge existence question is settled by that implication.

## Separate applications

| Claim and location | Additional inputs and method | Scope and outstanding concern |
|---|---|---|
| Vacuum disk, §6.1, p. 24 | Geodesic lengths with common endpoint cutoffs give $(c/6)(L_P-L_Q)=m$. Weights shift $D$ by $\log(w_Q/w_P)$. | Both cuts have two components, so a common Euler factor cancels. This geometric interpretation supplies no independent proof of the entropy estimate. |
| Chiral limit, §6.2, pp. 24–25 | At fixed $c$, for a completely rational chiral net of global index $\mu$, the index identity and lower strip give $I(x)=(c/6)\log[x/(1-x)]-(\log\mu)/2+o(1)$ as $x\uparrow1$. | The corrected centered stress generator includes $2\pi$. No uniformity in charge follows. The index has no demonstrated identification with a gravitational coupling. |
| Annulus in four-dimensional anti-de Sitter space, §§6.3–6.4, pp. 25–26 | The Einstein vacuum, regular boundary-preserving gauge, common cutoff, two surfaces, completed Euler term, Gaussian linearized gap, fixed-area averaging and subleading remainder are assumed. Signed surface integration gives $\sigma^2\approx2.25140053 F_E$. | In the window below the paper uses the Gaussian positive-part formula with error $o(\sqrt{F_E})$. The variance is numerical, without a certified last digit. The averaging assumption remains conjectural in this use. |
| ABJM theory, §6.5, p. 26 | Four-derivative matching and perturbative Airy data at rank $N=100$, level $k=1$ and $u=0.8769$ give $I\approx48.51$ nats. | A semiclassical estimate, omitting nonperturbative terms. The low-rank scan extrapolates the matching and does not establish a physical discontinuity. |

For the annulus, $u=\log(R_2/R_1)$ is near the classical crossing $u_0\approx0.8768948573$. Write $F_E=\pi L^2/(2G)\to\infty$, $\lambda=\gamma/F_E=O(F_E^{-1/2})$. The mean here is $m=2F_E(b-1+\lambda)$ with $-4\pi b$ the renormalized annulus area in radius-one units on the preferred branch and $|m|=O(\sqrt{F_E})$. The Euler term shifts this gap by $2\gamma$. These parameters belong to a different problem from the two-dimensional net.

## A fixed-charge test

**§§7.1–7.3, pp. 27–29.** For every rational $1\le r\le6/5$ the proposed lattice construction has $c=16$ in each chirality. Nonzero charges have dimension at least $2/r^2\ge25/18>4/3=c/12$. Thus the cumulative count is one for $0\le t<1$ and 33 for $1\le t\le4/3$, from the vacuum and 32 unit-frequency currents. It satisfies the light bound with $K=1,d=0$. The next energy $2/r^2$ distinguishes the spectra.

The historical S7 proof covers the encoded count and bound. The realization by local nets and the following obstruction are analytic arguments in the paper. In a rank-$c$ torus theory choose $j=\lfloor\sqrt c\rfloor$ distinct unit oscillators from $2c$. For large $c$, $j\le c/12$ and the count at $j$ is at least $(2c/j)^j$, while $\mathcal L_c(j)\le2\pi j$. The excess in the logarithm outgrows any fixed multiple of $\log c$. Increasing the rank in this class cannot yield the required uniform family.

[Reproduction instructions](../../docs/reproducibility.md) · [Source checks and research priorities](../../docs/limitations.md) · [Repository home](../../README.md)
