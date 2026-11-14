"""Serves analysis source code so the site can link each result to the code that made it.

Only .py files inside config.SOURCE_ROOTS are readable; everything else is a 404.
"""

from fastapi import APIRouter, HTTPException

from app import config

router = APIRouter(prefix="/api", tags=["source"])


@router.get("/source/{path:path}")
def get_source(path: str):
    target = (config.REPO_ROOT / path).resolve()
    allowed = any(target.is_relative_to(root.resolve()) for root in config.SOURCE_ROOTS)
    if not allowed or target.suffix != ".py" or not target.is_file():
        raise HTTPException(404, "Source file not found")
    return {"path": target.relative_to(config.REPO_ROOT.resolve()).as_posix(),
            "text": target.read_text(encoding="utf-8")}
