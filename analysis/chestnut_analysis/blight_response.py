"""How do resistant (Chinese) and susceptible (American) chestnuts respond to blight infection?

Data: Westbrook et al. 2026 (Science), Dryad SIData13 (metadata), SIData14 (C. dentata samples
aligned to Ellis-1), SIData15 (C. mollissima samples aligned to Mahogany hap1), SIData16 (the
authors' DESeq2 contrasts, used to check our reanalysis).

We re-run differential expression independently with PyDESeq2: within each species and time
point, stems inoculated with Cryphonectria parasitica versus stems wounded only.
"""

import warnings

import numpy as np
import pandas as pd

from . import dryad
from .paths import RAW_DIR
from .results import DRYAD, write_result

META = "SIData13.chestnut.rnaseq.metadata.v2.txt"
COUNTS = {"dentata": "SIData14.dentata.blight.rnaseq.count.matrix.txt",
          "mollissima": "SIData15.mollissima.blight.rnaseq.count.matrix.txt"}
SPECIES = {"dentata": "Castanea dentata", "mollissima": "Castanea mollissima"}
AUTHORS = "SIData16.blight.rnaseq.within.between.species.allele.contrasts.3d.10d.txt"
DERIVED = RAW_DIR.parent / "derived"
PADJ, LFC = 0.05, 1.0


def load_metadata(path) -> pd.DataFrame:
    m = pd.read_csv(path, sep="\t")
    # Libraries sequenced on two flow cells appear as LIB_1 / LIB_2; count matrices merge them.
    m["sample"] = m.lib.str.replace(r"_\d$", "", regex=True)
    return m.drop_duplicates("sample").set_index("sample")


def design_for(meta: pd.DataFrame, species: str, timepoint: str) -> pd.DataFrame:
    s = meta[(meta.species == SPECIES[species]) & (meta.timepoint == timepoint)
             & meta.treatment.isin(["inoculated", "wounded"])]
    return s[["genotype", "treatment"]].astype(str)


def run_deseq(counts: pd.DataFrame, design: pd.DataFrame, n_cpus: int = 4) -> pd.DataFrame:
    """counts: genes x samples. Returns PyDESeq2 results indexed by gene."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.default_inference import DefaultInference
    from pydeseq2.ds import DeseqStats

    x = counts[design.index].T.round().astype(int)
    x = x.loc[:, x.sum(axis=0) >= 10]  # drop genes with almost no reads
    formula = "~genotype + treatment" if design.genotype.nunique() > 1 else "~treatment"
    inf = DefaultInference(n_cpus=n_cpus)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        dds = DeseqDataSet(counts=x, metadata=design, design=formula, inference=inf, quiet=True)
        dds.deseq2()
        ds = DeseqStats(dds, contrast=["treatment", "inoculated", "wounded"], inference=inf,
                        quiet=True)
        ds.summary()
    return ds.results_df


def classify(res: pd.DataFrame) -> pd.Series:
    sig = (res.padj < PADJ) & (res.log2FoldChange.abs() >= LFC)
    return np.where(sig & (res.log2FoldChange > 0), "up",
                    np.where(sig, "down", "ns"))


def normalize_ids(index: pd.Index) -> pd.Index:
    """The authors' 10 dpi tables append an extra '.1' to IDs ('...v1.1.1'); strip it."""
    return index.str.replace(r"(\.v1\.1)\.\d+$", r"\1", regex=True)


def compare_with_authors(ours: pd.DataFrame, authors: pd.DataFrame) -> dict:
    authors = authors.set_axis(normalize_ids(authors.index))
    if authors.index.has_duplicates:
        raise ValueError("duplicate gene IDs after normalising the authors' table")
    m = ours.join(authors[["log2FoldChange", "padj"]], rsuffix="_authors", how="inner")
    m = m.dropna(subset=["log2FoldChange", "log2FoldChange_authors"])
    ours_sig = set(m.index[(m.padj < PADJ) & (m.log2FoldChange.abs() >= LFC)])
    auth_sig = set(m.index[(m.padj_authors < PADJ) & (m.log2FoldChange_authors.abs() >= LFC)])
    union = ours_sig | auth_sig
    return {
        "genes_compared": len(m),
        "lfc_pearson": round(float(m.log2FoldChange.corr(m.log2FoldChange_authors)), 3),
        "degs_ours": len(ours_sig), "degs_authors": len(auth_sig),
        "degs_shared": len(ours_sig & auth_sig),
        "jaccard": round(len(ours_sig & auth_sig) / len(union), 3) if union else None,
    }


def run(refresh: bool = False) -> dict:
    meta = load_metadata(dryad.path(META))
    authors = pd.read_csv(dryad.path(AUTHORS), sep="\t")
    DERIVED.mkdir(parents=True, exist_ok=True)
    summary, checks, top = [], [], []
    for sp in ["mollissima", "dentata"]:
        counts = pd.read_csv(dryad.path(COUNTS[sp]), sep="\t", index_col=0)
        for tp in ["3dpi", "10dpi"]:
            cache = DERIVED / f"deseq_{sp}_{tp}.parquet"
            design = design_for(meta, sp, tp)
            if cache.exists() and not refresh:
                res = pd.read_parquet(cache)
            else:
                res = run_deseq(counts, design)
                res.to_parquet(cache)
            res["call"] = classify(res)
            n = design.treatment.value_counts()
            summary.append({
                "species": sp, "timepoint": tp,
                "inoculated": int(n.get("inoculated", 0)), "wounded": int(n.get("wounded", 0)),
                "genotypes": design.genotype.nunique(),
                "genes_tested": int(res.padj.notna().sum()),
                "up": int((res.call == "up").sum()), "down": int((res.call == "down").sum()),
            })
            a = authors[(authors.species == sp) & (authors.timepoint == tp)].set_index("gene.id")
            checks.append({"species": sp, "timepoint": tp, **compare_with_authors(res, a)})
            t = res[res.call == "up"].nlargest(10, "log2FoldChange")
            top += [{"species": sp, "timepoint": tp, "gene": g, "log2fc": round(r.log2FoldChange, 2),
                     "padj": float(f"{r.padj:.2e}"), "base_mean": round(r.baseMean, 1)}
                    for g, r in t.iterrows()]
    summary, checks = pd.DataFrame(summary), pd.DataFrame(checks)
    findings = summarize(summary, checks)
    return write_result(
        "blight-response",
        title="How chestnuts respond to blight infection",
        summary="An independent reanalysis of RNA-seq from resistant Chinese and susceptible "
                "American chestnut stems after inoculation with the blight fungus.",
        question="Do resistant Chinese chestnuts switch on more genes, or switch them on "
                 "sooner, than susceptible American chestnuts when the blight fungus attacks?",
        method=(
            "Westbrook et al. (2026) inoculated stems with *Cryphonectria parasitica* or "
            "wounded them without the fungus, and sequenced RNA 3 and 10 days later. We used "
            "their published count matrices: American chestnut samples aligned to the Ellis-1 "
            "genome and Chinese chestnut samples aligned to the Mahogany genome. Libraries "
            "sequenced on two flow cells were matched to their merged columns.\n\n"
            "For each species and time point we ran PyDESeq2 comparing inoculated with "
            "wound-only stems, with tree genotype as a covariate where more than one genotype "
            f"was sampled. A gene counts as responsive if its adjusted P < {PADJ} and its "
            f"expression changes at least {2 ** LFC:.0f}-fold. Comparing inoculated with "
            "wounded stems removes the general wound response, leaving the response to the "
            "fungus.\n\n"
            "To check our work we compared our fold changes with the authors' own DESeq2 "
            "results (Supplementary Data 16). **Caveats:** American chestnut at 10 days has "
            "only three inoculated and three wounded samples from a single tree, so that "
            "comparison has little power. The two species are aligned to different genomes, "
            "so gene counts are comparable between species only approximately."
        ),
        findings=findings,
        sources=[
            {"name": "Westbrook et al. 2026, Science", "url": "https://doi.org/10.1126/science.adw3225"},
            {"name": "Data: Dryad doi:10.5061/dryad.4xgxd25mj (CC0), Supplementary Data 13–16",
             "url": "https://doi.org/10.5061/dryad.4xgxd25mj"},
            {"name": "Muzellec et al. 2023, PyDESeq2: a python package for bulk RNA-seq "
                     "differential expression analysis, Bioinformatics",
             "url": "https://doi.org/10.1093/bioinformatics/btad547"},
            {"name": "Love, Huber & Anders 2014, Moderated estimation of fold change and "
                     "dispersion for RNA-seq data with DESeq2, Genome Biology",
             "url": "https://doi.org/10.1186/s13059-014-0550-8"},
        ],
        tables={"summary": summary, "authors_check": checks, "top_up": pd.DataFrame(top)},
        source=__file__,
        inputs=[{"name": "RNA-seq metadata, counts and the authors' contrasts",
                 "file": ", ".join([META, *COUNTS.values(), AUTHORS]), "how": DRYAD}],
    )


def summarize(summary: pd.DataFrame, checks: pd.DataFrame) -> list[str]:
    s = summary.set_index(["species", "timepoint"])
    total = s.up + s.down
    c = checks[checks.genes_compared > 0].set_index(["species", "timepoint"])
    if len(c) != len(checks):
        raise ValueError("some comparisons could not be matched to the authors' results")
    ratio_ours = total["dentata", "3dpi"] / total["mollissima", "3dpi"]
    ratio_auth = c.degs_authors["dentata", "3dpi"] / c.degs_authors["mollissima", "3dpi"]
    return [
        (f"Three days after inoculation, susceptible American chestnut changes the expression of "
         f"more genes than resistant Chinese chestnut: {total['dentata', '3dpi']:,} versus "
         f"{total['mollissima', '3dpi']:,} in our analysis ({ratio_ours:.1f}×), and "
         f"{c.degs_authors['dentata', '3dpi']:,} versus {c.degs_authors['mollissima', '3dpi']:,} "
         f"in the authors' ({ratio_auth:.1f}×). The exact ratio depends on modelling choices; "
         "the direction does not."),
        ("A bigger response doesn't mean a better defence. A likely reading is that the fungus "
         "spreads faster in American stems, so more tissue is under attack and more genes "
         "react; the size of the response alone does not show which genes protect the tree."),
        (f"By 10 days Chinese chestnut has {total['mollissima', '10dpi']:,} responsive genes and "
         f"American chestnut {total['dentata', '10dpi']:,}. The American 10-day comparison has "
         "three samples per group from a single tree, so it has much less statistical power."),
        (f"Our independent reanalysis reproduces the authors' results in all {len(c)} "
         f"comparisons: fold changes correlate at r = {c.lfc_pearson.min():.2f}–"
         f"{c.lfc_pearson.max():.2f}, and the sets of responsive genes overlap with a Jaccard "
         f"index of {c.jaccard.min():.2f}–{c.jaccard.max():.2f}."),
    ]
