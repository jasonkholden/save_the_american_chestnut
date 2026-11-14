"""Download helpers with an on-disk cache. Every remote file is fetched once into data/raw/."""

import json
import time
import urllib.request
from pathlib import Path

USER_AGENT = "chestnut-analysis/0.1 (+https://github.com/; research use)"


def fetch(url: str, dest: Path, *, refresh: bool = False, retries: int = 3) -> Path:
    if dest.exists() and not refresh:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                tmp = dest.with_suffix(dest.suffix + ".part")
                tmp.write_bytes(resp.read())
                tmp.replace(dest)
                return dest
        except OSError:
            if attempt == retries - 1:
                raise
            time.sleep(2**attempt)
    return dest


def fetch_json(url: str, dest: Path, *, refresh: bool = False) -> dict:
    return json.loads(fetch(url, dest, refresh=refresh).read_text())
