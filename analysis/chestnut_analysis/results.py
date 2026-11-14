"""Results are JSON documents in analysis/results/<id>.json, served by the backend.

Shape: {id, title, summary, question, method, findings[], sources[], generated, tables{name: rows}}
"""

import json
from datetime import date
from pathlib import Path

import pandas as pd

from .paths import REPO_ROOT, RESULTS_DIR

# How each kind of input is obtained, shown on the site under "Run it yourself".
AUTO = "Downloaded automatically on first run and cached in data/raw/."
DRYAD = ("Dryad blocks scripted downloads. Download the dataset zip from "
         "[doi:10.5061/dryad.4xgxd25mj](https://doi.org/10.5061/dryad.4xgxd25mj) into `data/raw/` "
         "(it is extracted automatically), or set `DRYAD_TOKEN` to a Dryad API token.")


def reproduction(result_id: str, source: str, inputs: list[dict]) -> dict:
    """Where the code lives and how to rerun it."""
    src = Path(source).resolve().relative_to(REPO_ROOT).as_posix()
    tests = f"analysis/tests/test_{Path(source).stem}.py"
    return {
        "source": src,
        "tests": tests if (REPO_ROOT / tests).exists() else None,
        "command": f"python -m chestnut_analysis {result_id}",
        "steps": [
            {"text": "Set up the Python environment (once), from the project root",
             "code": "make setup"},
            {"text": "Run this analysis", "code": f"cd analysis && ../.venv/bin/python -m "
                                                  f"chestnut_analysis {result_id}"},
            {"text": "Run its tests", "code": f"cd analysis && ../.venv/bin/pytest {tests[9:]}"
             if (REPO_ROOT / tests).exists() else "make test"},
            {"text": "Rerun every analysis", "code": "make analyses"},
        ],
        "inputs": inputs,
        "output": f"analysis/results/{result_id}.json",
    }


def _records(df: pd.DataFrame) -> list[dict]:
    # to_json handles NaN -> null and numpy types; round-trip to plain Python objects.
    return json.loads(df.to_json(orient="records"))


def write_result(result_id: str, *, title: str, summary: str, question: str, method: str,
                 findings: list[str], sources: list[dict], tables: dict[str, pd.DataFrame],
                 source: str | None = None, inputs: list[dict] | None = None) -> dict:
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
    if source:
        doc["reproduce"] = reproduction(result_id, source, inputs or [])
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / f"{result_id}.json").write_text(json.dumps(doc, indent=1) + "\n")
    return doc
