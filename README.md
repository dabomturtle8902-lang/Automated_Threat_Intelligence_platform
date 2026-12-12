# Automated_Threat_Intelligence_platform
platform for protection

### ThreatIntel AI

The first Python collector counts unique CVEs and displays the five most recent additions to [CISA’s Known Exploited Vulnerabilities catalog](https://github.com/cisagov/kev-data). A listing means CISA has evidence of exploitation in the wild. It does not establish that your systems are affected. Compare affected products and versions with your inventory before taking action.

### Run from the project directory

Use Python 3.10 or newer on macOS or Linux. All dependencies are in the Python standard library.

```sh
python3 -m venv .venv
source .venv/bin/activate
python main.py --file tests/sample.json
python -m unittest discover -s tests -v
python main.py
```

The offline example has three fictional rows. Expect two unique CVEs, with CVE-2099-1002 first. The final command downloads the catalog from CISA’s GitHub mirror. Results depend on the available snapshot.

### How it works

1. The CLI selects a local file or calls remote fetch with a 15-second socket timeout.
2. The parser validates IDs and dates. Invalid records stop processing with an index so a broken feed cannot silently look empty.
3. A dictionary keeps the latest addition date for each CVE. Sorting uses that date, then ID for consistent ties.

Try changing a sample date to an impossible day and observe the error. Restore the fixture before running tests again.

Next milestone: retain source and retrieval time alongside records in SQLite so changes can be compared across runs.
