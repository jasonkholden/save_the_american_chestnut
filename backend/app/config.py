"""Paths and settings. Override CONTENT_DIR / DATA_DIR via environment for tests or deploys."""

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CONTENT_DIR = Path(os.environ.get("CHESTNUT_CONTENT_DIR", REPO_ROOT / "content"))
DATA_DIR = Path(os.environ.get("CHESTNUT_DATA_DIR", REPO_ROOT / "data"))
CORS_ORIGINS = os.environ.get("CHESTNUT_CORS_ORIGINS", "http://localhost:3009").split(",")
RESULTS_DIR = Path(os.environ.get("CHESTNUT_RESULTS_DIR", REPO_ROOT / "analysis" / "results"))
# Source files the site may display (the "Run it yourself" links on analysis pages).
SOURCE_ROOTS = [REPO_ROOT / "analysis" / "chestnut_analysis", REPO_ROOT / "analysis" / "tests"]
