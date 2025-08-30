.PHONY: install install-dev format lint type-check test clean help

VENV_DIR = $(HOME)/.linux-agent-venv

help:		## Show this help message
	@echo "Available targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install:	## Install the application
	./install.sh

install-dev:	## Install development dependencies
	@if [ -d "$(VENV_DIR)" ]; then \
		$(VENV_DIR)/bin/pip install -r dev-requirements.txt; \
		$(VENV_DIR)/bin/pip install pre-commit; \
		$(VENV_DIR)/bin/pre-commit install; \
	else \
		echo "Virtual environment not found. Run 'make install' first."; \
		exit 1; \
	fi

format:		## Format code with black and isort
	./format.sh

lint:		## Run flake8 linter
	@if [ -d "$(VENV_DIR)" ]; then \
		$(VENV_DIR)/bin/flake8 .; \
	else \
		echo "Virtual environment not found. Run 'make install' first."; \
		exit 1; \
	fi

type-check:	## Run mypy type checker
	@if [ -d "$(VENV_DIR)" ]; then \
		$(VENV_DIR)/bin/mypy main.py; \
	else \
		echo "Virtual environment not found. Run 'make install' first."; \
		exit 1; \
	fi

run:		## Run the application
	@if [ -d "$(VENV_DIR)" ]; then \
		$(VENV_DIR)/bin/python main.py; \
	else \
		echo "Virtual environment not found. Run 'make install' first."; \
		exit 1; \
	fi

clean:		## Clean up temporary files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/ dist/

uninstall:	## Uninstall the application
	./uninstall.sh