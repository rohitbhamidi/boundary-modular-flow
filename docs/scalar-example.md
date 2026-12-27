# Testing the boundary of the formal statement

Does the scalar formulation itself force the variable called `info` to be nonnegative, as physical mutual information must be? The following analytic test, added during release preparation, extends the [second referee's scalar example](../experiments/ref2.md). It concerns the [TOP definitions](../research/rt-transition/lean/RT/TOP.lean), independently of any proof of TOP.

For every positive integer $c$ use one label of dimension $c/12$. Its shifted energy is zero, so the thermal sum is identically one and invariant under inversion. The band requiring an injection is empty. The cumulative light count vanishes below the threshold and equals one there, satisfying the cap with $K=1,d=0$. These abstract data lack a dimension-zero vacuum.

Set the complex period to one and the anomaly to zero at every argument. The single trace term is one and the four-flow integral factors. For $a=1/8$, the Fourier transform of $s\mapsto e^{as-e^s}$ with phase $e^{its}$ is $\Gamma(a+it)$, by $u=e^s$. The function is integrable and square integrable since $a>0$. Plancherel gives

$$
\int_{\mathbb R}\frac{|\Gamma(a+it)|^2}{2\pi\Gamma(2a)}\,dt
=\frac{1}{\Gamma(2a)}\int_0^\infty u^{2a-1} e^{-2u}\,du
=2^{-2a}.
$$

Thus the integral of the four nonnegative factors equals $2^{-8a}=1/2$. Choose the fourth-power field to equal $1/2$. This meets the sewing condition, and the family-wide integral bound holds with constant one, exponent zero and threshold one regardless of the bin estimate.

For each $0<x<1$ choose the normal law with the manuscript's mean and variance

$$
m=\frac{c}{3}\log\frac{x}{1-x},\qquad
\sigma^2=-\frac{2c}{3}\left(\frac{\log x}{1-x}+\frac{\log(1-x)}{x}\right)>0.
$$

Its expected positive part equals $\sigma\phi(m/\sigma)+m\Phi(m/\sigma)$ by direct integration against the standard normal density $\phi$ with distribution function $\Phi$. The error constant in the §5 input is zero. For a variable $U$ with this law, set

$$
\mathrm{info}(x)=\mathbb E[\log(1+e^U)]-\log 2.
$$

The residual is $-\log 2$. With $h=0$, the strip functions $2^{-z}$ and $2^z$ have inward real derivatives $-\log 2$ and $\log 2$ and unit modulus on the imaginary axis. Both are entire and bounded on their respective closed strips. At width $1/4$, the first modulus is $2^{-1/4}\le 2\sqrt 2\,(1/2)^{1/4}$. At width $1/2$, the second modulus equals the bound $\sqrt 2$. All scalar inputs therefore hold.

Yet $\log(1+t)\le 2\sqrt t$ for $t>0$, by integrating $1/(1+t)\le 1/\sqrt t$. At fixed $c$ this gives

$$
0\le \mathbb E[\log(1+e^U)]
\le 2\exp(m/2+\sigma^2/8)\longrightarrow 0
\qquad (x\downarrow0),
$$

since the exponent is $(c/12)\log x+O_c(1)$. The information field becomes negative. This is consistent with TOP's error allowance. It shows why identifying the scalar fields with quantities of a physical vacuum is a separate obligation. The example is a pen-and-paper check, with no claim of formal verification.
