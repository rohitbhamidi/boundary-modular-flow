PYTHON ?= python3
PY := $(if $(wildcard .venv/bin/python),.venv/bin/python,$(PYTHON))
RT := research/rt-transition
.PHONY: setup verify verify-python verify-lean paper check-links checksums check-downloads

setup:
	$(PYTHON) -m venv .venv
	.venv/bin/python -m pip install -r requirements.txt

verify: verify-python check-links checksums

verify-python:
	$(PY) $(RT)/verification/sewing.py
	$(PY) $(RT)/verification/geo.py
	$(PY) $(RT)/verification/r3.py
	$(PY) evaluations/check.py
	$(PY) scripts/check_records.py
	$(PY) scripts/check_textbook.py

verify-lean:
	$(PY) scripts/check_records.py
	cd $(RT)/lean && lake exe cache get $$(awk '/^import Mathlib/{print $$2}' RT/*.lean | sort -u)
	cd $(RT)/lean && lake build
	mkdir -p build
	cd $(RT)/lean && lake env lean RT.lean > ../../../build/axioms.txt
	diff -u $(RT)/lean/review/axioms.txt build/axioms.txt

paper:
	mkdir -p build
	cp $(RT)/paper/rt-transition.pdf build/
	if command -v tectonic >/dev/null; then tectonic --outdir build $(RT)/paper/overview.tex; else xelatex -halt-on-error -interaction=nonstopmode -output-directory=build $(RT)/paper/overview.tex && xelatex -halt-on-error -interaction=nonstopmode -output-directory=build $(RT)/paper/overview.tex; fi

check-links:
	$(PY) scripts/check_links.py

checksums:
	$(PY) scripts/integrity.py

check-downloads:
	cd release && shasum -a 256 -c ../docs/release-sha256.txt
	$(PY) scripts/check_textbook.py --pdf-dir release
