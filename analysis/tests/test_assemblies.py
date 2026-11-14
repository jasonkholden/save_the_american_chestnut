import json

import pandas as pd
import pytest

from chestnut_analysis import assemblies, results
from chestnut_analysis.assemblies import ASSEMBLIES


def _report(size, contigs, n50, genes=None, level="Chromosome", chroms=12):
    r = {
        "assembly_info": {"assembly_name": "x", "assembly_level": level},
        "assembly_stats": {"total_sequence_length": str(size), "gc_percent": 35.0,
                           "total_number_of_chromosomes": chroms if level == "Chromosome" else None,
                           "number_of_contigs": contigs, "contig_n50": n50, "scaffold_n50": n50},
    }
    if genes:
        r["annotation_info"] = {"name": "a", "stats": {"gene_counts": {"protein_coding": genes}}}
    return r


@pytest.fixture
def reports():
    # Synthetic reports for every registered assembly; a few get distinct values.
    out = {a.accession: _report(700_000_000, 100, 10_000_000) for a in ASSEMBLIES}
    out["GCA_047496805.1"] = _report(703_000_000, 192, 12_800_000, genes=31000)
    out["GCA_000763605.2"] = _report(725_000_000, 15000, 100_000, level="Scaffold")
    for acc in ["GCA_053895485.1", "GCA_053895495.1", "GCA_053895295.1", "GCA_053895285.1"]:
        out[acc] = _report(710_000_000, 30, 50_000_000, genes=25000)
    return out


def test_table_units_and_derived_columns(reports):
    t = assemblies.build_assembly_table(reports).set_index("label")
    assert t.loc["Ellis-1", "size_mb"] == 703.0
    assert t.loc["Ellis-1", "contig_n50_mb"] == 12.8
    assert t.loc["Ellis-1", "contigs_per_100mb"] == round(192 / 703 * 100, 1)
    assert pd.isna(t.loc["Vanuxem", "chromosomes"])
    assert len(t) == len(ASSEMBLIES)


def test_chromosome_names_normalised_and_ratio():
    chroms = assemblies.build_chromosome_table({
        "GCA_047496805.1": [{"chr_name": "1", "sort_order": 1, "length": 100_000_000},
                            {"chr_name": "2", "sort_order": 2, "length": 50_000_000},
                            {"chr_name": "Pltd", "sort_order": 3, "length": 160_000,
                             "assigned_molecule_location_type": "Chloroplast"}],
        "GCA_053895485.1": [{"chr_name": "Chr02", "sort_order": 2, "length": 55_000_000},
                            {"chr_name": "Chr01", "sort_order": 1, "length": 90_000_000}],
    })
    assert chroms.chromosome.tolist() == [1, 2, 1, 2]
    rel = assemblies.chromosome_comparison(chroms)
    assert rel.loc[1, "Mahogany hap1"] == 0.9
    assert rel.loc[2, "Mahogany hap1"] == 1.1
    assert (rel["Ellis-1"] == 1).all()


def test_findings_flag_annotation_caveat(reports):
    table = assemblies.build_assembly_table(reports)
    rel = pd.DataFrame({"Ellis-1": [1.0, 1.0], "Other": [1.05, 0.97]})
    findings = assemblies.summarize(table, rel)
    assert any("5%" in f for f in findings)
    gene_finding = next(f for f in findings if "protein-coding" in f)
    assert "31,000" in gene_finding and "25,000" in gene_finding
    assert "annotation pipelines" in gene_finding


def test_write_result_serialises_nan_as_null(tmp_path, monkeypatch):
    monkeypatch.setattr(results, "RESULTS_DIR", tmp_path)
    results.write_result("t", title="T", summary="S", question="Q", method="M", findings=[],
                         sources=[], tables={"x": pd.DataFrame({"a": [1.5, float("nan")]})})
    doc = json.loads((tmp_path / "t.json").read_text())
    assert doc["tables"]["x"] == [{"a": 1.5}, {"a": None}]
