PYTHON ?= python3

.PHONY: core test diagrams
core:
	$(PYTHON) -m unittest discover -s tests -p test_core.py -v

test:
	$(PYTHON) -m unittest discover -s tests -v

diagrams:
	$(PYTHON) tools/draw.py
