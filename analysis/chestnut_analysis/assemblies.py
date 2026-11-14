"""Compare published Castanea genome assemblies (and the blight fungus) using NCBI metadata.

Question: how do the American chestnut reference and its relatives compare in size, contiguity,
gene content and completeness, and do their chromosomes line up one-to-one?
"""

from dataclasses import dataclass

import pandas as pd

from . import ncbi
from .results import AUTO, write_result


@dataclass(frozen=True)
class Assembly:
    accession: str
    label: str
    species: str
    common: str
    note: str = ""


ASSEMBLIES: list[Assembly] = [
    Assembly("GCA_047496805.1", "Ellis-1", "Castanea dentata", "American chestnut",
             "Reference genome; wild-type parent of transgenic Darling 54"),
    Assembly("GCA_053895485.1", "Mahogany hap1", "Castanea mollissima", "Chinese chestnut",
             "Blight-resistance donor used by TACF"),
    Assembly("GCA_053895495.1", "Mahogany hap2", "Castanea mollissima", "Chinese chestnut"),
    Assembly("GCA_053895295.1", "Nanking hap1", "Castanea mollissima", "Chinese chestnut",
             "Blight-resistance donor"),
    Assembly("GCA_053895285.1", "Nanking hap2", "Castanea mollissima", "Chinese chestnut"),
    Assembly("GCA_000763605.2", "Vanuxem", "Castanea mollissima", "Chinese chestnut",
             "First Chinese chestnut draft (scaffolds)"),
    Assembly("GCA_014183005.1", "N11-1", "Castanea mollissima", "Chinese chestnut"),
    Assembly("GCA_048127415.1", "HBY-2 v2", "Castanea mollissima", "Chinese chestnut"),
    Assembly("GCF_040712315.1", "Marrone di Chiusa Pesio", "Castanea sativa", "European chestnut"),
    Assembly("GCA_965637475.2", "dhCasSati1 hap1", "Castanea sativa", "European chestnut",
             "Darwin Tree of Life"),
    Assembly("GCA_019972055.1", "Ginyose", "Castanea crenata", "Japanese chestnut"),
    Assembly("GCA_020976635.1", "NM498", "Castanea crenata", "Japanese chestnut"),
    Assembly("GCF_011745365.1", "EP155 v2", "Cryphonectria parasitica", "Chestnut blight fungus",
             "The pathogen, for scale"),
]

# Assemblies drawn as chromosome bars: the American reference and the resistance donors.
CHROMOSOME_SET = ["GCA_047496805.1", "GCA_053895485.1", "GCA_053895295.1", "GCF_040712315.1"]


def _num(x) -> float | None:
    return None if x in (None, "") else float(x)


def assembly_row(a: Assembly, report: dict) -> dict:
    info, stats = report.get("assembly_info", {}), report.get("assembly_stats", {})
    annot = report.get("annotation_info") or {}
    genes = (annot.get("stats") or {}).get("gene_counts") or {}
    busco = annot.get("busco") or {}
    return {
        "accession": a.accession,
        "label": a.label,
        "species": a.species,
        "common_name": a.common,
        "note": a.note,
        "assembly_name": info.get("assembly_name"),
        "level": info.get("assembly_level"),
        "release_date": info.get("release_date"),
        "submitter": info.get("submitter"),
        "sequencing": info.get("sequencing_tech"),
        "size_mb": _num(stats.get("total_sequence_length")),
        "gc_percent": _num(stats.get("gc_percent")),
        "chromosomes": stats.get("total_number_of_chromosomes"),
        "scaffolds": stats.get("number_of_scaffolds"),
        "contigs": stats.get("number_of_contigs"),
        "contig_n50_mb": _num(stats.get("contig_n50")),
        "scaffold_n50_mb": _num(stats.get("scaffold_n50")),
        "protein_coding_genes": genes.get("protein_coding"),
        "busco_complete_pct": _num(busco.get("complete")),
        "annotation": annot.get("name"),
    }


def build_assembly_table(reports: dict[str, dict]) -> pd.DataFrame:
    df = pd.DataFrame([assembly_row(a, reports[a.accession]) for a in ASSEMBLIES
                       if a.accession in reports])
    # Columns that are entirely missing come back as object dtype; make every metric numeric.
    numeric = ["size_mb", "gc_percent", "chromosomes", "scaffolds", "contigs", "contig_n50_mb",
               "scaffold_n50_mb", "protein_coding_genes", "busco_complete_pct"]
    df[numeric] = df[numeric].apply(pd.to_numeric, errors="coerce")
    for col in ["size_mb", "contig_n50_mb", "scaffold_n50_mb"]:
        df[col] = (df[col] / 1e6).round(2)
    df["busco_complete_pct"] = (df["busco_complete_pct"] * 100).round(1)
    # Contigs per 100 Mb: a size-independent measure of fragmentation.
    df["contigs_per_100mb"] = (df["contigs"] / df["size_mb"] * 100).round(1)
    return df


def build_chromosome_table(chrom_reports: dict[str, list[dict]]) -> pd.DataFrame:
    labels = {a.accession: a.label for a in ASSEMBLIES}
    rows = [
        {"accession": acc, "label": labels[acc], "chromosome": r.get("chr_name"),
         "order": r.get("sort_order"), "length_mb": round(r["length"] / 1e6, 2),
         "gc_percent": r.get("gc_percent")}
        for acc, reports in chrom_reports.items() for r in reports
        # Assembled molecules include organelles (e.g. the chloroplast, "Pltd"); keep nuclear only.
        if r.get("assigned_molecule_location_type", "Chromosome") == "Chromosome"
    ]
    df = pd.DataFrame(rows)
    # Chromosome names differ across submitters (e.g. "1" vs "Chr01"); normalise to integers.
    df["chromosome"] = pd.to_numeric(df["chromosome"].astype(str).str.extract(r"(\d+)")[0])
    return df.sort_values(["accession", "chromosome"]).reset_index(drop=True)


def chromosome_comparison(chroms: pd.DataFrame, reference: str = "GCA_047496805.1") -> pd.DataFrame:
    """Length of each chromosome relative to the American reference (by chromosome number)."""
    wide = chroms.pivot_table(index="chromosome", columns="label", values="length_mb")
    ref_label = chroms.loc[chroms.accession == reference, "label"].iloc[0]
    rel = wide.div(wide[ref_label], axis=0).round(3)
    return rel


def summarize(table: pd.DataFrame, rel: pd.DataFrame) -> list[str]:
    castanea = table[table.species.str.startswith("Castanea")]
    chrom_level = castanea[castanea.level == "Chromosome"]
    by_label = table.set_index("label")
    ref = by_label.loc["Ellis-1"]
    chinese_annot = castanea[(castanea.species == "Castanea mollissima")
                             & castanea.label.str.contains("hap")]
    max_dev = rel.drop(columns=["Ellis-1"]).sub(1).abs().max().max() * 100
    n_chrom = sorted({int(c) for c in chrom_level.chromosomes.dropna()})
    return [
        (f"All {len(chrom_level)} chromosome-level Castanea assemblies have "
        f"{', '.join(map(str, n_chrom))} chromosomes, consistent with 2n = 24 across the genus."),
        (f"Castanea assemblies range from {castanea.size_mb.min():.0f} to "
        f"{castanea.size_mb.max():.0f} Mb, with GC content of "
        f"{castanea.gc_percent.min():.1f}–{castanea.gc_percent.max():.1f}%. "
        f"The American reference is {ref.size_mb:.0f} Mb."),
        (f"Each of the 12 chromosomes in the Chinese and European assemblies is within "
        f"{max_dev:.0f}% of the length of the same-numbered American chromosome. That is "
        "consistent with a shared chromosome numbering, though only a sequence-level synteny "
        "comparison can confirm it."),
        (f"Assembly quality has improved sharply. The first Chinese chestnut draft (Vanuxem) is in "
        f"{int(by_label.loc['Vanuxem', 'contigs']):,} pieces with a contig N50 of "
        f"{by_label.loc['Vanuxem', 'contig_n50_mb'] * 1000:.0f} kb. Ellis-1 has a contig N50 of "
        f"{ref.contig_n50_mb:.1f} Mb, and the Mahogany and Nanking assemblies reach "
        f"{chinese_annot.contig_n50_mb.min():.0f}–{chinese_annot.contig_n50_mb.max():.0f} Mb, "
        "close to whole chromosome arms."),
        (f"Ellis-1 is annotated with {int(ref.protein_coding_genes):,} protein-coding genes, versus "
        f"{int(chinese_annot.protein_coding_genes.min()):,}–"
        f"{int(chinese_annot.protein_coding_genes.max()):,} for the Mahogany and Nanking haplotypes. "
        "Don't read this as a biological difference: annotation pipelines and versions differ, "
        "and comparing gene families directly is the right test."),
    ]


def run(refresh: bool = False) -> dict:
    reports = {a.accession: ncbi.dataset_report(a.accession, refresh=refresh) for a in ASSEMBLIES}
    table = build_assembly_table(reports)
    chroms = build_chromosome_table(
        {acc: ncbi.chromosome_report(acc, refresh=refresh) for acc in CHROMOSOME_SET})
    rel = chromosome_comparison(chroms)

    findings = summarize(table, rel)

    return write_result(
        "genome-assemblies",
        title="Chestnut genome assemblies compared",
        summary="Size, contiguity, gene content and chromosome structure of every public Castanea "
                "genome assembly, from NCBI metadata.",
        question="How does the American chestnut reference genome compare with the genomes of "
                 "its blight-resistant relatives?",
        method=(
            "Assembly and annotation statistics were downloaded from the NCBI Datasets v2 API "
            "(`/genome/accession/{acc}/dataset_report`) and chromosome lengths from "
            "`/sequence_reports` for the assembled molecules. No sequence data was downloaded: "
            "this is a metadata comparison. Gene counts and BUSCO scores are reported only where "
            "an annotation was submitted to NCBI. Chromosomes were matched by number, which "
            "assumes the submitters used a shared numbering; the near-identical lengths support "
            "that, but a sequence-level synteny analysis is the proper test."
        ),
        findings=findings,
        sources=[{"name": f"NCBI Assembly {a.accession} ({a.label})",
                  "url": f"https://www.ncbi.nlm.nih.gov/datasets/genome/{a.accession}/"}
                 for a in ASSEMBLIES],
        tables={"assemblies": table, "chromosomes": chroms,
                "chromosome_length_ratio": rel.reset_index()},
        source=__file__,
        inputs=[{"name": "NCBI Datasets assembly and chromosome reports", "file": "13 accessions",
                 "how": AUTO}],
    )
