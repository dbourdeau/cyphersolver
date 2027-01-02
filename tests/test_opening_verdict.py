import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "docs"))
import _build_site as site


class OpeningVerdict(unittest.TestCase):
    """"Deciphered in full" is said only when every cipher word is sure (Daniel, 2 January 2027)."""

    def line(self, **page):
        page = dict(slug="x", method=site.M.CT, extent="complete", parts=[], **page)
        return site.OP.verdict(page, "")

    def test_share_of_words(self):
        words = dict(frac_unit="words", frac_src="read")
        self.assertIn("<b>Deciphered: 76% of the cipher words are sure.</b>", self.line(frac=.76, **words))
        self.assertIn("<b>Deciphered: 99.7% of the cipher words are sure.</b>", self.line(frac=.997, **words))
        self.assertIn("<b>Deciphered: 99.9% of the cipher words are sure.</b>", self.line(frac=.9998, **words))
        self.assertIn("<b>Deciphered in full.</b>", self.line(frac=1.0, **words))

    def test_no_claim_without_a_word_count(self):
        self.assertIn("<b>Deciphered.</b>", self.line(frac=None))
        self.assertIn("<b>Deciphered.</b>", self.line(frac=1.0, frac_unit="tokens", frac_src="read"))

    def test_every_page(self):
        for page in site.PAGES:
            with self.subTest(slug=page["slug"]):
                s = site.OP.verdict(page, site.outcome_html(page))
                if "in full" in s:
                    self.assertGreaterEqual(page["frac"], 1)


if __name__ == "__main__":
    unittest.main()
