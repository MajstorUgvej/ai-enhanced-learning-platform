.DEFAULT_GOAL := help
.PHONY: help setup lint

help: ## Show all commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

setup: ## Connect the checks to Git (once per PC)
	pre-commit install

lint: ## Run the checks on all files
	pre-commit run --all-files
