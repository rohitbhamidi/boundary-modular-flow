# Evaluation of the research process

**The record demonstrates specific errors caught and repaired. It cannot establish a comparative advantage for this team design.** A single historical project supplies no control group, random assignment, complete activity logs or independent measurement of all remaining errors.

[Decision dashboard](../evaluations/dashboard.html) · [Decision data](../evaluations/referee.csv) · [Chapter status data](../evaluations/monitor.csv) · [Specialist assignments](../evaluations/assignments.csv)

The decision dashboard filters the first referee’s decisions and summarizes chapter progress. It works offline without JavaScript and is generated from the CSV files above.

## When did review change the result?

[Download the interactive audit](https://raw.githubusercontent.com/rohitbhamidi/boundary-modular-flow/main/evaluations/research-audit.html) · [View the file in the repository](../evaluations/research-audit.html)

Save the HTML file and open it locally with JavaScript enabled. Select **Browse turns** to inspect the excerpts, **Report** to read the case analysis or **Data** to export the embedded JSON and Markdown. The charts and fonts are bundled for offline use.

This retrospective audit selects 1,550 posting blocks from a 1,082-page transcript and reconstructs 11 threads. Its 53 individually attributable posting labels may include repeated roles. The 29 exhibits are selected cases, distinct from the 29 numbered decisions below. The scorecard and behavior classifications are the evaluator’s judgments. They do not establish independent identities, model capabilities or the causal effect of review.

The public copy keeps the original scores and record identifiers. Private links, account information, local paths and a personal comment were removed from the excerpts and their exports. The headings use the repository name. The embedded font and chart libraries retain their license notices.

## What was counted

| Series | Observation unit | Count and interpretation |
|---|---|---|
| First referee | One numbered decision in the [verdict history](../experiments/ref.md) | 29 decisions, with 15 PASSED, 8 FAIL and 6 GAP. The 14 objections include repeat reviews and partial claims. |
| Research assignments | One numbered specialist label with an explicit claim of work | 13 in group A and 6 in group B. The two lead authors and two referee roles are separate. Reusing a role name does not establish a distinct model instance. |
| Textbook monitoring | One numbered [operations report](../experiments/ops.md) | 11 reports between 16:55 and 21:55 Pacific on December 26, 2026. The number of chapters reported as passed increased from 20 to 51. |
| Textbook corrections | One affected first-edition source line in the [second-reading register](../textbook/errata/README.md) | 157 lines involving a reason, hypothesis or formula and 428 involving wording or a locator. A mixed line counted in the first group. This is an editorial classification. |

The first referee's verdicts cover an evolving specification and work on five lemmas. Decisions 20 and 21 concern two versions of one conditional assembly. Decision 23 explicitly covers only an analytic product estimate. The first referee's 29 decisions therefore cannot yield a first-attempt failure rate, an accuracy percentage or a count of distinct theorems. The [second referee's report](../experiments/ref2.md) uses a different structure and is excluded from the series.

The monitor series records status at the time of each report. It does not measure the number of pages written or checked within an interval. Report 9 identifies 3,511 pages as a **44-chapter rehearsal**. Report 10 records 50 passes. Report 11 records 51 passes and an unreleased 4,088-page candidate. The first and corrected editions followed. Evaluator notes N138 and N140 identify those editions by digest. See the [textbook guide](../textbook/README.md).

A separate preliminary report counted ten monitor checks and used the rehearsal page total in its summary. Its numerical ratings for rigor, novelty and collaboration lack independently replicated scoring. The decision dashboard reports counts traceable to the records without a composite quality index.

## Case analysis

| Evidence | Interpretation | Limit |
|---|---|---|
| Decisions 02 and 07 | The authors supplied the missing argument for normal products and stated the continuum hypotheses. Earlier finite tests had missed the domain question. | Later mathematical steps require separate checks. |
| Decisions 10, 16 and 19 | A scalar counterexample exposed a normalization error. Both leads signed the fourth-power correction. | Joint agreement alone does not verify the subsequent sewing calculation. |
| Decisions 13, 18 and 22 | The referee reopened a pass after longer integration exposed unsupported precision in a component. The rounded total survived. | A stable total can conceal offsetting or subleading errors. |
| Decisions 24 and 26 | An analytic counterexample invalidated differentiation of a real-axis error estimate. The revision added complex control. | The decision concerns a spectral subargument. |
| Second referee, §2.3 | The claimed real intersections failed an explicit quadratic test. The revised proof uses a differential that survives contact. | A later revision still needs a review tied to its exact text. |
| Monitor reports 2, 5 and 11 | Reused reviewer names, unresolved dependencies and a condition dropped in a prose edit illustrate coordination risks. | Time stamps do not establish carelessness, motivation or causal effects. |

For decision 24, consider the analytic remainder

$$
r_c(u)=\frac{u^2}{c}\sin(2\pi c^2u).
$$

On the real axis $|r_c(u)|\le u^2/c$. At $u=1/16$ and positive integer $c$ divisible by four, the sine vanishes and the cosine is one. Thus $r_c'(1/16)=\pi c/128$. The value estimate shrinks at this point while the derivative grows. This supplies a second independently checkable error mechanism alongside the [sewing correction](failure-modes.md).

## Independence, context and intervention

The underlying roles were assigned distinct tasks. Some early answers were committed before disclosure and some textbook readers reconstructed hidden steps. The shared document also exposed reviewers to the same assumptions and earlier conclusions. Decisions 13 and 18 show how a component could survive an initial check. This is evidence of a missed issue, insufficient to diagnose confirmation bias or estimate its frequency.

The human director intervened on scope in the later paper and ordered a research checkpoint recorded in N38. Evaluator recommendations were a separate source of intervention. The surviving records do not distinguish every human action from relayed instructions. No intervention rate follows. Operations reports describe review queues and increasing document length. They contain no complete token, cost, labor or compute records. Status changes measure recorded progress only. Novelty would require a separate comparison with the literature.

## Reproduction

From the repository root run `python3 evaluations/check.py`. The standard-library check compares decisions and chapter status with the public referee and operations records. It checks the assignment labels and correspondence between CSV and HTML. Regenerate the decision dashboard with `python3 evaluations/check.py --render`.

The initial comparison also used a 1,082-page private transcript. Each CSV gives the original page on which a heading begins. Review pages 217–228 supplied the decisions, pages 5–8 and 97 the specialist declarations, and pages 1047–1082 the monitor reports. The script's optional `--transcript FILE` mode checks the source digest, parses headings with `pypdfium2` (tested with 5.13.0), and compares labels, pages, verdicts, times and chapter counts. The PDF is excluded for privacy. The public checks do not require it. Descriptions of tasks and decision scope are editorial judgments. The source comparison cannot validate those judgments.

## A prospective comparison

1. Register a set of claims with precise hypotheses, hidden seeded errors and a separate set without known defects. Stratify by mathematical difficulty and type of evidence.
2. Randomize equivalent tasks across a single researcher, a paired team and a team with a separate referee. Match time, tools, initial context and compute allowances. Keep overlapping tasks out of the same session.
3. Record version hashes, dependency changes, unique pseudonymous session identifiers, reviewer exposure, human actions, execution results and resource use with consent. Freeze independent responses before comparison.
4. Have blinded subject specialists adjudicate each claim and score repairs against the original target. Distinguish a sound repair from a weakened conclusion. Report disagreement and unresolved cases.
5. Compare detection of seeded errors, false objections on adjudicated sound claims, downstream regressions, time to a valid repair and total cost. Count each task once, report uncertainty across independent tasks and analyse repeated revisions separately. Have specialists assess novelty against a dated literature search.

This design is a proposal. No such controlled comparison was conducted in the recorded project.
