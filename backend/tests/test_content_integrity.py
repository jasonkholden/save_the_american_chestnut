"""Checks the real content/ folder: every chapter is well-formed and every citation resolves."""

import re

import pytest

from app import config
from app.content import load_tracks

CITE_RE = re.compile(r"\[@(\d+(?:\s*,\s*\d+)*)\]")
WIDGET_RE = re.compile(r"^\{\{widget:([a-z0-9-]+)\}\}$", re.MULTILINE)
KNOWN_WIDGETS = {"backcross"}

PAGES = [p for t in load_tracks(config.CONTENT_DIR) for p in t.pages]


def test_content_exists():
    assert PAGES, "no content found"


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.track}/{p.slug}")
def test_page_is_well_formed(page):
    assert page.title and page.title != page.slug.replace("-", " ").title(), "missing title"
    assert page.summary, "missing summary"
    assert page.order != 999, "missing order"
    assert "[^" not in page.body, "use [@N] citations, not footnotes"
    for ref in page.references:
        assert ref.get("text"), "reference without text"
        if url := ref.get("url"):
            assert url.startswith("https://"), url


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.track}/{p.slug}")
def test_citations_resolve_and_every_reference_is_cited(page):
    cited = {int(n) for m in CITE_RE.findall(page.body) for n in m.split(",")}
    n_refs = len(page.references)
    assert cited <= set(range(1, n_refs + 1)), f"citations {sorted(cited)} vs {n_refs} references"
    assert cited == set(range(1, n_refs + 1)), f"uncited references: {set(range(1, n_refs + 1)) - cited}"


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.track}/{p.slug}")
def test_widgets_are_known(page):
    assert set(WIDGET_RE.findall(page.body)) <= KNOWN_WIDGETS


def test_orders_unique_within_track():
    for t in load_tracks(config.CONTENT_DIR):
        orders = [p.order for p in t.pages]
        assert len(orders) == len(set(orders)), f"duplicate order in {t.slug}"
