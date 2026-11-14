from fastapi import APIRouter, HTTPException

from app import config
from app.content import load_page, load_track, load_tracks

router = APIRouter(prefix="/api", tags=["content"])


@router.get("/tracks")
def list_tracks():
    return [
        {"slug": t.slug, "title": t.title, "summary": t.summary, "order": t.order,
         "pages": [p.meta() for p in t.pages]}
        for t in load_tracks(config.CONTENT_DIR)
    ]


@router.get("/tracks/{track}")
def get_track(track: str):
    t = load_track(config.CONTENT_DIR, track)
    if t is None:
        raise HTTPException(404, "Track not found")
    return {"slug": t.slug, "title": t.title, "summary": t.summary, "order": t.order,
            "pages": [p.meta() for p in t.pages]}


@router.get("/pages/{track}/{slug}")
def get_page(track: str, slug: str):
    page = load_page(config.CONTENT_DIR, track, slug)
    if page is None:
        raise HTTPException(404, "Page not found")
    t = load_track(config.CONTENT_DIR, track)
    siblings = [p.meta() for p in t.pages] if t else []
    idx = next((i for i, p in enumerate(siblings) if p["slug"] == slug), -1)
    return {
        **page.meta(),
        "body": page.body,
        "references": page.references,
        "prev": siblings[idx - 1] if idx > 0 else None,
        "next": siblings[idx + 1] if 0 <= idx < len(siblings) - 1 else None,
    }
