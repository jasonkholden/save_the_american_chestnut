"""Minimal VCF -> pandas reader for biallelic GT-only files (small enough to hold in memory)."""

import gzip
import io
from pathlib import Path

import numpy as np
import pandas as pd

GT_CODES = {"0/0": 0, "0|0": 0, "0/1": 1, "1/0": 1, "0|1": 1, "1|0": 1, "1/1": 2, "1|1": 2}


def read_vcf(path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (variants, dosage). dosage is SNPs x samples, alt-allele count 0/1/2, NaN missing."""
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as fh:
        lines = [ln for ln in fh if not ln.startswith("##")]
    df = pd.read_csv(io.StringIO("".join(lines)), sep="\t", dtype=str)
    df = df.rename(columns={"#CHROM": "CHROM"})
    fixed = ["CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO", "FORMAT"]
    if not (df["FORMAT"] == "GT").all():
        raise ValueError("Only GT-only VCFs are supported")
    variants = df[["CHROM", "POS", "ID", "REF", "ALT"]].copy()
    variants["POS"] = variants["POS"].astype(int)
    samples = df.drop(columns=fixed)
    dosage = samples.apply(lambda col: col.map(GT_CODES)).astype("float32")
    dosage.index = variants["ID"]
    return variants, dosage


def standardize(dosage: pd.DataFrame, min_maf: float = 0.01) -> tuple[np.ndarray, pd.Series]:
    """Patterson et al. (2006) scaling: centre by 2p, scale by sqrt(p(1-p)); impute missing as 0.

    Returns (samples x kept-SNPs matrix, allele frequency of kept SNPs).
    """
    p = dosage.mean(axis=1, skipna=True) / 2
    keep = (p >= min_maf) & (p <= 1 - min_maf)
    d, p = dosage[keep], p[keep]
    z = d.sub(2 * p, axis=0).div(np.sqrt(p * (1 - p)), axis=0).fillna(0.0)
    return z.T.to_numpy(dtype="float64"), p


def pca(x: np.ndarray, n: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """PCA by SVD on an already-centred matrix. Returns (scores, variance explained fraction)."""
    x = x - x.mean(axis=0)
    u, s, _ = np.linalg.svd(x, full_matrices=False)
    var = s**2 / (s**2).sum()
    return u[:, :n] * s[:n], var[:n]
