import html
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "docs"))
import _build_site as site


class CitationCredit(unittest.TestCase):
    def render(self, slug, page=None):
        if page is None:
            page = next(p for p in site.PAGES if p["slug"] == slug)
        rec = {"first": "2026-11-29", "updated": "2026-12-13"}
        markup = (site.credits_html(page) + site.cite_html(page, rec)
                  + "".join(site.structured_data(slug, "", page, rec, "", "")))
        site.check_citation(page, markup)
        return page, markup

    def test_all_registered_writeups(self):
        for page in site.PAGES:
            with self.subTest(slug=page["slug"]):
                self.render(page["slug"], page)

    def test_grouped_transcription_credit(self):
        page, markup = self.render("wilkinson1789")
        names = ["Christopher Chu", "Raphael Valenti", "Kevin Knight", "Adrian Rollett", "Daniel Bourdeau"]
        self.assertEqual(site.cite_authors(page), names)
        self.assertIn("author = {" + " and ".join(names) + "}", markup)

    def test_consistent_omission_across_all_formats_is_rejected(self):
        page, _ = self.render("ljs51-cipher-88v-10")
        missing = dict(page, page_credits=[])
        rec = {"first": "2026-11-29", "updated": "2026-12-13"}
        broken = site.credits_html(page) + site.cite_html(missing, rec)
        broken += "".join(site.structured_data(page["slug"], "", missing, rec, "", ""))
        with self.assertRaisesRegex(ValueError, "Cameron Wendt"):
            site.check_citation(page, broken)

    def test_each_output_is_checked(self):
        page, markup = self.render("ljs51-cipher-88v-10")
        for old, new in [
            ('class="citetext">Cameron Wendt and ', 'class="citetext">'),
            ('data-copy="Cameron Wendt and ', 'data-copy="'),
            ("author = {Cameron Wendt and Daniel Bourdeau}", "author = {Daniel Bourdeau and Cameron Wendt}"),
            ('"@type":"Person","name":"Daniel Bourdeau"', '"@type":"Organization","name":"Daniel Bourdeau"'),
            ('id="cite"', 'id="missing"'),
        ]:
            with self.subTest(old=old), self.assertRaisesRegex(ValueError, page["slug"]):
                site.check_citation(page, markup.replace(old, new))

    def test_unknown_page_contributor_is_rejected(self):
        page, markup = self.render("ljs51-cipher-88v-10")
        with self.assertRaisesRegex(ValueError, "unknown credit"):
            site.check_citation(dict(page, page_credits=[{"who": "typo", "role": "solution"}]), markup)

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
