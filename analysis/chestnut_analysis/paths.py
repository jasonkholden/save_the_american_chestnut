import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = Path(os.environ.get("CHESTNUT_RAW_DIR", REPO_ROOT / "data" / "raw"))
RESULTS_DIR = Path(os.environ.get("CHESTNUT_RESULTS_DIR", REPO_ROOT / "analysis" / "results"))
