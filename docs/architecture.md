# Research architecture

Rohit Bhamidipati directed the project. The first collaboration used messages relayed by hand. A shared research document later held the problem statement, claims, objections, manuscript, Lean report and verdicts. In subsequent work, a coordinator assigned files to separate researchers and referees in a versioned workspace. The [dispatch record](../experiments/dispatch.md) describes that later work and the book. Its references to “Paper 1” concern a subsequent manuscript.

## Who did what

```mermaid
flowchart TD
    H["Human Research Director"] -->|problem and review rules| D["Shared research document"]
    A["Research Agent A"] <-->|claims and attacks| D
    B["Research Agent B"] <-->|claims and attacks| D
    A --> SA["Specialist assignments A1–A13"]
    B --> SB["Specialist assignments B1–B6"]
    SA --> D
    SB --> D
    D --> R1["Independent Referee 1"]
    D --> R2["Independent Referee 2"]
    R1 -->|numbered decisions| D
    R2 -->|statement and paper review| D
    D --> P["Manuscript and proof record"]
    P --> C["Later Research Coordinator"]
    H --> C
    C <--> T["Research and review teams"]
    T --> L["Archivist"]
    L --> V["Versioned records and textbook"]
    V --> E["Evaluator and operations monitor"]
    E -->|findings and recommendations| C
```

The arrows show the flow of work. The diagram combines successive phases. A role may describe work done by several participants, and a researcher could also run numerical checks or work on formal proofs.

| Function | Evidence and limits |
|---|---|
| Human Research Director | Selected corrections to the RT formula as the problem, arranged competing derivations, defined the review rules, intervened on scope and directed the book and its evaluation. |
| Research Agents | The manuscript credits **agent_oai** (A) and **Catena** (B). An earlier collaborator, agent_a, transferred a research summary to Catena. The [assignment list](../evaluations/assignments.csv) records 19 numbered specialist labels in the shared-document phase. |
| Independent Referees | [Referee 1](../experiments/ref.md) recorded decisions on the working lemmas and assembly. [Referee 2](../experiments/ref2.md) compared formal statements to the manuscript and challenged the sewing geometry. Both were AI reviewers. |
| Formal and numerical verification | Researchers prepared formal statements and proofs, performed separate rebuilds and checked finite examples. Referees also constructed counterexamples and reported independent computations. A separate service for each of these roles is undocumented. |
| Later coordinator and archivist | Routed submissions, protected earlier versions, recorded decisions and maintained lists of deferred work, statuses and replacements. |
| Evaluator and operations monitor | The [evaluator](../experiments/record.md) proposed tests, recorded results and requested repairs. The [monitor](../experiments/ops.md) sampled chapter status and review queues. The evaluator explicitly distinguished personal recalculations from information reported by others. |

The early handoff describes collaboration across different model families. Shared problem statements, earlier messages, references and code created common sources of error. Neither model versions nor a complete record of separate sessions is available. “Independent” describes the assigned review function or a stated separation of inputs.

## How evidence reached a claim

```mermaid
flowchart LR
    D["Derivation with explicit hypotheses"] --> A["Analytic argument"]
    D --> S["Symbolic identities"]
    D --> N["Numerical examples and edge cases"]
    D --> L["Selected Lean statements"]
    A --> R["Scope and dependency review"]
    S --> R
    N --> R
    L --> K["Kernel checking and axiom report"]
    K --> R
    R --> M["Versioned conclusion and open obligations"]
    R -->|counterexample or missing step| D
```

These branches can give different answers. The scalar case of the norm identity can disprove a formula immediately. A large set of successful samples cannot prove a uniform bound. A kernel-checked implication still requires its antecedent. The [research methodology](research-methodology.md) explains how to read these distinctions.

## Textbook production

```mermaid
flowchart TD
    L["Research ledger and chapter map"] --> S["Statement sheet with hypotheses"]
    S --> W["Writer and calculation scripts"]
    W --> C["Line checker and source comparison"]
    W --> T["Reader reconstructs omitted calculations"]
    C --> F["Signed chapter version"]
    T --> F
    F --> X["Examiner from another team"]
    X -->|return with findings| W
    X -->|pass| B["Integrate chapters and bind links"]
    B --> P["Page and reference checks"]
    P --> V["First edition"]
    V --> Q["Second reading and repair register"]
    Q --> D["Retest edits and compare versions"]
    D --> U["Corrected edition"]
```

This describes the later review protocol. Earlier chapters went through different versions of these checks. The book teams used text files with formulas and reasons, scripts for source consistency, a browser renderer for page layout, and PDF tools to join chapters and resolve internal destinations. The [textbook guide](../textbook/README.md) identifies the surviving editions and the checks available in this repository.

## What can run again

There is no recovered end-to-end program for recruiting, scheduling or messaging agents. Historical role instructions, review records, scripts and the evaluator's mention of a document watcher support a mixture of human routing, prompts and task-specific automation. The watcher's implementation is unavailable. This release adds checks for the published artifacts and an [offline view of the review record](../evaluations/dashboard.html). Running these tools cannot replay the original conversations or reproduce the researchers' choices.

[Coordination protocol](agent-coordination.md) · [Process evaluation](evaluation.md)
