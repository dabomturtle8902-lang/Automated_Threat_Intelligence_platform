"""Read public CISA catalog metadata without visiting links in its records."""
import json
import re
from datetime import date
from urllib.request import urlopen

URL = "https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json"


def fetch():
    with urlopen(URL, timeout=15) as response:
        return json.load(response)


def parse(catalog):
    rows = catalog.get("vulnerabilities") if isinstance(catalog, dict) else None
    if not isinstance(rows, list):
        raise ValueError("Expected a vulnerabilities array")
    records = {}
    for index, row in enumerate(rows):
        try:
            key = row["cveID"]
            if not re.fullmatch(r"CVE-[0-9]{4}-[0-9]{4,}", key):
                raise ValueError
            added = date.fromisoformat(row["dateAdded"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Invalid CVE or date at index {index}") from exc
        records[key] = max(added, records.get(key, added))
    return sorted(records.items(), key=lambda item: (item[1], item[0]), reverse=True)
