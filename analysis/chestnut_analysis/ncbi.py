"""NCBI Datasets v2 API: assembly and chromosome reports (open, no key needed)."""

from .fetch import fetch_json
from .paths import RAW_DIR

API = "https://api.ncbi.nlm.nih.gov/datasets/v2"


def dataset_report(accession: str, *, refresh: bool = False) -> dict:
    data = fetch_json(f"{API}/genome/accession/{accession}/dataset_report",
                      RAW_DIR / "ncbi" / f"{accession}.dataset_report.json", refresh=refresh)
    reports = data.get("reports", [])
    if not reports:
        raise LookupError(f"NCBI returned no report for {accession}")
    return reports[0]


def chromosome_report(accession: str, *, refresh: bool = False) -> list[dict]:
    data = fetch_json(
        f"{API}/genome/accession/{accession}/sequence_reports"
        "?role_filters=assembled-molecule&page_size=100",
        RAW_DIR / "ncbi" / f"{accession}.chromosomes.json", refresh=refresh)
    return data.get("reports", [])
