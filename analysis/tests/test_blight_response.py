import numpy as np
import pandas as pd

from chestnut_analysis import blight_response as br


def test_normalize_ids_strips_extra_suffix_only():
    idx = pd.Index(["Caden.01G000100.v1.1.1", "Caden.01G000200.v1.1", "CmMahoganyH1.01G1.v1.1.2"])
    assert br.normalize_ids(idx).tolist() == [
        "Caden.01G000100.v1.1", "Caden.01G000200.v1.1", "CmMahoganyH1.01G1.v1.1"]


def test_metadata_merges_flow_cell_libraries(tmp_path):
    p = tmp_path / "m.txt"
    p.write_text("lib\tspecies\tgenotype\ttissue\ttimepoint\ttreatment\n"
                 "JPUY_1\tCastanea mollissima\tMahogany\tx\t3dpi\tinoculated\n"
                 "JPUY_2\tCastanea mollissima\tMahogany\tx\t3dpi\tinoculated\n"
                 "JAQT\tCastanea dentata\tEllis1\tx\t3dpi\twounded\n")
    m = br.load_metadata(p)
    assert m.index.tolist() == ["JPUY", "JAQT"]
    d = br.design_for(m, "mollissima", "3dpi")
    assert d.index.tolist() == ["JPUY"] and d.treatment.tolist() == ["inoculated"]


def test_classify_uses_both_thresholds():
    res = pd.DataFrame({"padj": [0.01, 0.01, 0.2, 0.01], "log2FoldChange": [2, -3, 5, 0.5]})
    assert list(br.classify(res)) == ["up", "down", "ns", "ns"]


def test_compare_with_authors_counts_overlap():
    ours = pd.DataFrame({"log2FoldChange": [2.0, -2.0, 0.1], "padj": [0.01, 0.01, 0.9]},
                        index=["g1.v1.1", "g2.v1.1", "g3.v1.1"])
    auth = pd.DataFrame({"log2FoldChange": [2.1, 0.0, 0.2], "padj": [0.001, 0.9, 0.8]},
                        index=["g1.v1.1.1", "g2.v1.1.1", "g3.v1.1.1"])
    c = br.compare_with_authors(ours, auth)
    assert c["genes_compared"] == 3
    assert (c["degs_ours"], c["degs_authors"], c["degs_shared"]) == (2, 1, 1)
    assert c["jaccard"] == 0.5


def test_run_deseq_detects_planted_effect():
    rng = np.random.default_rng(0)
    genes = [f"g{i}" for i in range(200)]
    samples = [f"s{i}" for i in range(8)]
    mu = rng.uniform(50, 500, len(genes))
    counts = pd.DataFrame(rng.poisson(np.outer(mu, np.ones(8))), index=genes, columns=samples)
    counts.iloc[0, :4] *= 8  # g0 strongly induced in the four inoculated samples
    design = pd.DataFrame({"genotype": ["A", "B"] * 4,
                           "treatment": ["inoculated"] * 4 + ["wounded"] * 4}, index=samples)
    res = br.run_deseq(counts, design, n_cpus=1)
    assert res.loc["g0", "log2FoldChange"] > 2 and res.loc["g0", "padj"] < 0.01
    assert (res.drop(index="g0").padj < 0.01).mean() < 0.05
