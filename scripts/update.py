import csv
import json
from pathlib import Path

import requests


def read_header(path: Path):
    with path.open(newline="", encoding="utf-8") as fh:
        return next(csv.reader(fh))


def download_csv(url: str, output: Path):
    response = requests.get(url, timeout=120)
    if response.status_code >= 400:
        print(f"Source blocked for {output.name}: {response.status_code} {url}")
        return
    if not response.text.strip():
        raise RuntimeError(f"Fetched empty payload from {url}")

    temp = output.with_name(f".{output.name}.tmp")
    temp.write_text(response.text, encoding="utf-8")

    if output.exists() and read_header(output) != read_header(temp):
        raise RuntimeError(f"Schema mismatch detected for {output.name}")

    temp.replace(output)
    print(f"Updated {output}")


def main():
    repo_root = Path(__file__).resolve().parents[1]
    datapackage = json.loads(
        (repo_root / "datapackage.json").read_text(encoding="utf-8")
    )

    target_map = {
        "data-csv": repo_root / "data" / "data.csv",
        "notes-csv": repo_root / "data" / "notes.csv",
    }

    for resource in datapackage.get("resources", []):
        name = resource.get("name")
        url = resource.get("url")
        if name in target_map and isinstance(url, str):
            download_csv(url, target_map[name])


if __name__ == "__main__":
    main()
