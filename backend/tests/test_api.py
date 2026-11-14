import pytest
from fastapi.testclient import TestClient

from app import config
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    track = tmp_path / "intro"
    track.mkdir()
    (track / "_track.yaml").write_text("title: Intro\nsummary: Start here\norder: 1\n")
    (track / "first.md").write_text("---\ntitle: First\norder: 1\n---\n# Hello\n")
    (track / "second.md").write_text("---\ntitle: Second\norder: 2\nreferences:\n"
                                     "  - text: Ref A\n    url: https://example.org\n---\nBody\n")
    (track / "no-frontmatter.md").write_text("Just text")
    monkeypatch.setattr(config, "CONTENT_DIR", tmp_path)
    monkeypatch.setattr(config, "DATA_DIR", tmp_path / "data")
    return TestClient(app)


def test_health(client):
    assert client.get("/api/health").json() == {"status": "ok"}


def test_tracks_sorted_with_pages(client):
    tracks = client.get("/api/tracks").json()
    assert [t["slug"] for t in tracks] == ["intro"]
    assert [p["slug"] for p in tracks[0]["pages"]] == ["first", "second", "no-frontmatter"]


def test_page_prev_next_and_refs(client):
    page = client.get("/api/pages/intro/second").json()
    assert page["title"] == "Second"
    assert page["prev"]["slug"] == "first"
    assert page["next"]["slug"] == "no-frontmatter"
    assert page["references"][0]["text"] == "Ref A"


def test_page_without_frontmatter_gets_defaults(client):
    page = client.get("/api/pages/intro/no-frontmatter").json()
    assert page["title"] == "No Frontmatter"
    assert page["body"] == "Just text"


@pytest.mark.parametrize("path", ["/api/pages/intro/missing", "/api/pages/nope/first",
                                  "/api/pages/intro/..%2F..%2Fetc", "/api/pages/Intro/first",
                                  "/api/tracks/missing"])
def test_not_found_and_traversal(client, path):
    assert client.get(path).status_code == 404


def test_datasets_empty_when_missing(client):
    assert client.get("/api/datasets").json() == []
