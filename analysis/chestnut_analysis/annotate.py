"""Functional names for Ellis-1 (C. dentata) genes by protein similarity to C. sativa RefSeq.

NCBI's copy of the Ellis-1 annotation (GCA_047496805.1) labels every protein "hypothetical
protein". European chestnut (C. sativa, GCF_040712315.1) has an NCBI RefSeq annotation with
curated product names. Same genus, so most genes have a clear one-to-one match: we align the
longest Ellis protein per gene with DIAMOND and transfer the best hit's name when the match is
strong (≥ 70% identity over ≥ 70% of both proteins).
"""

import shutil
import subprocess
import zipfile

import pandas as pd

from .fetch import fetch
from .paths import RAW_DIR

NCBI = "https://api.ncbi.nlm.nih.gov/datasets/v2/genome/accession/{acc}/download?include_annotation_type=PROT_FASTA"
ELLIS, SATIVA = "GCA_047496805.1", "GCF_040712315.1"
DERIVED = RAW_DIR.parent / "derived"
MIN_IDENT, MIN_COV = 70.0, 0.70
OUT_COLS = ["qseqid", "sseqid", "pident", "length", "qlen", "slen", "evalue", "bitscore", "stitle"]


def proteins(acc: str, refresh: bool = False):
    z = fetch(NCBI.format(acc=acc), RAW_DIR / "ncbi" / f"{acc}.proteins.zip", refresh=refresh)
    out = RAW_DIR / "ncbi" / f"{acc}.protein.faa"
    if not out.exists() or refresh:
        with zipfile.ZipFile(z) as zf:
            out.write_bytes(zf.read(f"ncbi_dataset/data/{acc}/protein.faa"))
    return out


def read_fasta(path) -> pd.DataFrame:
    recs, header, seq = [], None, []
    with open(path) as fh:
        for line in fh:
            if line.startswith(">"):
                if header:
                    recs.append((header, "".join(seq)))
                header, seq = line[1:].strip(), []
            else:
                seq.append(line.strip())
    if header:
        recs.append((header, "".join(seq)))
    df = pd.DataFrame(recs, columns=["header", "seq"])
    df["id"] = df.header.str.split(" ", n=1).str[0]
    return df


def ellis_longest(fasta) -> pd.DataFrame:
    """One protein per gene. Locus tags ACB092_01G000100 correspond to Caden.01G000100."""
    df = read_fasta(fasta)
    df["gene"] = df.header.str.extract(r"(ACB092_\w+)")[0].str.replace("ACB092_", "Caden.")
    df = df.dropna(subset=["gene"]).assign(n=lambda d: d.seq.str.len())
    return df.sort_values("n", ascending=False).drop_duplicates("gene")


def clean_name(stitle: pd.Series) -> pd.Series:
    """'XP_1.1 TMV resistance protein N-like isoform X2 [Castanea sativa]' -> 'TMV resistance protein N-like'."""
    return (stitle.str.split(" ", n=1).str[1]
            .str.replace(r"\s*\[Castanea sativa\]$", "", regex=True)
            .str.replace(r"\s+isoform [\w.]+$", "", regex=True))


def run_diamond(query, db_fasta, out, threads: int = 8) -> pd.DataFrame:
    if shutil.which("diamond") is None:
        raise RuntimeError("DIAMOND is required: brew install diamond (or conda install diamond)")
    db = out.with_suffix(".dmnd")
    subprocess.run(["diamond", "makedb", "--in", str(db_fasta), "-d", str(db), "--quiet"],
                   check=True)
    subprocess.run(["diamond", "blastp", "-q", str(query), "-d", str(db), "-o", str(out),
                    "--sensitive", "-k", "1", "-e", "1e-10", "-p", str(threads), "--quiet",
                    "--outfmt", "6", *OUT_COLS], check=True)
    return pd.read_csv(out, sep="\t", names=OUT_COLS)


def gene_names(refresh: bool = False) -> pd.DataFrame:
    """Table of Ellis gene -> transferred name, identity and coverage (cached)."""
    cache = DERIVED / "ellis_gene_names.parquet"
    if cache.exists() and not refresh:
        return pd.read_parquet(cache)
    DERIVED.mkdir(parents=True, exist_ok=True)
    ellis = ellis_longest(proteins(ELLIS, refresh))
    query = DERIVED / "ellis_longest.faa"
    query.write_text("".join(f">{r.gene}\n{r.seq}\n" for r in ellis.itertuples()))
    hits = run_diamond(query, proteins(SATIVA, refresh), DERIVED / "ellis_vs_sativa.tsv")
    hits = hits.rename(columns={"qseqid": "gene", "sseqid": "sativa_protein"})
    hits["qcov"] = hits.length / hits.qlen
    hits["scov"] = hits.length / hits.slen
    hits["name"] = clean_name(hits.stitle)
    hits["confident"] = ((hits.pident >= MIN_IDENT) & (hits.qcov >= MIN_COV)
                         & (hits.scov >= MIN_COV))
    out = ellis[["gene"]].merge(
        hits[["gene", "sativa_protein", "name", "pident", "qcov", "scov", "confident"]],
        on="gene", how="left")
    out["confident"] = out.confident.astype("boolean").fillna(False).astype(bool)
    out.to_parquet(cache)
    return out
