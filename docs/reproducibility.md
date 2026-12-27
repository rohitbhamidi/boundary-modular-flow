# Reproducing this release

The source tree supports Python checks, a Lean statement build, a LaTeX overview and textbook regeneration. Large PDFs are [release assets](https://github.com/rohitbhamidi/boundary-modular-flow/releases/tag/v1.0.0).

## Quick start

Use macOS or Linux with Git, Make and Python 3.13 including venv. The local run used macOS on Apple silicon, CPython 3.13.0, SymPy 1.14.0, NumPy 2.3.5 and pypdf 6.21.4. The separate textbook program replay used Python 3.12. Install the [pinned packages](../requirements.txt) with the setup target.

```sh
git clone https://github.com/rohitbhamidi/boundary-modular-flow.git
cd boundary-modular-flow
make setup
make verify
```

| Target | Coverage and expected result |
|---|---|
| `make verify-python` | Six symbolic equalities, 400 edge checks in each regime, the two original numerical probes, 29 referee decisions, 11 operations reports, eight transcript digests, textbook manifest and index. |
| `make check-links` | Local Markdown path existence and known download filenames. It does not test remote servers or fragment positions. |
| `make checksums` | [Source digests](source-sha256.txt), paper and overview digests, textbook manifest agreement, generated geometry and a source scan. |
| `make verify-lean` | Fetch the required Mathlib cache, build the declarations and compare exact axiom output. |
| `make paper` | Copy the archival 29-page paper and compile the two-page overview in `build/`. |
| `make check-downloads` | Compare the nine PDFs in `release/` against [SHA-256](release-sha256.txt) and validate textbook destinations. |

`make verify` combines the first three rows. The two original probes report values without enforcing tolerances. The new sewing test fails above its stated error threshold. Expect small floating-point differences across machines. See [the case study](failure-modes.md) and [matrix results](../research/rt-transition/README.md).

## Lean and LaTeX

Install Elan and make `lake` available on PATH. The [reconstructed Lake project](../research/rt-transition/lean) uses Lean 4.37.1 and Mathlib tag v4.37.1 at `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`. The dependency checkout and build used about 3 GiB locally, excluding the toolchain. The first successful local build including dependencies and cache took about a minute. Legacy module-system warnings appeared. A cache miss can cause a long source build. The [formal guide](formal-verification.md) states exactly what the comparison means.

For the overview, use Tectonic 0.17.0 or XeLaTeX with Latin Modern, geometry, amsmath, amssymb, xcolor and hyperref. On Ubuntu install `texlive-xetex`, `texlive-fonts-recommended` and `lmodern`. A missing `pzdr` font metric in hyperref indicates the recommended fonts package is absent. The original paper was produced with pdfTeX 1.40.26. Only the [working text](../experiments/proof.md) and [archival PDF](../research/rt-transition/paper/rt-transition.pdf) were recovered. The original manuscript LaTeX is absent. The [new overview](../research/rt-transition/paper/overview.tex) was written from the paper and project record.

## Downloads and textbook

```sh
mkdir -p release
gh release download v1.0.0 --dir release
cmp docs/release-sha256.txt release/SHA256SUMS
make check-downloads
```

Alternatively save all nine PDFs from the release page in `release/`. Do not rename split volumes because the links use sibling filenames. An interrupted download or a pointer file fails the digest comparison. See the [textbook source guide](../textbook/source/README.md) for the separate 53 numerical programs, browser printing and binding steps.

## Provenance and coverage gaps

This repository starts with a clean snapshot. The separate local research workspace was preserved privately at `35bb0f35da9cdcf2e7c5e750d29000618a8243d1`. Its 447-commit main history includes private records. It is distinct from the 16-commit proof repository described in the handoff. The [formal record](../experiments/lean.md) identifies its audit revision as `65304c3091b591355c9127d3aad8bc762f2cefe3` and the paper text under review as `c782ec9`. The paper copy labeled 65304c3 has SHA-256 `f1e69ea873e95f4845d53df430978d5da9e46950df91cb92aab1e79a50612464`. It retains its original authorship and embedded content-provenance record.

The named input archive, its manifest, nested archive and Git bundle, the separate audience-specific overview PDF and the original proof and sewing scripts were unavailable. The original revision and history therefore cannot be authenticated against that manifest. This release records new digests. Its [historical scripts](../research/rt-transition/verification) are `geo.py` and `r3.py`. The other checks, build wrapper, overview and documentation were prepared for this release.

For comparison only, the handoff specified the following commands at the root of the original proof checkout. They **cannot** be run as a suite in this snapshot.

```sh
lake exe cache get
sha256sum -c review/SHA256SUMS
bash review/check.sh
lake env python3 review/check-proofs.py
python3 review/check-sewing.py
```

The [CI workflow](../.github/workflows/verify.yml) separates the Python and record checks, the Lean definitions, and the overview build. It never reports a replay of the missing proofs.
