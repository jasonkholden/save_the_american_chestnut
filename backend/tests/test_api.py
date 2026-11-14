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


def test_analyses_list_and_detail(client, tmp_path, monkeypatch):
    results = tmp_path / "results"
    results.mkdir()
    (results / "genome-assemblies.json").write_text(
        '{"id": "genome-assemblies", "title": "T", "summary": "S", "question": "Q",'
        ' "generated": "2026-01-01", "tables": {"a": [{"x": 1}]}}')
    monkeypatch.setattr(config, "RESULTS_DIR", results)
    listing = client.get("/api/analyses").json()
    assert listing == [{"id": "genome-assemblies", "title": "T", "summary": "S", "question": "Q",
                        "generated": "2026-01-01"}]
    assert client.get("/api/analyses/genome-assemblies").json()["tables"]["a"] == [{"x": 1}]
    assert client.get("/api/analyses/missing").status_code == 404
    assert client.get("/api/analyses/..%2Fsecret").status_code == 404
