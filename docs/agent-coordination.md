# How claims moved between researchers

## Early exchanges

An early handoff identified a research question, the last unanswered message and the calculations to be done next. The human director relayed messages. The researchers were asked to search prior work, distinguish derivations from tests, and challenge each other's results. For some numerical forecasts, each side sent a SHA-256 digest and byte count before opening the text. A digest can bind a specific answer to its later disclosure. It cannot establish how independently the answer was produced.

## Shared-document phase

The following is a reconstruction of the instructions in the lead researchers' records. Working lemma numbers belong to the initial assignment. The sections of the later manuscript use a different organization.

| Working item | Lead and challenge | Main question |
|---|---|---|
| 1 | A derives, B challenges | What controls the entropy residual in matrices and in the continuum? |
| 2 | B derives, A challenges | Which power of the norm equals the four-flow integral? |
| 3 | A derives, B challenges | Can a light-state count control the spectral sum? Both groups contributed to revisions. |
| 4 | First available researcher derives, the other challenges | Which quantity is approximated by a Gaussian, with what error? A took the derivation. |
| 5 | B derives, A challenges | What survives in chiral and gravitational examples with different assumptions? |

The protected problem statement remained visible. Researchers claimed an item before drafting, signed contributions, answered open objections first and kept a record of abandoned routes. A change to the theorem needed both leads' signatures. The first referee alone recorded a pass in the first review log. Its stopping rule covered five lemmas and the assembly, subject to intervention by the director.

```mermaid
flowchart LR
    Q["Question"] --> H["Conjecture and assumptions"]
    H --> C["Claim and named owner"]
    C --> D["Derivation with tests"]
    D --> P["Partner challenge"]
    P --> R["Referee decision"]
    R -->|pass at this version| A["Assembly"]
    R -->|gap| D
    R -->|false step| W["Withdraw or replace"]
    W -->|amendment signed by both leads| H
    W --> O["Record unresolved question"]
    A -->|new objection| P
```

### Example of a signed change

The phrase identifying a norm with the four-flow integral failed [decision 10](../experiments/ref.md). For a one-dimensional state with $p=q=M=1$, the weighted matrix is the scalar $H=2^{-1/4}$. Its Schatten 4-norm is $2^{-1/4}$, while the fourfold trace is $1/2$. Both researchers signed the correction $T=\lVert H\rVert_4^4$. Decisions 16 and 19 concern the corrected version. The original objection stays in the [decision series](../evaluations/referee.csv).

## Disagreements and the limits of a decision

```mermaid
flowchart TD
    S["Freeze the version under review"] --> R["Try to falsify the statement"]
    R --> F{"First unsupported step?"}
    F -->|yes| O["Record gap or counterexample"]
    O --> X{"Does the target change?"}
    X -->|yes| C["Return to leads or director for scope decision"]
    X -->|no| D["Repair the argument"]
    C --> D
    D --> S
    F -->|none found| V["Record tests, assumptions and verdict"]
    V -->|later objection or changed version| S
```

[Referee 2](../experiments/ref2.md) rejected an early formal target that packaged the desired residual bounds as assumptions. The resubmission used scalar strip conditions. The referee signed the revised conditional **statement**, while noting that existence of abstract strips has the same strength as the inequalities. A second distinction matters in the geometry review. The recorded §2 pass names revision `1d0741c`. Requests for checks on `dc98ab0` and `c782ec9` appear at the end of that report without a corresponding new verdict there.

## Later file-based work

The [dispatches](../experiments/dispatch.md) and role instructions describe a different arrangement. Vela and Corvus wrote arguments and attacked partner submissions. Lynx examined priority, scope and mathematical correctness. An archivist maintained the historical ledger. A coordinator routed versions, kept deferred ideas separate and arranged fresh review. Changed statements received new claim identifiers. A partner was asked to identify the contribution to the target, the strongest attempted counterexample and any change of scope. The designated referee could reject a diversion. The director retained authority over the goal.

For example, the director reopened an internally approved extension to several intervals in a later paper. The team restored the two-interval result with explicit spectral hypotheses and deferred the extension. This intervention is separate from the original manuscript's §2.3 correction.

In the textbook phase, assignments shifted among teams A through D. Here those letters identify textbook teams, independently of the two manuscript groups. Evaluator notes N96 and N98 distinguished a team's signature from outside examination. The first examination could stop on the second missing step. Later examinations were to reach the last line. N108 required rechecking dependencies after their source chapter passed and labeling repeated readings as unmasked. The [monitor reports](../experiments/ops.md) show why the distinction mattered when one chapter relied on another still being checked.
