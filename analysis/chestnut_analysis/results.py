"""Results are JSON documents in analysis/results/<id>.json, served by the backend.

Shape: {id, title, summary, question, method, findings[], sources[], generated, tables{name: rows}}
"""

import json
from datetime import date

import pandas as pd

from .paths import RESULTS_DIR


def _records(df: pd.DataFrame) -> list[dict]:
    # to_json handles NaN -> null and numpy types; round-trip to plain Python objects.
    return json.loads(df.to_json(orient="records"))


def write_result(result_id: str, *, title: str, summary: str, question: str, method: str,
                 findings: list[str], sources: list[dict], tables: dict[str, pd.DataFrame]) -> dict:
    doc = {
        "id": result_id,
        "title": title,
        "summary": summary,
        "question": question,
        "method": method,
        "findings": findings,
        "sources": sources,
        "generated": date.today().isoformat(),
        "tables": {name: _records(df) for name, df in tables.items()},
    }
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / f"{result_id}.json").write_text(json.dumps(doc, indent=1) + "\n")
    return doc
