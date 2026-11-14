import zipfile

import numpy as np
import pandas as pd
import pytest

from chestnut_analysis import dryad
from chestnut_analysis import resistance_tradeoff as rt


@pytest.fixture
def data():
    rng = np.random.default_rng(1)
    n = 600
    american = rng.uniform(0.4, 1.0, n)
    blight = 150 * (1 - american) + rng.normal(0, 10, n)
    d = pd.DataFrame({
        "blightindex": blight, "american": american, "heightblup": 8 + blight / 100,
        "blightindex_accuracy": 0.9,
        "generation": rng.choice(["F1", "BC3F2", "BC3"], n),
    })
    pure = pd.DataFrame({"blightindex": [0.0, 100.0], "american": [1.0, 0.0],
                         "heightblup": [8.0, 6.0], "blightindex_accuracy": 0.9,
                         "generation": ["dentata", "mollissima"]})
    return pd.concat([d, pure], ignore_index=True)


def test_hybrids_excludes_pure_species(data):
    h = rt.hybrids(data)
    assert not h.generation.isin(rt.PURE).any()
    assert len(h) == 600


def test_bands_cover_ancestry_and_are_ordered(data):
    bands = rt.by_ancestry(rt.hybrids(data))
    assert bands.band.iloc[-1] == "95–100%"
    assert bands.band_hi.max() == 1.0
    assert bands["median"].is_monotonic_decreasing
    assert ((bands.share_halfway >= 0) & (bands.share_halfway <= 1)).all()


def test_generation_table_filters_small_groups(data):
    gens = rt.by_generation(data, min_trees=30)
    assert "dentata" not in gens.generation.tolist()  # only one tree
    assert gens["median"].is_monotonic_increasing


def test_dryad_zip_rejects_paths(tmp_path, monkeypatch):
    monkeypatch.setattr(dryad, "RAW_DIR", tmp_path)
    monkeypatch.setattr(dryad, "DIR", tmp_path / "out")
    with zipfile.ZipFile(tmp_path / "doi_10_5061_dryad_4xgxd25mj__v1.zip", "w") as zf:
        zf.writestr("../evil.txt", "x")
    with pytest.raises(ValueError):
        dryad.path("SIData1.txt")


def test_dryad_missing_file_explains_how_to_get_it(tmp_path, monkeypatch):
    monkeypatch.setattr(dryad, "RAW_DIR", tmp_path)
    monkeypatch.setattr(dryad, "DIR", tmp_path / "out")
    monkeypatch.delenv("DRYAD_TOKEN", raising=False)
    with pytest.raises(FileNotFoundError, match="DRYAD_TOKEN"):
        dryad.path("SIData1.txt")
