# When the supports do not meet

In the [second referee's report](../experiments/ref2.md), the earlier §2.3 treated two points $p_\pm$ as intersections of the supports of edges B and D. One support is a line in the chosen chart. A real intersection would require a real line parameter.

Set $R=1/x$ and $\beta=\pi/2-\theta$. In the [manuscript](../research/rt-transition/paper/rt-transition.pdf), pp. 6–7, the circle is

$$
|\zeta|^2-(R+1)\Re\zeta+(R-1)\cot\beta\,\Im\zeta+R=0.
$$

Substitution of $\zeta=t e^{-i\beta}$ gives $t^2-2R\cos\beta\,t+R=0$. The referee chose $x=1/2$ and $\theta=\pi/6$, so $R=2$ and $\beta=\pi/3$. Then

$$
t^2-2t+2=0,\qquad t=1\pm i.
$$

Neither root lies on the real line. The discriminant is $4R^2(\sin^2\theta-x)$. Even in the crossing case both roots are positive, whereas the D edge is the negative ray.

![The B circle misses, touches, then crosses the positive extension of D](../assets/supports.svg)

The [figure generator](../scripts/geometry.py) rotates by $\beta$ so the D support is horizontal. The roots in the first panel are complex, so there are no real points to mark.

## Repair

For disjoint supports the two roots determine limiting points, equivalently fixed points of the composition of reflections. For tangency they merge. The revised chart uses

$$
p_\pm=e^{-i\beta}(R\cos\beta\pm\sqrt{R^2\cos^2\beta-R}),\qquad
dW=\frac{d\zeta}{(\zeta-p_+)(\zeta-p_-)}.
$$

At a double root $p$ a primitive is $-1/(\zeta-p)$. No division by root separation is needed. With $T_0=e^{i\theta}$, the pullbacks of $d\Omega=-RT_0\,dW$ to A and B are $du/a$ and $i\,dv/b$, using the positive speeds of §2.3. The opposite-edge involution reverses the differential.

## What was tested

| Evidence | Scope |
|---|---|
| Referee record | 250 historical evaluations. The pass concerned `1d0741c`. The final requests for renewed review at `dc98ab0` and `c782ec9` have no answer in that record. |
| Historical audit | Six symbolic checks were reported. The handoff also describes 1,200 numerical checks. The corresponding `check-sewing.py` was unavailable. |
| Original [geometry probe](../research/rt-transition/verification/geo.py), rerun here | 27 sign samples and 18 chart parameter pairs with 41 samples per edge. Printed maximum relative spreads of $8.8\times10^{-15}$ and $1.4\times10^{-14}$. Its log derivative degenerates at exact tangency. |
| New [release checks](../research/rt-transition/verification/sewing.py) | Six exact rational identities passed. They cover both edge Jacobians, the opposite-side pullback, the coefficient at infinity and the two §2.6 exchanged origins. The 1,200 edge evaluations passed with maximum absolute error $5.81\times10^{-15}$ against a $10^{-11}$ threshold. |

The new grid uses $x=i/11$ for $i=1,\ldots,10$, with $\sin^2\theta$ equal to $x/2,x,(1+x)/2$. Twenty interior coordinates and two edges give 400 checks per regime. These are local identities and finite samples. They do not prove global univalence, the seam regularity limit, winding cancellation, the cover identities or the spectral bound.

See the [coordination record](agent-coordination.md) for the rejection and revision of TOP, and the [errata](../textbook/errata/README.md) for corrections in the textbook.
