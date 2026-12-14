import html
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "docs"))
import _build_site as site


class CitationCredit(unittest.TestCase):
    def test_individual_cipher(self):
        slug = "ljs51-cipher-88v-10"
        page = next(p for p in site.PAGES if p["slug"] == slug)
        rec = {"first": "2026-11-29", "updated": "2026-12-13"}
        block = site.cite_html(page, rec)
        visible = re.search(r'<p class="citetext">(.*?)</p>', block)[1]
        citation, bib = re.findall(r'data-copy="([^"]*)"', block)
        self.assertEqual(visible, citation)
        self.assertTrue(html.unescape(citation).startswith("Cameron Wendt and Daniel Bourdeau, "))
        self.assertIn("author = {Cameron Wendt and Daniel Bourdeau}", html.unescape(bib))
        article = site.structured_data(slug, "", page, rec, "", "")[0]
        authors = json.loads(article.split(">", 1)[1].split("</script>")[0])["author"]
        self.assertEqual([a["name"] for a in authors], ["Cameron Wendt", "Daniel Bourdeau"])

    def test_overlapping_credits(self):
        check = {"who": "dudout", "role": "verification"}
        solve = {"who": "cameronswendt", "role": "solution"}
        page = {"credits": [check], "page_credits": [solve, check]}
        names = ["Cameron Wendt", "Brice Dudout"]
        self.assertEqual(site.cite_authors(page), names + ["Daniel Bourdeau"])
        for provenance in ("mixed", "contributed"):
            self.assertEqual(site.cite_authors(dict(page, provenance=provenance)), names)

    def test_source_credit_only(self):
        page = {"page_credits": [{"who": "contemporary", "role": "key or decipherment used"}]}
        self.assertEqual(site.cite_authors(page), ["Daniel Bourdeau"])
