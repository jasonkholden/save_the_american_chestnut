"""Loads educational pages from content/<track>/<slug>.md (YAML frontmatter + Markdown body).

Tracks are directories; each may contain a _track.yaml with title/summary/order.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.DOTALL)


@dataclass
class Page:
    track: str
    slug: str
    title: str
    summary: str
    order: int
    body: str
    references: list[dict] = field(default_factory=list)

    def meta(self) -> dict:
        return {"track": self.track, "slug": self.slug, "title": self.title,
                "summary": self.summary, "order": self.order}


@dataclass
class Track:
    slug: str
    title: str
    summary: str
    order: int
    pages: list[Page]


def is_valid_slug(s: str) -> bool:
    return bool(SLUG_RE.match(s))


def parse_page(track: str, path: Path) -> Page:
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    meta, body = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, text)
    return Page(
        track=track,
        slug=path.stem,
        title=meta.get("title", path.stem.replace("-", " ").title()),
        summary=meta.get("summary", ""),
        order=int(meta.get("order", 999)),
        body=body.strip(),
        references=meta.get("references", []) or [],
    )


def load_track(content_dir: Path, slug: str) -> Track | None:
    if not is_valid_slug(slug):
        return None
    d = content_dir / slug
    if not d.is_dir():
        return None
    info_path = d / "_track.yaml"
    info = yaml.safe_load(info_path.read_text(encoding="utf-8")) if info_path.exists() else {}
    pages = sorted(
        (parse_page(slug, p) for p in d.glob("*.md") if is_valid_slug(p.stem)),
        key=lambda p: (p.order, p.slug),
    )
    return Track(slug=slug, title=info.get("title", slug), summary=info.get("summary", ""),
                 order=int(info.get("order", 999)), pages=pages)


def load_tracks(content_dir: Path) -> list[Track]:
    if not content_dir.is_dir():
        return []
    tracks = [load_track(content_dir, d.name) for d in content_dir.iterdir() if d.is_dir()]
    return sorted((t for t in tracks if t), key=lambda t: (t.order, t.slug))


def load_page(content_dir: Path, track: str, slug: str) -> Page | None:
    if not (is_valid_slug(track) and is_valid_slug(slug)):
        return None
    path = content_dir / track / f"{slug}.md"
    return parse_page(track, path) if path.is_file() else None
