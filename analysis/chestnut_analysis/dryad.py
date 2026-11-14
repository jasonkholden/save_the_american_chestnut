"""Access to the Westbrook et al. 2026 Dryad dataset (doi:10.5061/dryad.4xgxd25mj, CC0).

Dryad refuses unauthenticated scripted downloads, so files come from either:
  1. the dataset zip downloaded in a browser and placed in data/raw/ (extracted automatically), or
  2. the Dryad API with a token in the DRYAD_TOKEN environment variable.
"""

import os
import urllib.request
import zipfile

from .paths import RAW_DIR

DOI = "10.5061/dryad.4xgxd25mj"
DIR = RAW_DIR / "dryad_4xgxd25mj"
ZIP_GLOB = "doi_10_5061_dryad_4xgxd25mj__v*.zip"
API = "https://datadryad.org/api/v2"
VERSION_ID = 415335  # dataset version listed on 2026-11-13


def _extract_zip() -> bool:
    zips = sorted(RAW_DIR.glob(ZIP_GLOB))
    if not zips:
        return False
    with zipfile.ZipFile(zips[-1]) as zf:
        for member in zf.namelist():
            # Only flat file names: refuse anything that could escape the target directory.
            if "/" in member or "\\" in member or member.startswith("."):
                raise ValueError(f"Unexpected path in Dryad zip: {member!r}")
        DIR.mkdir(parents=True, exist_ok=True)
        zf.extractall(DIR)
    return True


def _download_with_token(name: str, token: str) -> None:
    import json

    req = urllib.request.Request(f"{API}/versions/{VERSION_ID}/files?per_page=100",
                                 headers={"Authorization": f"Bearer {token}"})
    files = json.load(urllib.request.urlopen(req, timeout=60))["_embedded"]["stash:files"]
    match = next((f for f in files if f["path"] == name), None)
    if match is None:
        raise FileNotFoundError(f"{name} is not in Dryad version {VERSION_ID}")
    href = "https://datadryad.org" + match["_links"]["stash:download"]["href"]
    req = urllib.request.Request(href, headers={"Authorization": f"Bearer {token}"})
    DIR.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(req, timeout=600) as resp:
        (DIR / name).write_bytes(resp.read())


def path(name: str):
    """Local path to a Dryad file, extracting or downloading it if needed."""
    p = DIR / name
    if p.exists():
        return p
    if _extract_zip() and p.exists():
        return p
    if token := os.environ.get("DRYAD_TOKEN"):
        _download_with_token(name, token)
        return p
    raise FileNotFoundError(
        f"{name} not found. Download the dataset zip from https://doi.org/{DOI} into "
        f"{RAW_DIR}/ or set DRYAD_TOKEN to a Dryad API token.")
