"""Date and route regression tests for profile-generated Atlas letters."""
from datetime import date, timedelta
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import atlas_places as atlas


def position(year, label):
    return atlas.year_of({"year": year, "date": label})


class AtlasPlacesTest(unittest.TestCase):
    def test_iso_days_are_ordered_and_stay_in_their_year(self):
        for year in (1900, 2000):
            first = date(year, 1, 1)
            count = (date(year + 1, 1, 1) - first).days
            values = [position(year, (first + timedelta(days=i)).isoformat()) for i in range(count)]
            self.assertEqual(values[0], year)
            self.assertLess(values[-1], year + 1)
            self.assertTrue(all(a < b for a, b in zip(values, values[1:])))

    def test_equivalent_labels(self):
        for label in ("29 February 2000", "Feb. 29, 2000", "29 Feb 2000 (received)"):
            self.assertEqual(position(2000, label), position(2000, "2000-02-29"))
        self.assertEqual(position(1446, "31 Dec 1446"), position(1446, "1446-12-31"))
        self.assertEqual(position(1909, "1909-02-26"), position(1909, "26 February 1909"))
        self.assertEqual(position(1553, "1553-06-16 (catalogued 16 Jun 1563)"),
                         position(1553, "16 June 1553"))

    def test_range_and_dual_dates(self):
        label = "Dispatched 31 December 1896, received 1 January 1897"
        self.assertEqual(position(1896, label), position(1896, "1896-12-31"))
        self.assertEqual(position(1897, label), 1897)
        self.assertEqual(position(1674, "31 December 1673 / 10 January 1674"),
                         position(1674, "1674-01-10"))
        self.assertEqual(position(1583, "14 Aug - 26 Sep 1583"), position(1583, "1583-08-14"))
        self.assertEqual(position(1479, "13 January 1478 st. fior."), position(1479, "1479-01-13"))
        self.assertEqual(position(1675, "18/28 Novembris 1675"), position(1675, "1675-11-28"))

    def test_incomplete_or_invalid(self):
        self.assertIsNone(position("unknown", "undated"))
        for label in ("1900", None, "1900-02-29", "1900-13-01", "1901-01-07"):
            self.assertEqual(position(1900, label), 1900.5)
        self.assertEqual(position(1900, "May 1900"), position(1900, "1900-05-15"))

    def test_vancouver_profile_has_two_mappable_letters(self):
        path = ROOT / "targets" / "vancouver1916" / "profile.json"
        docs = json.loads(path.read_text(encoding="utf-8"))["documents"]
        places = atlas.gazetteer({"places": {}})
        self.assertIn("Vancouver", places)
        self.assertIn("Beijing", places)
        for doc_id in ("scan31", "scan22"):
            doc = next(d for d in docs if d["id"] == doc_id)
            self.assertEqual(atlas.ends_of(doc, places), ("Beijing", "Vancouver"))
