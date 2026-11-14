"""Population structure of wild American chestnut at climate-associated SNPs.

Data: Sandercock et al. 2024 (PNAS), Zenodo 10.5281/zenodo.10676843 (CC-BY 4.0):
18,483 SNPs associated with climate, genotyped in 356 wild trees from across the range.

Question: do these SNPs separate trees along the north-south climate gradient?
Caveat: the SNPs were *selected* for climate association, so this is a reproduction and
visualisation of the published signal, not an independent test of it.
"""

import re

import numpy as np
import pandas as pd

from .fetch import fetch
from .paths import RAW_DIR
from .results import AUTO, write_result
from .vcf import pca, read_vcf, standardize

ZENODO = "https://zenodo.org/api/records/10676843/files/{name}/content"
VCF_NAME = "wild_american_chestnut_18483_climate_associated_SNPs.vcf.gz"

# Approximate geographic centre (latitude, longitude) of each state, to ~1 degree. Trees are
# located only by the state code in their sample name, so this is a coarse position.
STATE_CENTRES = {
    "AL": (32.8, -86.8), "CT": (41.6, -72.7), "DE": (39.0, -75.5), "GA": (32.7, -83.4),
    "IN": (39.9, -86.3), "KY": (37.5, -85.3), "MA": (42.3, -71.8), "MD": (39.0, -76.8),
    "ME": (45.4, -69.2), "MI": (44.3, -85.4), "MS": (32.7, -89.7), "NC": (35.6, -79.4), "NH": (43.7, -71.6),
    "NJ": (40.2, -74.7), "NY": (42.9, -75.5), "OH": (40.3, -82.8), "PA": (40.9, -77.8),
    "RI": (41.7, -71.5), "SC": (33.9, -80.9), "TN": (35.9, -86.4), "VA": (37.5, -78.9),
    "VT": (44.1, -72.7), "WV": (38.6, -80.6),
}
REGIONS = {
    "North": {"ME", "NH", "VT", "MA", "RI", "CT", "NY", "NJ", "MI"},
    "Central": {"PA", "OH", "IN", "MD", "DE", "WV", "VA", "KY"},
    "South": {"NC", "TN", "SC", "GA", "AL", "MS"},
}
SITE_RE = re.compile(r"_([A-Z]{2})([A-Z]{3,6})(\d{2})_")


def parse_sample(name: str) -> dict:
    m = SITE_RE.search(name)
    state = m.group(1) if m and m.group(1) in STATE_CENTRES else None
    region = next((r for r, states in REGIONS.items() if state in states), None)
    lat, lon = STATE_CENTRES.get(state, (np.nan, np.nan))
    return {"sample": name, "site": m.group(0).strip("_") if m else None, "state": state,
            "region": region, "lat": lat, "lon": lon}


def build(vcf_path) -> tuple[pd.DataFrame, np.ndarray, pd.DataFrame]:
    variants, dosage = read_vcf(vcf_path)
    z, _freqs = standardize(dosage)
    scores, var = pca(z, n=4)
    trees = pd.DataFrame([parse_sample(s) for s in dosage.columns])
    for i in range(scores.shape[1]):
        trees[f"pc{i + 1}"] = scores[:, i].round(3)
    # Observed heterozygosity per tree: share of called SNPs that are heterozygous.
    called = dosage.notna().sum()
    trees["het"] = ((dosage == 1).sum() / called).round(4).to_numpy()
    trees["missing"] = (1 - called / len(dosage)).round(4).to_numpy()
    # Orient PC1 so it increases northward (sign of a PC is arbitrary).
    if trees[["pc1", "lat"]].corr(method="spearman").iloc[0, 1] < 0:
        trees["pc1"] = -trees["pc1"]
    info = pd.DataFrame({"n_snps_input": [len(dosage)], "n_snps_used": [z.shape[1]],
                         "n_trees": [z.shape[0]], "chromosomes": [variants.CHROM.nunique()]})
    return trees, var, info


def summarize(trees: pd.DataFrame, var: np.ndarray, info: pd.DataFrame
              ) -> tuple[list[str], pd.DataFrame, pd.DataFrame]:
    located = trees.dropna(subset=["lat"])
    rho_lat = located[["pc1", "lat"]].corr(method="spearman").iloc[0, 1]
    rho_lon = located[["pc2", "lon"]].corr(method="spearman").iloc[0, 1]
    regions = (trees.dropna(subset=["region"]).groupby("region")
               .agg(trees=("sample", "size"), pc1_median=("pc1", "median"),
                    pc1_sd=("pc1", "std"), het_mean=("het", "mean"))
               .reindex(["North", "Central", "South"]).round(3).reset_index())
    states = (located.groupby("state")
              .agg(trees=("sample", "size"), lat=("lat", "first"), region=("region", "first"),
                   pc1_median=("pc1", "median"), pc1_sd=("pc1", "std"))
              .sort_values("lat").round(2).reset_index())
    r = regions.set_index("region")
    north, south = trees[trees.region == "North"].pc1, trees[trees.region == "South"].pc1
    below = (south < north.min()).mean()
    widest = states[states.trees >= 10].nlargest(3, "pc1_sd")
    spread_text = ", ".join(f"{s.state} (SD {s.pc1_sd:.0f})" for s in widest.itertuples())
    nc_median = states.set_index("state").loc["NC", "pc1_median"]
    i = info.iloc[0]
    findings = [
        (f"{int(i.n_trees)} wild trees were genotyped at {int(i.n_snps_input):,} climate-associated "
        f"SNPs; {int(i.n_snps_used):,} passed the 1% minor-allele-frequency filter."),
        (f"The first principal component (PC1) explains {var[0] * 100:.1f}% of the variation and "
        f"rises with latitude (Spearman ρ = {rho_lat:.2f}, n = {len(located)} trees placed by "
        "their state). The coarse locations likely understate the true relationship."),
        (f"Northern trees cluster tightly on PC1 (SD {r.loc['North', 'pc1_sd']:.0f}), while "
        f"southern trees are spread widely (SD {r.loc['South', 'pc1_sd']:.0f}). "
        f"{below:.0%} of southern trees score below every northern tree."),
        (f"Much of the spread is within states. {spread_text} each contain trees at both ends "
        f"of PC1, while North Carolina trees (median {nc_median:.0f}) group with the north. "
        "A plausible explanation is elevation: mountain sites in the southern and central "
        "Appalachians have cooler, more northern climates than nearby lowlands. Testing that "
        "needs per-tree coordinates, which are not in the public file."),
        (f"PC2 explains {var[1] * 100:.1f}% and is only weakly related to longitude "
        f"(ρ = {rho_lon:.2f})."),
        (f"Mean heterozygosity at these SNPs is {regions.het_mean.min():.3f}–"
        f"{regions.het_mean.max():.3f} across regions. Because the SNPs were chosen for climate "
        "association, this is not a genome-wide diversity estimate."),
    ]
    return findings, regions, states


def run(refresh: bool = False) -> dict:
    vcf = fetch(ZENODO.format(name=VCF_NAME), RAW_DIR / "zenodo_10676843" / VCF_NAME,
                refresh=refresh)
    trees, var, info = build(vcf)
    findings, regions, states = summarize(trees, var, info)
    pcs = pd.DataFrame({"pc": [f"PC{i + 1}" for i in range(len(var))],
                        "variance_explained_pct": (var * 100).round(2)})
    return write_result(
        "climate-snps",
        title="Climate adaptation in wild American chestnut",
        summary="A PCA of 356 wild trees at 18,483 climate-associated SNPs, showing a "
                "north–south genetic gradient.",
        question="Do wild American chestnuts from the north and south of the range differ "
                 "genetically at the DNA variants linked to climate?",
        method=(
            "Genotypes come from Sandercock et al. (2024), who sequenced whole genomes of wild "
            "trees and identified SNPs associated with climate variables. We read the published "
            "VCF with pandas, coded each genotype as an alternate-allele count (0, 1, 2), "
            "dropped SNPs with minor allele frequency below 1%, standardised each SNP following "
            "Patterson et al. (2006), set missing genotypes to the mean, and ran a principal "
            "component analysis by singular value decomposition.\n\n"
            "Each tree's location is approximated by the centre of the US state in its sample "
            "name, so positions are accurate only to about a degree; a few trees could not be "
            "placed. **Important caveat:** these SNPs were selected because they correlate "
            "with climate, so a geographic pattern is expected. This analysis reproduces and "
            "visualises the published signal; it is not independent evidence for it. "
            "Coordinates in the VCF are from a pre-release *C. dentata* reference (chromosome "
            "lengths differ slightly from Ellis-1 v1.0), so positions cannot be compared "
            "directly with the current reference."
        ),
        findings=findings,
        sources=[
            {"name": "Sandercock et al. 2024, A genome-guided strategy for climate resilience in "
                     "American chestnut restoration populations, PNAS",
             "url": "https://doi.org/10.1073/pnas.2403505121"},
            {"name": "Data: Zenodo 10.5281/zenodo.10676843 (CC-BY 4.0)",
             "url": "https://doi.org/10.5281/zenodo.10676843"},
            {"name": "Patterson, Price & Reich 2006, Population structure and eigenanalysis, "
                     "PLoS Genetics",
             "url": "https://doi.org/10.1371/journal.pgen.0020190"},
        ],
        tables={"trees": trees.drop(columns=["sample"]), "regions": regions, "states": states,
                "variance": pcs, "input": info},
        source=__file__,
        inputs=[{"name": "Sandercock et al. 2024 climate SNP VCF (Zenodo 10676843)", "file": VCF_NAME,
                 "how": AUTO}],
    )
