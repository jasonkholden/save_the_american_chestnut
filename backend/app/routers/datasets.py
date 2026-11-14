"""Catalog of genomic datasets. Source of truth: data/datasets.json (generated from research)."""

import json

from fastapi import APIRouter

from app import config

router = APIRouter(prefix="/api", tags=["datasets"])


@router.get("/datasets")
def list_datasets():
    path = config.DATA_DIR / "datasets.json"
    if not path.is_file():
        return []
    return json.loads(path.read_text(encoding="utf-8"))
