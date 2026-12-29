"""The Atlas's chapters: every letter is on the map, and every quotation is in the file it names."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs"))
import _atlas_data as atlas


class AtlasStoriesTest(unittest.TestCase):
    def setUp(self):
        self.stories = json.loads((ROOT / "docs" / "atlas_stories.json").read_text(encoding="utf-8"))

    def test_steps_match_their_sources(self):
        self.assertEqual(atlas.step_problems(self.stories), [])

    def test_a_changed_quotation_is_caught(self):
        story = next(s for s in self.stories if s.get("steps"))
        story["steps"][0]["quote"] = "words that are in no letter"
        self.assertEqual(len(atlas.step_problems([story])), 1)

    def test_letters_are_on_the_map(self):
        self.assertEqual(atlas.check_stories(), len(self.stories))


if __name__ == "__main__":
    unittest.main()
