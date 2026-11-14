# Ports: frontend 3009, API 8009 (Vite proxies /api to the API).
PY := .venv/bin/python

.PHONY: setup api web test lint

setup:
	python3.11 -m venv .venv
	.venv/bin/pip install -e 'backend[dev]'
	cd frontend && npm install

api:
	cd backend && ../.venv/bin/uvicorn app.main:app --reload --host 127.0.0.1 --port 8009

web:
	cd frontend && npm run dev

test:
	cd backend && ../.venv/bin/pytest -q
	cd frontend && npm test

lint:
	.venv/bin/ruff check backend
	cd frontend && npm run lint
