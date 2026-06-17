.PHONY: help install install-dev test lint format docs clean

help:
	@echo "GuardARC make targets:"
	@echo "  install      pip install -e ."
	@echo "  install-dev  pip install -e .[dev] + pre-commit hooks"
	@echo "  test         run pytest with coverage"
	@echo "  lint         ruff check + format --check"
	@echo "  format       ruff format + ruff check --fix"
	@echo "  docs         build Sphinx HTML into docs/build/html"
	@echo "  clean        remove build/test artifacts"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev,docs]"
	pre-commit install || true

test:
	pytest tests/ --cov=guardarc --cov-report=term-missing -ra -vv

lint:
	ruff check .
	ruff format --check .

format:
	ruff format .
	ruff check --fix .

docs:
	$(MAKE) -C docs html

clean:
	rm -rf build dist *.egg-info testing docs/build .pytest_cache .ruff_cache .coverage coverage.xml
	find . -type d -name __pycache__ -exec rm -rf {} +
