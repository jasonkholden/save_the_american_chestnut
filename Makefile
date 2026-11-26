# Ports: frontend 3009, API 8009 (Vite proxies /api to the API).
PY := .venv/bin/python

.PHONY: setup api web test lint analyses refs

setup:
	python3.11 -m venv .venv
	.venv/bin/pip install -e 'backend[dev]' -e 'analysis[dev]'
	cd frontend && npm install

api:
	cd backend && ../.venv/bin/uvicorn app.main:app --reload --host 127.0.0.1 --port 8009

web:
	cd frontend && npm run dev

# Re-run every analysis; downloads are cached in data/raw/.
analyses:
	cd analysis && ../.venv/bin/python -m chestnut_analysis all

test:
	cd backend && ../.venv/bin/pytest -q
	cd analysis && ../.venv/bin/pytest -q
	cd frontend && npm test

lint:
	.venv/bin/ruff check backend analysis
	cd frontend && npm run lint

# Quick-reference PDFs (docs/reference/pdf/). Needs lualatex; uses system python3, not the venv.
refs:
	python3 docs/reference/build.py
