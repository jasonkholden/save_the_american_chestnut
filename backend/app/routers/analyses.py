"""Serves analysis results written by the analysis/ pipelines (analysis/results/<id>.json)."""

import json

from fastapi import APIRouter, HTTPException

from app import config
from app.content import is_valid_slug

router = APIRouter(prefix="/api", tags=["analyses"])

SUMMARY_FIELDS = ("id", "title", "summary", "question", "generated")


def _load(path):
    return json.loads(path.read_text(encoding="utf-8"))


@router.get("/analyses")
def list_analyses():
    if not config.RESULTS_DIR.is_dir():
        return []
    docs = [_load(p) for p in sorted(config.RESULTS_DIR.glob("*.json"))]
    return [{k: d.get(k) for k in SUMMARY_FIELDS} for d in docs]


@router.get("/analyses/{analysis_id}")
def get_analysis(analysis_id: str):
    path = config.RESULTS_DIR / f"{analysis_id}.json"
    if not is_valid_slug(analysis_id) or not path.is_file():
        raise HTTPException(404, "Analysis not found")
    return _load(path)
