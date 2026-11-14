import pytest
from fastapi.testclient import TestClient

from app import config
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    pkg = tmp_path / "analysis" / "chestnut_analysis"
    pkg.mkdir(parents=True)
    (pkg / "x.py").write_text("print('hi')\n")
    (pkg / "notes.txt").write_text("secret")
    (tmp_path / "backend.py").write_text("outside")
    monkeypatch.setattr(config, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(config, "SOURCE_ROOTS", [pkg])
    return TestClient(app)


def test_serves_allowed_python_file(client):
    r = client.get("/api/source/analysis/chestnut_analysis/x.py")
    assert r.status_code == 200
    assert r.json() == {"path": "analysis/chestnut_analysis/x.py", "text": "print('hi')\n"}


@pytest.mark.parametrize("path", [
    "analysis/chestnut_analysis/notes.txt",           # wrong extension
    "backend.py",                                      # outside allowed roots
    "analysis/chestnut_analysis/../../backend.py",     # traversal
    "analysis/chestnut_analysis/%2E%2E/%2E%2E/backend.py",
    "analysis/chestnut_analysis/missing.py",
])
def test_rejects_everything_else(client, path):
    assert client.get(f"/api/source/{path}").status_code == 404


def test_real_results_point_at_real_source():
    """Every published result's 'reproduce' links must resolve to servable files."""
    import json

    client = TestClient(app)
    for f in config.RESULTS_DIR.glob("*.json"):
        rep = json.loads(f.read_text()).get("reproduce")
        assert rep, f"{f.name} has no reproduce block"
        for path in filter(None, [rep["source"], rep["tests"]]):
            assert client.get(f"/api/source/{path}").status_code == 200, path
