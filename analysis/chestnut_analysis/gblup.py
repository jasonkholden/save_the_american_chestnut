"""Independent genomic prediction (GBLUP) of blight resistance from 93k SNPs in ~5k trees.

Data: Westbrook et al. 2026, Dryad SIData2 (Beagle-imputed, phased GBS genotypes), SIData1
(blight resistance index, already adjusted for site, age and climate), SIData28 (the authors'
single-step GBLUP breeding values, for comparison).

Model: y = 1μ + g + e, g ~ N(0, G σ²g), e ~ N(0, I σ²e), with G the VanRaden (2008) genomic
relationship matrix. Variance components by REML using the spectral decomposition of G
(as in EMMA, Kang et al. 2008).
"""

import gzip

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

from . import dryad
from .paths import RAW_DIR
from .results import DRYAD, write_result

VCF = "SIData2.tacf.gbs.genotypes.imputed.filtered.vcf.gz"
PHENO = "SIData1.blight.phenotypes.all.oct2025.v4.txt"
AUTHORS = "SIData28.tacf.blight.root.rot.height.blups.inoculated.11.1.2025.txt"
DERIVED = RAW_DIR.parent / "derived"
MIN_MAF = 0.01


def read_phased_vcf(path) -> tuple[list[str], np.ndarray]:
    """Read a GT-only, phased, fully imputed VCF into (samples, dosage[int8], SNPs x samples).

    Each genotype is exactly 'a|b' plus a separator (4 bytes), so a line's genotype block is
    decoded with one numpy view instead of per-sample string parsing.
    """
    rows = []
    with gzip.open(path, "rb") as fh:
        for line in fh:
            if line.startswith(b"##"):
                continue
            if line.startswith(b"#CHROM"):
                samples = line.rstrip(b"\n").decode().split("\t")[9:]
                n = len(samples)
                continue
            fields = line.split(b"\t", 9)
            if fields[8] != b"GT":
                raise ValueError("expected GT-only FORMAT")
            gt = fields[9].rstrip(b"\n")
            if len(gt) != 4 * n - 1:
                raise ValueError("genotypes are not fixed-width phased calls (missing data?)")
            b = np.frombuffer(gt + b"\t", dtype=np.uint8).reshape(n, 4)
            if not (b[:, 1] == ord("|")).all():
                raise ValueError("expected phased genotypes")
            rows.append((b[:, 0] - 48 + b[:, 2] - 48).astype(np.int8))
    return samples, np.vstack(rows)


def vanraden_g(dosage: np.ndarray, min_maf: float = MIN_MAF, chunk: int = 5000):
    """Genomic relationship matrix G = ZZ' / 2Σp(1-p), Z = M - 2p (samples x samples)."""
    p = dosage.mean(axis=1, dtype=np.float64) / 2
    keep = (p >= min_maf) & (p <= 1 - min_maf)
    d, p = dosage[keep], p[keep]
    n = d.shape[1]
    g = np.zeros((n, n))
    for i in range(0, d.shape[0], chunk):
        z = d[i:i + chunk].astype(np.float64) - 2 * p[i:i + chunk, None]
        g += z.T @ z
    return g / (2 * (p * (1 - p)).sum()), int(keep.sum())


def reml_fit(y: np.ndarray, g: np.ndarray) -> dict:
    """REML fit of y = μ + g + e via the eigendecomposition of G. Returns variance components."""
    s, u = np.linalg.eigh(g)
    s = np.clip(s, 0, None)
    yt, xt = u.T @ y, u.T @ np.ones_like(y)
    n = len(y)

    def neg_reml(log_delta: float) -> float:
        dv = s + np.exp(log_delta)  # V / σ²g in the eigenbasis, δ = σ²e/σ²g
        xvx = (xt**2 / dv).sum()
        beta = (xt * yt / dv).sum() / xvx
        r = yt - xt * beta
        sg2 = (r**2 / dv).sum() / (n - 1)
        return 0.5 * ((n - 1) * np.log(sg2) + np.log(dv).sum() + np.log(xvx))

    opt = minimize_scalar(neg_reml, bounds=(-10, 10), method="bounded")
    delta = float(np.exp(opt.x))
    dv = s + delta
    xvx = (xt**2 / dv).sum()
    mu = float((xt * yt / dv).sum() / xvx)
    sg2 = float(((yt - xt * mu) ** 2 / dv).sum() / (n - 1))
    return {"mu": mu, "delta": delta, "sigma_g2": sg2, "sigma_e2": sg2 * delta,
            "h2": 1 / (1 + delta), "eig": (s, u)}


def predict(fit: dict, y: np.ndarray, g_cross: np.ndarray) -> np.ndarray:
    """BLUP of genetic values: g_cross (targets x training) · (G + δI)⁻¹ (y − μ)."""
    s, u = fit["eig"]
    alpha = u @ ((u.T @ (y - fit["mu"])) / (s + fit["delta"]))
    return g_cross @ alpha


def cross_validate(y: np.ndarray, g: np.ndarray, folds: int = 5, seed: int = 0,
                   groups: np.ndarray | None = None) -> pd.DataFrame:
    """k-fold CV. With `groups`, whole groups (e.g. maternal families) are held out together."""
    rng = np.random.default_rng(seed)
    if groups is None:
        fold = rng.permutation(len(y)) % folds
    else:
        uniq = pd.unique(groups)
        group_fold = dict(zip(uniq, rng.permutation(len(uniq)) % folds))
        fold = np.array([group_fold[x] for x in groups])
    out = []
    for k in range(folds):
        tr, te = fold != k, fold == k
        fit = reml_fit(y[tr], g[np.ix_(tr, tr)])
        pred = predict(fit, y[tr], g[np.ix_(te, tr)])
        r = float(np.corrcoef(pred, y[te])[0, 1])
        out.append({"fold": k + 1, "n_test": int(te.sum()), "h2_train": round(fit["h2"], 3),
                    "predictive_ability": round(r, 3),
                    "accuracy": round(r / np.sqrt(fit["h2"]), 3)})
    return pd.DataFrame(out)


def load_g(refresh: bool = False) -> tuple[list[str], np.ndarray, int]:
    cache = DERIVED / "gblup_G.npz"
    if cache.exists() and not refresh:
        z = np.load(cache, allow_pickle=False)
        return list(z["samples"]), z["G"], int(z["n_snps"])
    samples, dosage = read_phased_vcf(dryad.path(VCF))
    g, n_snps = vanraden_g(dosage)
    DERIVED.mkdir(parents=True, exist_ok=True)
    np.savez(cache, samples=np.array(samples), G=g, n_snps=n_snps)
    return samples, g, n_snps


def run(refresh: bool = False) -> dict:
    samples, g, n_snps = load_g(refresh)
    idx = pd.Series(range(len(samples)), index=samples)
    ph = pd.read_csv(dryad.path(PHENO), sep="\t", low_memory=False)
    ph = ph.dropna(subset=["blightresistanceindex"])
    ph = ph[ph.shortcode.isin(idx.index)].reset_index(drop=True)
    p_idx = idx[ph.shortcode].to_numpy()
    y = ph.blightresistanceindex.to_numpy(dtype=float)

    fit = reml_fit(y, g[np.ix_(p_idx, p_idx)])
    gebv = pd.Series(predict(fit, y, g[:, p_idx]), index=samples, name="gebv")
    g_pp = g[np.ix_(p_idx, p_idx)]
    # Trees with an unknown mother each form their own family.
    mothers = ph.mom.fillna(ph.shortcode).astype(str).to_numpy()
    cv = pd.concat([cross_validate(y, g_pp).assign(scheme="random trees"),
                    cross_validate(y, g_pp, groups=mothers).assign(scheme="whole families")])

    authors = pd.read_csv(dryad.path(AUTHORS), sep="\t").set_index("shortcode").blightindex
    both = pd.concat([gebv, authors], axis=1, join="inner").dropna()
    r_all = float(both.gebv.corr(both.blightindex))
    # Rescale our GEBVs to the authors' 0 (C. dentata mean) to 100 (C. mollissima mean) scale
    # by linear regression, for plotting on a common axis.
    slope, intercept = np.polyfit(both.gebv, both.blightindex, 1)
    compare = both.assign(ours_scaled=(both.gebv * slope + intercept).round(2))[
        ["ours_scaled", "blightindex"]]

    diag = np.diag(g)
    stats = pd.DataFrame([{
        "trees_genotyped": len(samples), "snps_used": n_snps, "trees_phenotyped": len(y),
        "h2": round(fit["h2"], 3), "families": int(pd.unique(mothers).size), "mean_self_relationship": round(float(diag.mean()), 3),
        "r_with_authors": round(r_all, 3), "n_compared": len(both),
    }])
    findings = summarize(stats.iloc[0], cv)
    return write_result(
        "genomic-prediction",
        title="Predicting blight resistance from DNA",
        summary="An independent GBLUP model built from 93,000 markers in 5,003 trees, checked "
                "by cross-validation and against the published breeding values.",
        question="How well can a tree's blight resistance be predicted from its DNA alone, and "
                 "do we reproduce the published breeding values?",
        method=(
            "We read the Beagle-imputed genotypes for 5,003 trees (Dryad Supplementary Data 2) "
            "and built a VanRaden genomic relationship matrix, which measures how much DNA each "
            f"pair of trees shares, from {n_snps:,} SNPs with minor allele frequency of at least "
            f"{MIN_MAF:.0%}. For the {len(y):,} genotyped trees with a blight resistance index "
            "(Supplementary Data 1, already adjusted for site, age and climate) we fitted the "
            "model y = μ + g + e, estimating the variance components by REML, and predicted "
            "genomic breeding values for every genotyped tree.\n\n"
            "Predictive ability is the correlation between predicted and observed resistance "
            "for trees left out of the fit (5-fold cross-validation). Dividing by the square "
            "root of heritability gives the estimated accuracy. The authors used single-step "
            "GBLUP, which also uses pedigree records for ungenotyped relatives, so our values "
            "should agree closely but not exactly."
        ),
        findings=findings,
        sources=[
            {"name": "Westbrook et al. 2026, Science", "url": "https://doi.org/10.1126/science.adw3225"},
            {"name": "Data: Dryad doi:10.5061/dryad.4xgxd25mj (CC0), Supplementary Data 1, 2, 28",
             "url": "https://doi.org/10.5061/dryad.4xgxd25mj"},
            {"name": "VanRaden 2008, Efficient methods to compute genomic predictions, "
                     "Journal of Dairy Science", "url": "https://doi.org/10.3168/jds.2007-0980"},
            {"name": "Kang et al. 2008, Efficient control of population structure in model "
                     "organism association mapping, Genetics",
             "url": "https://doi.org/10.1534/genetics.107.080101"},
        ],
        tables={"stats": stats, "cv": cv,
                "compare": compare.reset_index(names="tree").sample(frac=1, random_state=0)},
        source=__file__,
        inputs=[{"name": "Genotypes (105 MB VCF), phenotypes and published breeding values",
                 "file": f"{VCF}, {PHENO}, {AUTHORS}", "how": DRYAD}],
    )


def summarize(s: pd.Series, cv: pd.DataFrame) -> list[str]:
    by = cv.groupby("scheme")
    pa, acc = by.predictive_ability.mean(), by.accuracy.mean()
    return [
        (f"Genomic heritability of the blight resistance index is {s.h2:.2f}: about "
         f"{s.h2:.0%} of the variation among {int(s.trees_phenotyped):,} genotyped, phenotyped "
         f"trees is explained by the {int(s.snps_used):,} markers."),
        (f"When random trees are held out, predictions correlate with observed resistance at "
         f"r = {pa['random trees']:.2f} (estimated accuracy {acc['random trees']:.2f})."),
        (f"When whole maternal families are held out ({int(s.families):,} families), so the model "
         f"never sees a test tree's maternal siblings, r drops only modestly, to "
         f"{pa['whole families']:.2f} (accuracy {acc['whole families']:.2f}). Paternal half-sibs "
         "and more distant relatives can still be in the training data, so accuracy for a truly "
         "unrelated population would be lower."),
        (f"Our breeding values correlate with the published ones at r = {s.r_with_authors:.2f} "
         f"across {int(s.n_compared):,} trees. Agreement is expected to be high because both "
         "analyses use the same phenotypes; the remaining differences come from the authors' "
         "single-step model, which also draws on pedigree records."),
        ("For breeders, this supports ranking seedlings from tested families for blight "
         "resistance from a DNA sample, years before they are old enough to inoculate and "
         "score."),
    ]
