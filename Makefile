.PHONY: help install dev js-install js-build js-dev test lint format clean build

help:  ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: js-build  ## Install package in editable mode
	pip install -e ".[dev]"

dev: js-install install  ## Full development setup

js-install:  ## Install JS dependencies
	cd js && npm install

js-build: js-install  ## Build the JS widget bundle
	cd js && npm run build

js-dev:  ## Watch-mode JS build for development
	cd js && npm run dev

test:  ## Run the test suite
	pytest --tb=short -q

test-cov:  ## Run tests with coverage
	pytest --cov=plotly_visx --cov-report=term-missing

lint:  ## Run linter
	ruff check src/ tests/

format:  ## Auto-format code
	ruff format src/ tests/
	ruff check --fix src/ tests/

clean:  ## Remove build artifacts
	rm -rf dist/ build/ *.egg-info src/*.egg-info
	rm -rf .pytest_cache .coverage htmlcov
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true

build: js-build  ## Build sdist and wheel
	python -m build
