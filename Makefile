.DEFAULT_GOAL := help
.PHONY: help setup up down wipe dev migrate seed test lint

help: ## Show all commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  make %-10s %s\n", $$1, $$2}'

setup: ## Connect the checks to Git (once per PC)
	pre-commit install

up: ## Start the local services and wait until they are ready
	docker compose up -d --wait

down: ## Stop the local services (keeps the database)
	docker compose down

wipe: ## Delete all local data and stop the services (asks first)
	docker compose down -v

dev: ## Start the app at http://localhost:8000 (needs make up)
	cd backend && uv run python manage.py runserver

migrate: ## Update the database tables
	cd backend && uv run python manage.py migrate

seed: ## Add the sample data that is missing
	cd backend && uv run python manage.py seed_demo

test: ## Run the backend tests (needs make up)
	cd backend && uv run pytest

lint: ## Run the checks on all files
	pre-commit run --all-files
