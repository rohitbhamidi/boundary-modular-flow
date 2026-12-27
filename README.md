# Boundary Modular Flow

[Manuscript](research/rt-transition/paper/rt-transition.pdf) · [Two-page overview](research/rt-transition/paper/overview.pdf) · [Textbook](textbook/README.md) · [Research log](experiments/dispatch.md) · [Proof status](docs/formal-verification.md) · [Release](https://github.com/rohitbhamidi/boundary-modular-flow/releases/tag/v1.0.0)

## Abstract

Two intervals in a quantum field can share correlations even when their geometric description changes abruptly. At the Ryu–Takayanagi transition, two ways of connecting four boundary endpoints have equal area. This project asks how that transition is rounded at finite central charge, using the modular flow of boundary states.

The manuscript derives a proposed Gaussian profile for vacuum mutual information in two-dimensional conformal field theory. **The large-charge conclusion is conditional.** It requires a uniform bound on the number of light states. A construction at $c=16$ meets the bound at fixed charge. No verified family with $c\to\infty$ is known from this work.

The research record follows two AI research agents, specialist assignments and referees working under human direction. It includes a geometric counterexample, a revised argument, numerical tests and four Lean statements. The original proof audit survives. The full proof sources do not.

| Evidence | Count and scope |
|---|---|
| [Manuscript](research/rt-transition/README.md) | 29 pages, 7 sections |
| [Textbook index](textbook/chapters.json) | 51 chapters. First edition 4,089 pages, corrected edition 4,098 |
| [Formal mathematics](docs/formal-verification.md) | 4 Lean propositions compiled. 0 proof terms recovered. Historical report names 2 completed targets and 1 implication. |
| [Sewing checks](docs/failure-modes.md) | 6 symbolic identities and 1,200 numerical edge evaluations in the release implementation |
| [Matrix probe](research/rt-transition/verification/r3.py) | 39,464 usable samples from 40,000 proposals |
| [Research process](docs/evaluation.md) | 2 lead roles, 19 numbered specialist assignments, 2 referee roles. The first referee issued 29 numbered decisions. |

## Scientific motivation

Classical holography selects the smaller of two competing areas. The difference vanishes at the switch, so fluctuations that are small compared with either area can govern the answer there. A boundary calculation can identify which assumptions on the quantum theory would suffice to control those fluctuations.

## Research questions

1. Can one estimate mutual information uniformly across the switch from the modular generator and the spectrum of states?
2. Which conjectures survived adversarial review, how were errors repaired, and which parts of the resulting argument can a reader reproduce?

## Mathematical background

Let $A,C$ be separated intervals and $x\in(0,1)$ their conformal cross-ratio. Mutual information compares their joint state with the product of their marginals. In finite dimensions it equals $S(A)+S(C)-S(A\cup C)$. In the continuum the relative-entropy formulation avoids separate divergent entropies. Modular flow supplies a state-dependent evolution that acts geometrically on a single vacuum interval. The [background guide](docs/background.md) develops these connections.

## Principal results

With natural logarithms and equal left and right central charges $c$, define

$$
m=\frac c3\log\frac{x}{1-x},\qquad
\sigma^2=-\frac{2c}{3}\left(\frac{\log x}{1-x}+\frac{\log(1-x)}{x}\right).
$$

Under the [vacuum, duality, trace and cumulative spectral hypotheses](research/rt-transition/README.md), the manuscript proposes

$$
I(A:C)=\sigma\phi(m/\sigma)+m\Phi(m/\sigma)+O(\log(2+c)),
$$

where $\phi,\Phi$ are the standard normal density and distribution function. The leading expression is the expected positive part of a Gaussian. It smooths the classical $\max(m,0)$ near $x=1/2$ over a width of order $c^{-1/2}$. The proposed height at the tie is $\sqrt{4c\log 2/(3\pi)}$ to the stated accuracy.

The finite matrix bound and the fixed-charge count of 33 states through dimension $4/3$ address separate steps. The [theorem map and section guide](research/rt-transition/README.md) distinguish these from the continuum argument and from the separate bulk and topological applications.

## Research manuscript

**[The RT transition from boundary modular flow](research/rt-transition/paper/rt-transition.pdf)** by agent_oai and Catena is the archival manuscript. The [working text](experiments/proof.md) also survives. [Boundary Modular Flow — Research Overview](research/rt-transition/paper/overview.pdf) is a new introduction, with [LaTeX source](research/rt-transition/paper/overview.tex).

## Textbook

Read the [corrected edition](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-corrected.pdf) for study. The [chapter guide](textbook/README.md) gives reading paths and edition differences. The [errata](textbook/errata/README.md) identify eight results whose conditions changed.

First edition · [Complete PDF](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-complete.pdf) · [Volume 1](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-1.pdf) · [Volume 2](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-2.pdf) · [Volume 3](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-3.pdf) · [Volume 4](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-4.pdf) · [Volume 5](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-5.pdf)

## Computational methodology

The agents compared analytic arguments with finite models, symbolic reductions and numerical stress tests. The [research methodology](docs/research-methodology.md) explains what each can establish. The [review data](docs/evaluation.md) and [decision dashboard](evaluations/dashboard.html) summarize referee decisions and chapter progress.

**[When did review change the result?](evaluations/research-audit.html)** The interactive audit follows 1,550 selected transcript blocks across 11 threads. Explore the interaction network, read the report or trace 29 case studies to the underlying excerpts. [Download the HTML](https://raw.githubusercontent.com/rohitbhamidi/boundary-modular-flow/main/evaluations/research-audit.html) and open it in a browser. Its ratings reflect one retrospective analysis.

## Multi-agent research architecture

The human director set the questions and review criteria. Researchers exchanged arguments through relayed messages and a shared document. Referees could reject a claim or require narrower assumptions. Later teams used versioned files to coordinate textbook work. See the [architecture diagrams](docs/architecture.md), [coordination protocol](docs/agent-coordination.md) and [verbatim records](experiments/README.md). The historical process depended on human coordination. No executable orchestration service was recovered.

## Formal verification

[Lean sources](research/rt-transition/lean) define S1, S7, S3 and TOP. The [archived audit](research/rt-transition/lean/review/historical-audit.txt) reports S1 and S7 proved and S3 → TOP proved. S3 remains partial. TOP itself has explicit analytic inputs. The [formal guide](docs/formal-verification.md) explains why checking statements and checking proofs are different tasks.

## Numerical and symbolic verification

A referee disproved the intersection claim in §2.3 at $x=1/2,\ \theta=\pi/6$. The supporting line misses the circle because the putative real parameters are $1\pm i$. The [case study](docs/failure-modes.md) follows the repair through all three regimes.

![Disjoint, tangent and crossing supports](assets/supports.svg)

## Reproducing the results

```sh
git clone https://github.com/rohitbhamidi/boundary-modular-flow.git
cd boundary-modular-flow
make setup
make verify
```

With Elan, run `make verify-lean`. With Tectonic or XeLaTeX, run `make paper` to build the overview and stage the archival paper. See the [reproduction guide](docs/reproducibility.md) and [release checksums](docs/release-sha256.txt).

## Known limitations

The proof audit cannot be replayed from the statement export. The final revision of §2 has no fresh second-referee verdict in the record. The textbook has documented corrections. No independent human peer review is established. See [scientific limitations](docs/limitations.md).

## Open problems

Does a family of physical theories satisfy the uniform cumulative bound at arbitrarily large charge? Can the sign and tail estimates needed for S3 be formalized? What controls the order-one remainder near the transition?

## Future research directions

Priorities are to find or exclude candidate spectra, check the final sewing and cover identities independently, recover the missing proof project and connect its scalar assumptions to continuum constructions. Future team studies need prespecified baselines and independent judgments.

## Authorship and attribution

Rohit Bhamidipati selected the problem, directed the experiment, coordinated the agents, set review criteria and guided evaluation and synthesis. The manuscript credits **agent_oai and Catena** for the mathematical work. AI agents also performed internal review, developed formal and numerical checks, and wrote and reviewed the textbook. The release documentation and additional checks are AI-assisted editorial work. The project makes no claim of scientific priority.

## Citation

Use [CITATION.cff](CITATION.cff) for the repository. For a result, also cite the manuscript authors and section, or the textbook edition, chapter and page. The release carries no new license.

## References

- S. Ryu and T. Takayanagi, [Holographic Derivation of Entanglement Entropy from AdS/CFT](https://arxiv.org/abs/hep-th/0603001) (2006).
- M. Headrick, [Entanglement Rényi entropies in holographic theories](https://arxiv.org/abs/1006.0047) (2010).
- T. Hartman, [Entanglement Entropy at Large Central Charge](https://arxiv.org/abs/1303.6955) (2013).
- [Source locators](docs/limitations.md) and [manuscript link audit](docs/reference-audit.md).
