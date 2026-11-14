"""How much blight resistance can a mostly-American tree carry?

Data: Westbrook et al. 2026 (Science), Dryad SIData28: single-step GBLUP breeding values for the
blight resistance index, scaled 0 = C. dentata mean, 100 = C. mollissima mean, with Ancestry_HMM
estimates of each tree's C. dentata ancestry.
"""

import numpy as np
import pandas as pd

from . import dryad
from .results import DRYAD, write_result

FILE = "SIData28.tacf.blight.root.rot.height.blups.inoculated.11.1.2025.txt"
PURE = {"dentata", "mollissima", "LSA"}  # parents and wild survivors, not hybrids
BINS = [0, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 1.0001]
HALFWAY = 50  # halfway from American-level to Chinese-level resistance


def load(path) -> pd.DataFrame:
    d = pd.read_csv(path, sep="\t")
    d = d.rename(columns={"rootrotsurvival.blup": "rootrot", "dentata_ahmm": "american"})
    return d


def hybrids(d: pd.DataFrame) -> pd.DataFrame:
    h = d.dropna(subset=["blightindex", "american"])
    return h[~h.generation.isin(PURE) & h.generation.notna()].copy()


def bin_label(iv: pd.Interval) -> str:
    hi = min(iv.right, 1.0)
    return f"{iv.left * 100:.0f}–{hi * 100:.0f}%"


def by_ancestry(h: pd.DataFrame) -> pd.DataFrame:
    h = h.assign(band=pd.cut(h.american, BINS, right=False))
    g = h.groupby("band", observed=True).blightindex
    out = pd.DataFrame({
        "trees": g.size(),
        "median": g.median(),
        "p90": g.quantile(0.9),
        "max": g.max(),
        "share_halfway": g.apply(lambda s: (s >= HALFWAY).mean()),
    }).reset_index()
    out["band_lo"] = out.band.map(lambda iv: iv.left)
    out["band_hi"] = out.band.map(lambda iv: min(iv.right, 1.0))
    out["band"] = out.band.map(bin_label)
    return out.round(3)


def by_generation(d: pd.DataFrame, min_trees: int = 30) -> pd.DataFrame:
    g = (d.dropna(subset=["blightindex"]).groupby("generation")
         .agg(trees=("blightindex", "size"), median=("blightindex", "median"),
              p90=("blightindex", lambda s: s.quantile(0.9)),
              american=("american", "median")))
    return g[g.trees >= min_trees].sort_values("median").round(3).reset_index()


def summarize(h: pd.DataFrame, bands: pd.DataFrame, gens: pd.DataFrame,
              d: pd.DataFrame) -> list[str]:
    rho = h[["american", "blightindex"]].corr("spearman").iloc[0, 1]
    b = bands.set_index("band")
    hi_amer = h[h.american >= 0.85]
    top = hi_amer.nlargest(1, "blightindex").iloc[0]
    n_half_hi = int((hi_amer.blightindex >= HALFWAY).sum())
    g = gens.set_index("generation")
    hh = h.dropna(subset=["heightblup"])
    rho_h = hh[["blightindex", "heightblup"]].corr("spearman").iloc[0, 1]
    acc = d.blightindex_accuracy.dropna()
    return [
        (f"Across {len(h):,} genotyped hybrid trees, more American ancestry means less blight "
         f"resistance on average (Spearman ρ = {rho:.2f})."),
        (f"The median tree goes from {b.loc['0–50%', 'median']:.0f} (under 50% American) to "
         f"{b.loc['95–100%', 'median']:.0f} (95% or more), on a scale where 0 is the average "
         "American chestnut and 100 the average Chinese chestnut."),
        (f"The best trees do far better than the median. Among trees 85–95% American, the top "
         f"10% score at least {min(b.loc['85–90%', 'p90'], b.loc['90–95%', 'p90']):.0f}, and "
         f"{n_half_hi} of {len(hi_amer):,} trees that are at least 85% American score "
         f"{HALFWAY} or more (the best: {top.blightindex:.0f}, {top.american:.0%} American, "
         f"{top.generation})."),
        (f"BC3F2 trees, the parents chosen to produce restoration seed in the original backcross "
         f"plan, have a median of "
         f"just {g.loc['BC3F2', 'median']:.0f}, compared with {g.loc['F1', 'median']:.0f} for F1 "
         "hybrids. This matches the published conclusion that resistance was diluted by "
         "backcrossing."),
        (f"Resistance and height breeding values are positively related (ρ = {rho_h:.2f}, "
         f"n = {len(hh):,}). That need not mean resistance genes speed growth; a likely reason is "
         "that trees that resist blight keep their main stems and so grow taller."),
        (f"Breeding value accuracy averages {acc.mean():.2f} (range {acc.min():.2f}–"
         f"{acc.max():.2f}), so individual trees' scores carry real uncertainty; the patterns "
         "across thousands of trees are more reliable than any single value."),
    ]


def run(refresh: bool = False) -> dict:
    d = load(dryad.path(FILE))
    h = hybrids(d)
    bands = by_ancestry(h)
    gens = by_generation(d)
    findings = summarize(h, bands, gens, d)
    rng = np.random.default_rng(0)
    points = h[["american", "blightindex", "generation"]].round(4)
    return write_result(
        "resistance-tradeoff",
        title="Blight resistance versus American ancestry",
        summary="Genomic breeding values for 3,000+ hybrid trees show how much resistance "
                "is possible at each level of American ancestry.",
        question="How much blight resistance can a tree carry while staying mostly American?",
        method=(
            "We used the single-step GBLUP breeding values for the blight resistance index "
            "published by Westbrook et al. (2026), Dryad Supplementary Data 28. The index sums "
            "seven field observations (main stem alive, canker size and containment, exposed "
            "wood, canker shape, sporulation, stump sprouts) after adjusting for site, age and "
            "climate, and is scaled so that 0 is the average American chestnut and 100 the "
            "average Chinese chestnut. A breeding value predicts a tree's genetic merit from "
            "its own phenotype, its relatives' phenotypes and its genotype.\n\n"
            "American ancestry is the Ancestry_HMM estimate of *C. dentata* ancestry in the "
            "same file. We kept trees with both values and excluded pure species and wild "
            "survivors, leaving hybrids and backcrosses. We binned trees by ancestry and "
            "summarised each bin with pandas. These are the authors' breeding values; we did "
            "not re-estimate them."
        ),
        findings=findings,
        sources=[
            {"name": "Westbrook et al. 2026, Genomic approaches to accelerate American chestnut "
                     "restoration, Science", "url": "https://doi.org/10.1126/science.adw3225"},
            {"name": "Data: Dryad doi:10.5061/dryad.4xgxd25mj (CC0), Supplementary Data 28",
             "url": "https://doi.org/10.5061/dryad.4xgxd25mj"},
        ],
        tables={"bands": bands, "generations": gens,
                "points": points.sample(frac=1, random_state=rng.integers(1 << 31))},
        source=__file__,
        inputs=[{"name": "Westbrook et al. 2026 breeding values", "file": FILE, "how": DRYAD}],
    )
