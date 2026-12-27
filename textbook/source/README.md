# Textbook source and build

## What is archived

The [manuscript](manuscript) is the corrected print source at textbook revision `3268e5190133bc984468074afc3f575702ddf8bd`. The [line record](../errata/changes.json) restores the first-edition text at `bccce68f3fae85680b464709a7eee17744465ccb`. Each original line is tied to a replacement span and the two file digests. The remaining source is common to both editions. These revision identifiers belong to the original textbook workspace.

- Each chapter has text, source notes, assumptions, glossary definitions and disambiguation choices. Figure fragments supply the diagrams. Files ending in `.axioms` are editorial registers of inputs, separate from Lean.
- [publish.py](publish.py) resolves labels, numbers equations, builds assumption and glossary links, and embeds the numerical appendices. During release preparation we removed the separate administrative review page, its private revision metadata and links to that page. The [assignment table](reviews/textbook/MAP.md) retains the 195 ledger rows used by this stage.
- The [printing code](reviews/textbook) turns HTML into paginated sections, binds the sections, resolves links and adds folios. [The source manifest](SHA256SUMS) covers the 391 unmodified historical files. It excludes the two edited files above and the new documentation. The [KaTeX license](KaTeX-LICENSE.txt) applies to that dependency. Install its distribution separately.
- The [build helper](../../scripts/build_textbook.py), [index and PDF checks](../../scripts/check_textbook.py), [page comparison](../../scripts/compare_textbook.py) and [filename update](../../scripts/rename_textbook.py) were written for this repository. The book and the chapter programs predate them.

## Reproduce the numerical appendices

Run from the repository root in a Python environment with NumPy. Use a new staging directory for each invocation. The following requires no browser or network access once NumPy is installed.

```sh
python3 -m pip install numpy==2.3.5
python3 scripts/build_textbook.py --edition first --output build/first --check-programs
python3 scripts/build_textbook.py --edition corrected --output build/corrected --check-programs
```

The helper verifies source hashes, stages a copy, reconstitutes the requested edition, then generates the HTML. Without KaTeX, that HTML is suitable for extracting the examples. Use the next procedure to read typeset equations. The [historical runner](reviews/textbook/standalone_check.py) extracts programs from the generated HTML, runs them in temporary directories with isolated Python interpreters and rejects unexpected files. Only the Chapter 32 program uses NumPy. Read the source before running altered programs. The isolation is for reproducibility and does not prevent malicious code execution.

During repository preparation, Python 3.12.14 with NumPy 2.3.5 reported `PASS 53 printed scripts in 51 chapters` for both editions. The same 53 programs appear in both. Each edition reproduced 51 chapter HTML files, two chapter redirects, the scope, assumptions, glossary and definition data byte for byte against the corresponding print tree. Equation numbering includes 5,953 labeled displays. A successful run checks examples under their stated tolerances. It gives no guarantee about other parameters or untested steps.

## Read the HTML or print a complete volume

Use Node.js and an installed Chromium engine. The local run used Node.js 20.16.0, Playwright 1.62.1, Chromium 145.0.7632.6, KaTeX 0.16.47, pypdf 6.21.4 and ReportLab 4.4.9. The original style requests Georgia and Helvetica. Platform fonts and browser versions affect line breaks. Set `CHROME_PATH` to an available compatible Chromium executable to override the Playwright default.

```sh
python3 -m pip install pypdf==6.21.4 reportlab==4.4.9
npm install --prefix build/book-tools --ignore-scripts katex@0.16.47 playwright@1.62.1
build/book-tools/node_modules/.bin/playwright install chromium
export NODE_PATH="$PWD/build/book-tools/node_modules"
python3 scripts/build_textbook.py --edition first --output build/print-first \
  --katex-dist "$NODE_PATH/katex/dist"
(
  cd build/print-first
  node reviews/textbook/print.cjs print-stage 0 45 --volume --close
  python3 reviews/textbook/combine.py print-stage bound.pdf
)
```

Before printing, open `build/print-first/book/index.html` locally to read the HTML. The printer works offline after setup. Use `--edition corrected` and a new directory for the later text. The binder reports the contents rows, page count, internal and external link counts and paired glossary entries. It produces an uncompressed PDF. The complete release PDFs preserve the historical compressed files. Do not expect matching file hashes after a fresh browser print.

We rebuilt and bound both editions during repository preparation. We used the archived KaTeX assets and local Chromium version listed above. Each fresh PDF matched its respective archived master page for page at 72 dpi. Each run reproduced 477 contents links, 1,766 glossary keys, 270 bibliography records and 923 web annotations. The archived section manifests matched the regenerated files byte for byte. The optional compression and production split were not repeated.

## Compare rendered pages

Verify the [manifest](../manifest.json) and link targets separately with `python3 scripts/check_textbook.py --pdf-dir release`. For a visual comparison using the same local PDFium engine, install `pypdfium2==5.13.0` and run the following with the release files in `release/`.

```sh
python3 scripts/compare_textbook.py release/boundary-modular-flow-complete.pdf \
  release/boundary-modular-flow-vol-[1-5].pdf
python3 scripts/compare_textbook.py release/boundary-modular-flow-complete.pdf \
  build/print-first/bound.pdf
```

The first comparison tests the five files together against the first edition. The second compares a new print to that edition. Pixel equality at 72 dpi is sensitive to font substitutions. It cannot detect every typographic difference at higher resolutions or validate hyperlinks.

The historical [compression](reviews/textbook/compress.py) and [volume split](reviews/textbook/review_parts.py) scripts also require pikepdf. They document production of the original distribution copies. For the release, we used the existing print files and checked the copies directly. The renaming helper accepts only the original five input hashes in the manifest and updates relative sibling filenames in the link actions. In this run pypdf warned that the cloned object count exceeded each original trailer size during rewriting. A second run reproduced all five binary digests. Strict parsing of the output, link and bookmark comparisons and the rendered-page comparison all passed. It is an archival preparation tool. Readers can validate every public PDF using only the seven released copies.
