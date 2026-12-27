# Research methodology

The project asks both a physics question and a question about scientific work. The first concerns the size of corrections to the two-interval RT transition. The second concerns how often a proposed argument changes under adversarial review and what evidence remains for each change. Those questions require different kinds of evidence.

## How to evaluate the physics

Read the [result guide](../research/rt-transition/README.md) alongside the [manuscript](../research/rt-transition/paper/rt-transition.pdf). Fix the vacuum, cross-ratio, charge convention, operator domains and direction of the limit before comparing formulas. A bound uniform over all separations requires more than convergence at any fixed separation.

| Kind of evidence | What to inspect | What remains to establish |
|---|---|---|
| Analytic derivation | Assumptions and dependencies of each step, including the exchange of limits | Validity of every cited input in the intended domain |
| Counterexample | Whether the example meets the hypotheses of the disputed line | A replacement proof and whether the final statement survives |
| Symbolic identity | Variables, excluded denominators and branch conventions | Domain, regularity and geometric meaning of the symbols |
| Numerical test | Input generation, tolerances and limiting cases | Uniformity, convergence rates and behavior outside the sample |
| Formal proof | Exact types, quantifiers, axioms and hypotheses | A mathematical identification with the physical quantities |
| AI referee decision | Artifact version, objection, repair and stated scope | Independent human assessment and coverage after further edits |

### An example of why the ordering matters

For a fixed model, a high-energy asymptotic can allow errors much larger than the polynomial factor needed for the proposed large-charge estimate. In [review 05](../experiments/ref.md), the referee considered increasing the logarithm of a bin count by $\sqrt C$ at an energy proportional to total charge $C$. The leading rate per unit charge changes by $1/\sqrt C$, which vanishes. The count itself changes by $e^{\sqrt C}$, larger than every fixed power of $C$ at sufficiently large charge. This stress test challenges an inference about asymptotics. It constructs no conformal field theory.

The same reviewer later accepted a version using a leading upper rate in addition to the light bound. The final manuscript presents a different route to the spectral estimate. For that route, inspect §3 of the paper and the [formal coverage](formal-verification.md) separately. A decision on a precursor argument cannot settle the revised one.

The [scalar example](scalar-example.md) tests whether the assumptions of the formal model guarantee nonnegative information. It illustrates how to check the meaning of a formal variable independently of a proof that uses it.

## How to evaluate the collaboration

The [coordination account](agent-coordination.md) reconstructs who could change a statement and who could issue a verdict. The [evaluation](evaluation.md) treats a recorded review decision as the unit of observation. Revisions of a lemma recur, and two different submissions can address the same dependency. Counting reviews as distinct results would inflate the apparent output.

The strongest evidence of error detection is a versioned objection that can be checked without relying on the reviewer's judgment. The [sewing example](failure-modes.md) supplies such a test. An unqualified pass is weaker evidence because it leaves the universe of untested cases unspecified. For a later textbook example, the [second-reading register](../textbook/errata/README.md) identifies changes that remained necessary after chapter approval.

## Provenance and scope

- **Contemporaneous records.** The early handoff, author assignments, referee logs, manuscript and formal report document the original study. The subsequent [dispatches](../experiments/dispatch.md) describe related research and the textbook. A later review of a related paper does not transfer to the earlier manuscript.
- **Retrospective sources.** The [evaluator record](../experiments/record.md) through December 25, 2026 distinguishes calculations checked by the evaluator from reports by other agents. Its author lacked access to some proof files. Evaluator notes through N140 and the signed chapter register extend the record through the corrected edition.
- **Release work.** The diagrams, assignment descriptions, decision summaries, extracted data series and dashboard are new editorial work. The [evaluation check](../evaluations/check.py) compares records and counts. It runs no scientific calculation.

The raw shared document and earlier interactive dashboard combine research material with personal context. The curated records omit that context. Original page references in the data identify the research transcript, a different document from the manuscript and textbook.
