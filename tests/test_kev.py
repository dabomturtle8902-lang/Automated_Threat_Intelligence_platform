import json
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from collectors.kev import URL, fetch, parse


class CatalogTests(unittest.TestCase):
    def test_latest_date_per_cve_newest_first(self):
        sample = Path(__file__).with_name("sample.json")
        data = json.loads(sample.read_text())
        data["vulnerabilities"].reverse()
        self.assertEqual(parse(data), [
            ("CVE-2099-1002", date(2099, 1, 3)),
            ("CVE-2099-1001", date(2099, 1, 2)),
        ])

    def test_empty_catalog(self):
        self.assertEqual(parse({"vulnerabilities": []}), [])

    def test_invalid_input(self):
        for bad in [None, {}, {"vulnerabilities": {}},
                    {"vulnerabilities": [{"cveID": "bad", "dateAdded": "2099-01-01"}]},
                    {"vulnerabilities": [{"cveID": "CVE-2099-1001", "dateAdded": "bad"}]}]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse(bad)

    @patch("collectors.kev.urlopen")
    def test_fetch(self, request):
        request.return_value.__enter__.return_value.read.return_value = b'{"vulnerabilities":[]}'
        self.assertEqual(fetch(), {"vulnerabilities": []})
        request.assert_called_once_with(URL, timeout=15)
