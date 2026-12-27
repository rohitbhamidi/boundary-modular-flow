# Boundary Modular Flow

A pair of spin detectors can have unremarkable individual readings and strongly correlated joint readings. The textbook starts with this example, defines mutual information, and asks how correlations change when the detectors become two disjoint regions of a quantum field. The central application is the transition between two competing pairings of the endpoints.

**For study, use the [corrected edition](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-corrected.pdf) (4,098 pages).** For the original analysis and the five-volume pagination, use the [first edition](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-complete.pdf) (4,089 pages) with the [errata](errata/README.md). Both are searchable, have 51 chapters, and preserve their own pagination. Neither has a documented human expert review.

## Downloads

| First edition | Pages | Count | Chapters and apparatus |
|---|---:|---:|---|
| [Volume 1](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-1.pdf) | 1–828 | 828 | Front matter and 1–9C |
| [Volume 2](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-2.pdf) | 829–1,632 | 804 | 9D–15 |
| [Volume 3](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-3.pdf) | 1,633–2,420 | 788 | 16–26 |
| [Volume 4](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-4.pdf) | 2,421–3,301 | 881 | 27–37 |
| [Volume 5](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-vol-5.pdf) | 3,302–4,089 | 788 | 38–45, glossary and bibliography |
| [Complete](https://github.com/rohitbhamidi/boundary-modular-flow/releases/download/v1.0.0/boundary-modular-flow-complete.pdf) | 1–4,089 | 4,089 | All five in sequence |

For links between volumes, download all five files to one folder and keep the filenames. Some PDF readers block links to sibling files. All 43,116 first-edition internal links have destinations within the complete version. The [manifest](manifest.json) records sizes, SHA-256 values, page counts and navigation totals. The [validation notes](#edition-and-navigation-checks) explain the two local versions of page 19.

## Audience and reading paths

Students need undergraduate quantum mechanics, statistical mechanics, linear algebra, calculus and basic complex analysis. A reader interested in the research argument can use the assumptions register and glossary to follow individual dependencies.

- **From spin measurements to the transition.** Read 1–2 for joint states, then 5 and 8 for endpoint geometry and the sharp area rule. Compare the predicted corner with Chapters 15 and 21. Chapter 23 identifies the missing examples.
- **Operator theory.** Read 9A–9D and 10A–10D, then 11–14. Check exactly where single-interval modular motion is derived and where two-interval duality enters as an assumption.
- **Spectral conditions.** Read 6–7 and 16–23. Compare the state count in 18 with the failure test in 22. Chapter 34 studies the tie with weaker input.
- **Beyond vacuum intervals.** Chapters 24–26 treat other states and settings. Chapters 27–33 discuss reconstruction and geometric constraints. Chapters 35–45 ask what information survives when permutations erase labels.

## Contents

The title page is followed by linked contents on pp. 2–18, a guide on pp. 19–20 and the assumptions register on pp. 21–120 in the first edition. Chapters 9 and 10 each have four separately numbered parts. Titles below open the **corrected** source files. The [machine-readable chapter index](chapters.json) uses first-edition volume and page numbers, with separate fields for corrected pagination. Its prerequisite field records earlier chapters referenced through equation labels or inherited assumptions. It is a reading aid, with no claim that every earlier reference is logically necessary or that prose-only dependencies are complete.

| Chapter | Title | First-edition volume | First pages | Corrected pages |
|---|---|---:|---:|---:|
| 1 | [Two spin detectors](source/manuscript/1.txt) | 1 | 121–213 | 121–213 |
| 2 | [Comparing a joint state with a product](source/manuscript/2.txt) | 1 | 214–281 | 214–281 |
| 3 | [Waves in a chain of oscillators](source/manuscript/3.txt) | 1 | 282–345 | 282–345 |
| 4 | [Heat, propagation and the cylinder](source/manuscript/4.txt) | 1 | 346–407 | 346–407 |
| 5 | [Four endpoints on a circle](source/manuscript/5.txt) | 1 | 408–466 | 408–466 |
| 6 | [Stress and the central charge](source/manuscript/6.txt) | 1 | 467–533 | 467–533 |
| 7 | [The spectrum on a torus](source/manuscript/7.txt) | 1 | 534–599 | 534–599 |
| 8 | [Areas and the sharp transition](source/manuscript/8.txt) | 1 | 600–687 | 600–688 |
| 9A | [Integration and Hilbert spaces](source/manuscript/9A.txt) | 1 | 688–737 | 689–739 |
| 9B | [Unbounded operators and spectral theory](source/manuscript/9B.txt) | 1 | 738–793 | 740–795 |
| 9C | [Fourier transformation](source/manuscript/9C.txt) | 1 | 794–828 | 796–830 |
| 9D | [Singular values, traces and tensor products](source/manuscript/9D.txt) | 2 | 829–870 | 831–872 |
| 10A | [Algebras and states](source/manuscript/10A.txt) | 2 | 871–934 | 873–936 |
| 10B | [The vacuum in a region](source/manuscript/10B.txt) | 2 | 935–966 | 937–968 |
| 10C | [Modular theory](source/manuscript/10C.txt) | 2 | 967–1,034 | 969–1,037 |
| 10D | [Cones and relative entropy](source/manuscript/10D.txt) | 2 | 1,035–1,112 | 1,038–1,115 |
| 11 | [Independent preparations on separated arcs](source/manuscript/11.txt) | 2 | 1,113–1,284 | 1,116–1,287 |
| 12 | [Calibrating the modular generator](source/manuscript/12.txt) | 2 | 1,285–1,386 | 1,288–1,390 |
| 13 | [The fourth norm](source/manuscript/13.txt) | 2 | 1,387–1,451 | 1,391–1,455 |
| 14 | [The entropy error](source/manuscript/14.txt) | 2 | 1,452–1,527 | 1,456–1,531 |
| 15 | [Fluctuations of the stress](source/manuscript/15.txt) | 2 | 1,528–1,632 | 1,532–1,636 |
| 16 | [Sewing unequal flows](source/manuscript/16.txt) | 3 | 1,633–1,821 | 1,637–1,826 |
| 17 | [Covering the sewn torus](source/manuscript/17.txt) | 3 | 1,822–1,872 | 1,827–1,877 |
| 18 | [A sharp count near the threshold](source/manuscript/18.txt) | 3 | 1,873–1,918 | 1,878–1,923 |
| 19 | [From inversion to a bound on every energy bin](source/manuscript/19.txt) | 3 | 1,919–1,961 | 1,924–1,966 |
| 20 | [From the spectrum to the fourth norm](source/manuscript/20.txt) | 3 | 1,962–2,040 | 1,967–2,045 |
| 21 | [The conditional transition](source/manuscript/21.txt) | 3 | 2,041–2,080 | 2,046–2,085 |
| 22 | [Testing the assumptions at fixed charge](source/manuscript/22.txt) | 3 | 2,081–2,128 | 2,086–2,133 |
| 23 | [What remains open](source/manuscript/23.txt) | 3 | 2,129–2,150 | 2,134–2,156 |
| 24 | [Gaussian amplitudes and the Hamiltonian ensemble](source/manuscript/24.txt) | 3 | 2,151–2,218 | 2,157–2,224 |
| 25 | [Boundary intervals and the thermal double](source/manuscript/25.txt) | 3 | 2,219–2,340 | 2,225–2,346 |
| 26 | [Heavy primary states on a circle](source/manuscript/26.txt) | 3 | 2,341–2,420 | 2,347–2,427 |
| 27 | [One region and the three pair tests](source/manuscript/27.txt) | 4 | 2,421–2,533 | 2,428–2,540 |
| 28 | [A fixed error and two random tensors](source/manuscript/28.txt) | 4 | 2,534–2,611 | 2,541–2,618 |
| 29 | [Reconstructing trees and testing rings](source/manuscript/29.txt) | 4 | 2,612–2,720 | 2,619–2,727 |
| 30 | [Reflected entropy, crossings and copies](source/manuscript/30.txt) | 4 | 2,721–2,769 | 2,728–2,776 |
| 31 | [Distances on a disk and entropy on a time slice](source/manuscript/31.txt) | 4 | 2,770–2,857 | 2,777–2,864 |
| 32 | [Perturbations, spin chains and finite polygons](source/manuscript/32.txt) | 4 | 2,858–2,969 | 2,865–2,977 |
| 33 | [Covariant cuts and energy conditions](source/manuscript/33.txt) | 4 | 2,970–3,065 | 2,978–3,074 |
| 34 | [Mutual information at the tie](source/manuscript/34.txt) | 4 | 3,066–3,119 | 3,075–3,128 |
| 35 | [Permutation orbifolds and the replica observables](source/manuscript/35.txt) | 4 | 3,120–3,169 | 3,129–3,178 |
| 36 | [Ising and Monster fourth moments](source/manuscript/36.txt) | 4 | 3,170–3,225 | 3,179–3,234 |
| 37 | [Changes of reference and truncation](source/manuscript/37.txt) | 4 | 3,226–3,301 | 3,235–3,311 |
| 38 | [Cyclic and symmetric fixed points](source/manuscript/38.txt) | 5 | 3,302–3,386 | 3,312–3,396 |
| 39 | [Moment tests for the twist contribution](source/manuscript/39.txt) | 5 | 3,387–3,449 | 3,397–3,458 |
| 40 | [Permutation codes and capacity](source/manuscript/40.txt) | 5 | 3,450–3,501 | 3,459–3,510 |
| 41 | [Threshold measures and modular identities](source/manuscript/41.txt) | 5 | 3,502–3,561 | 3,511–3,570 |
| 42 | [The critical wreath family and recovery](source/manuscript/42.txt) | 5 | 3,562–3,625 | 3,571–3,634 |
| 43 | [Interior tests and six endpoints](source/manuscript/43.txt) | 5 | 3,626–3,692 | 3,635–3,701 |
| 44 | [The supercritical window and the transfer obstruction](source/manuscript/44.txt) | 5 | 3,693–3,758 | 3,702–3,767 |
| 45 | [The two-sheet trace and unresolved rates](source/manuscript/45.txt) | 5 | 3,759–3,801 | 3,768–3,810 |

In the first edition, *Symbols and terms* occupies pp. 3,802–4,057 and the bibliography pp. 4,058–4,089. In the corrected edition they begin on pp. 3,811 and 4,067, respectively.

## How the book was made

The project organized a working research ledger into sections, with explicit treatment of rejected arguments. Authors supplied chapter text, reasons for displayed steps, assumptions, definitions, figures, source notes and numerical examples. The [original publishing code](source/README.md) generated linked HTML. A browser rendered the equations and figures for print. The binding scripts resolved destinations after pagination, added a linked contents list and assigned continuous folios. The separate reading copies split the master at chapter boundaries.

During release preparation we rebuilt both editions from the archived source. All 4,089 first-edition and 4,098 corrected pages matched their respective preserved masters pixel for pixel at 72 dpi. The same 53 numerical appendices passed when extracted from each regenerated HTML edition.

```mermaid
flowchart TD
    A[Research ledger and chapter assignments] --> B[Chapter draft and explicit inputs]
    B --> C[Reader checks reasons and references]
    C --> D{Open objection?}
    D -->|Yes| B
    D -->|No| E[HTML and printed examples]
    E --> F[Candidate PDF and sampled review]
    F --> G[Corrections and first edition]
    G --> H[Second reading of all 51 chapters]
    H --> I[Source patches and independent retests]
    I --> J[Corrected edition]
    G --> K[Five reading copies]
```

## What the reviews found

The historical review sampled 240 of 3,132 pages with derivations in a **pre-release candidate**. Readers identified six reference problems, two faulty reasons and a missing hypothesis. Those nine findings were addressed before the first edition. The sample cannot establish an error rate for the published book.

The later [second-reading register](errata/second-reading.csv) records **19 AI reader identifiers** across 51 chapters and 42,791 chapter lines. The source comparison confirms 585 changed first-edition lines, including four outside the chapter text. The register classifies 157 changes as failed reasons, hypotheses or formulas and 428 as locator or wording changes. The [errata](errata/README.md) identify eight results with changed conditions and explain a failed heat-trace estimate. Retests were also agent work. Shared sources and instructions limit independence.

The Gaussian law is conditional. The text supplies no family at arbitrarily large central charge verified to satisfy the required uniform state count. Two-interval duality and thermal trace finiteness remain separate inputs. The bibliography marks 38 works as **NOT OPENED**. Treat these uses as pending verification. Numerical examples, source comparisons and successful PDF checks do not certify the derivations.

## Edition and navigation checks

The complete first edition is the preserved master from textbook revision `f08be241b4b0ee8bb3874f5ad01dd14e52c01194`. Starting from that file retains original bookmarks, cross-volume destinations, search and hyperlinks. The corrected master comes from `f0c668f6b2503650e7827afd4f30a34990b2b2a9`. These refer to the historical textbook workspace.

The release preparation found two copies of Volume 1. The alternate file with SHA-256 `1619ee2f3efacfb8bb0bb02b7da7165c449507cb6a6f5c22dbdca33ee4022402` omitted the sentence on page 19 about the lack of human expert review. We selected the original print set matching the complete master, which includes the sentence. Volumes 2–5 matched in both sets. The [renaming utility](../scripts/rename_textbook.py) updates the target filenames for the 14,218 cross-file links in the public copies. This changes their binary digests. The original files were retained privately and the manifest records both sets of digests for the selected print run.

During preparation we compared the five public copies with the master. All 4,089 pages rendered identically at 72 dpi. All 479 bookmarks and 44,039 link annotations matched in order and destination, including 28,898 within-volume links and 923 web links. The corrected master has 479 bookmarks, 43,360 internal links and 923 web links. We checked target structure and web addresses locally. We have not verified the availability or scholarly accuracy of every external resource. Formula extraction can lose layout, so read the typeset pages when checking a calculation.

Run the following from the repository root. The first command checks the source hashes, corrections, chapter dependencies and page sequence without PDFs. The second requires `pypdf==6.21.4` and the seven files above in `release/`. It checks file hashes, chapter headings, page labels, folios, drawing streams and destinations. It took about 15 seconds locally. See the [source guide](source/README.md) for regeneration and the separate numerical checks.

```sh
python3 scripts/check_textbook.py
python3 scripts/check_textbook.py --pdf-dir release
```

## Citation

Cite *Boundary Modular Flow*, directed by Rohit Bhamidipati, with the edition, chapter, equation or section, and page number. Include the repository release and, when exact pagination matters, the file digest. The [project citation](../CITATION.cff) identifies the research repository. AI authorship and review of the textbook are distinct from the director’s role.
