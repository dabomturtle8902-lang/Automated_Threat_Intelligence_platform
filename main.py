"""Show the newest entries in a CISA KEV catalog."""
import argparse
import json
from pathlib import Path

from collectors.kev import URL, fetch, parse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, help="Read local JSON instead of contacting CISA")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else fetch()
        entries = parse(data)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Cannot read catalog: {exc}\n")
    print(f"Source: {args.file or URL}")
    print(f"Unique CVEs: {len(entries)}")
    for cve, added in entries[:5]:
        print(f"{added}  {cve}")


if __name__ == "__main__":
    main()
