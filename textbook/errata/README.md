# First-edition errata

Use the [edition guide](../README.md) to choose a PDF. The 4,089-page first edition remains available as a historical record. The 4,098-page corrected edition incorporates an additional round of agent review. Its page numbers differ even where the argument is unchanged.

## Eight results with changed conditions

The chapter links open the corrected source. The page columns refer to the printed page containing the result heading. The changes below concern the scope of a statement. Some leave the displayed formula intact.

| Chapter | Result | First page | Corrected page | Condition in the corrected text |
|---|---|---:|---:|---|
| [5](../source/manuscript/5.txt#L278) | Fractional linear differences | 436 | 436 | The difference formula uses finite inputs with finite images. |
| [5](../source/manuscript/5.txt#L361) | Invariant cross-ratio | 442 | 442 | The coordinate changes in the displayed quotient must keep all four images finite. |
| [6](../source/manuscript/6.txt#L675) | Second harmonic | 520 | 520 | The squared norm $c/8$ is nonzero for $c>0$. |
| [8](../source/manuscript/8.txt#L683) | Regulated length | 653 | 654 | The half-plane calculation takes two distinct fixed finite endpoints on the real axis. |
| [11](../source/manuscript/11.txt#L1399) | The heat trace | 1,222 | 1,225 | The discrete spectrum can include zero. The full thermal trace must still be finite. |
| [22](../source/manuscript/22.txt#L348) | Too many unit modes | 2,106 | 2,111 | The eventual failure applies to sufficiently large charges in the sequence under consideration. |
| [34](../source/manuscript/34.txt#L407) | An even sum | 3,096 | 3,105 | The independent identically distributed summands are symmetric about zero. |
| [38](../source/manuscript/38.txt#L621) | A one-temperature criterion | 3,354 | 3,364 | The bound uses separate invariance under all permutations. |

## A failed domination argument

Chapter 25, first edition p. 2,295, argued that the minimum real period on a compact set controls the shifted thermal sum. The shifted vacuum contribution can grow with the real period. Substituting the minimum for the entire expression therefore fails as a majorant.

The [revised argument](../source/manuscript/25.txt#L1016) on p. 2,301 first factors out $e^{ay}$. This factor is bounded on the compact set. For the remaining terms, set $m=\min\operatorname{Re}y>0$. Then

$$
|e^{-2\pi yh}| \leq e^{-2\pi mh} \qquad (h\geq 0).
$$

The assumed heat-trace bound at $m$ makes the right side summable with multiplicities. Compact uniform convergence now gives holomorphy. This repair depends on the stated spectral and trace assumptions.

## How to inspect all changes

The [review register](second-reading.csv) transcribes the historical chapter assignments, reader identifiers, counts, findings and retest roles. The [line changes](changes.json) record the original lines and the location and length of each replacement in the [corrected source](../source/manuscript). A line attributed to both categories is counted once in the first.

| Register classification | Changed first-edition lines |
|---|---:|
| Failed reason, hypothesis or formula | 157 |
| Locator or wording | 428 |
| **Total** | **585** |

The register covers 42,791 lines of chapter text. The 585 changes comprise 581 chapter lines, three source notes and one glossary entry. Chapter 8 line 247 expanded to five lines and counts once. Dividing 585 by 42,791 would mix scopes and would treat wording edits as mathematical errors. The classifications reflect the reviewers’ judgments. The source comparison independently establishes which lines changed.

For each of the 55 changed files, the change record contains both SHA-256 digests. From the repository root, run the following to reconstruct the old text, verify both versions and inspect one example. Use a new output directory each time.

```sh
python3 scripts/check_textbook.py
python3 scripts/build_textbook.py --edition first --output build/first-reading
diff -u build/first-reading/manuscript/25.txt textbook/source/manuscript/25.txt
```

A difference exit code of 1 is expected from the last command. Further corrections should identify the edition, chapter, page, displayed label and affected inference.
