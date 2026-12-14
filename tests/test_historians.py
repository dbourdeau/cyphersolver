"""Regression checks for the historian invitations, sources and credits."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs"))
import _credits as credits
import _historians as history
import _manifest as manifest


class HistoriansTest(unittest.TestCase):
    def test_project_links(self):
        slugs = {page["slug"] for page in manifest.PAGES}
        self.assertEqual(len(history.PROJECTS), len(history.DATA["projects"]))
        for slug, project in history.PROJECTS.items():
            with self.subTest(slug=slug):
                self.assertIn(slug, slugs)
                card = history.card(project)
                self.assertIn(f'href="{slug}.html#texts"', card)
                self.assertIn(f'data-topic="{slug}"', card)
                self.assertIn(f'href="historians.html#{slug}"', history.invitation(slug))
                self.assertTrue(project["status"] and project["reading"])
        self.assertEqual(history.invitation("unlisted"), "")

    def test_publication(self):
        slug = next(iter(history.PROJECTS))
        item = dict(url="https://doi.org/example", title="A & B", authors="Researcher",
                    venue="Journal", year="2026", abstract="<summary>", projects=[slug])
        html = history.publication(item)
        self.assertIn("A &amp; B", html)
        self.assertIn("&lt;summary&gt;", html)
        self.assertIn(f'href="{slug}.html"', html)
        with self.assertRaises(ValueError):
            history.publication(dict(item, url="invalid"))

    def test_research_credit(self):
        role = "historical research"
        schema = json.loads((ROOT / "profile.schema.json").read_text(encoding="utf-8"))
        roles = schema["properties"]["outcome"]["properties"]["credits"]["items"]["properties"]["role"]["enum"]
        self.assertIn(role, roles)
        self.assertIn(role, credits.DIRECT)
        self.assertIn(role, credits.ROLE_LABEL)
        self.assertIn(role, credits.ROLE_SHORT)
