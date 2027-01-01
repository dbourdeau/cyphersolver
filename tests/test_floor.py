"""The short-text floor in docs/_texts.reading_problems (README Conventions, 19 Nov 2026)."""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'docs'))
import _texts


def profile(**entry):
    base = {'doc': 'a', 'state': 'read', 'translation': 't.md', 'language': 'fr',
            'reading_review': {'grade': 'A', 'by': 'x', 'date': '2026-11-19', 'note': 'n'}}
    base.update(entry)
    return {'outcome': {'class': 'read', 'texts': [base]}}


def hard(**entry):
    with tempfile.TemporaryDirectory() as d:
        return _texts.reading_problems(pathlib.Path(d), profile(**entry), score=False)[0]


class Floor(unittest.TestCase):
    def test_over_bar_needs_nothing(self):
        self.assertEqual(hard(read_share=0.96), [])

    def test_under_bar_without_floor_is_refused(self):
        h = hard(read_share=0.69)
        self.assertEqual(len(h), 1)
        self.assertIn('floor_used', h[0])

    def test_five_codes_two_holes(self):
        self.assertEqual(hard(read_share=3 / 5, floor_used=True, cipher_words=5, holes=2), [])

    def test_five_percent_beats_two_holes_only_from_forty_words(self):
        # 39 words: at most max(2, 1.95) = 2 holes
        self.assertEqual(hard(read_share=37 / 39, floor_used=True, cipher_words=39, holes=2), [])
        self.assertEqual(len(hard(read_share=29 / 39, floor_used=True, cipher_words=39, holes=10)), 1)

    def test_forty_words_never_get_the_floor(self):
        h = hard(read_share=29 / 40, floor_used=True, cipher_words=40, holes=11)
        self.assertEqual(len(h), 1)
        self.assertIn('40 or more', h[0])

    def test_share_must_match_the_counts(self):
        h = hard(read_share=0.6, floor_used=True, cipher_words=7, holes=2)
        self.assertEqual(len(h), 1)
        self.assertIn('does not match', h[0])

    def test_counts_must_be_whole_numbers(self):
        self.assertEqual(len(hard(read_share=5 / 7, floor_used=True, cipher_words=7.0, holes=2)), 1)

class Thresholds(unittest.TestCase):
    """75% read, 40% read in part, and never without a reader's review (README Conventions, 1 Jan 2027)."""
    def test_read_from_75(self):
        self.assertEqual(hard(read_share=0.75), [])
        self.assertEqual(len(hard(read_share=0.749)), 1)

    def test_part_from_40(self):
        part = lambda rs: [h for h in hard(state='read in part', read_share=rs) if 'decoded, not read' in h]
        self.assertEqual(part(0.40), [])
        self.assertEqual(len(part(0.399)), 1)

    def test_share_never_replaces_the_review(self):
        self.assertTrue(any('no reading_review' in h for h in hard(read_share=0.9, reading_review={})))


class ReadBarKnowsTheFloor(unittest.TestCase):
    """docs/_check_writeup.read_bar accepts a short text under the bar when it meets the floor (24 Nov 2026)."""
    def bar(self, **entry):
        import json, _check_writeup as cw
        prof = profile(**entry); prof['outcome']['fraction_read'] = 0.97
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / 'x'; p.mkdir()
            (p / 'profile.json').write_text(json.dumps(prof), encoding='utf-8')
            old = cw.tdir; cw.tdir = lambda folder: p
            try: return cw.read_bar('x')
            finally: cw.tdir = old

    def test_floor_text_does_not_fail_the_bar(self):
        ok, why = self.bar(read_share=18 / 19, floor_used=True, cipher_words=19, holes=1)
        self.assertTrue(ok, why)

    def test_short_text_without_the_floor_still_fails(self):
        ok, why = self.bar(read_share=5 / 7)
        self.assertFalse(ok)
        self.assertTrue(any('under 75%' in w for w in why))

    def test_long_text_under_the_bar_still_fails(self):
        ok, why = self.bar(read_share=0.7, floor_used=True, cipher_words=50, holes=15)
        self.assertFalse(ok)

    def bar_of(self, *entries, total):
        """read_bar of a folder of several texts whose overall share is `total`."""
        import json, _check_writeup as cw
        texts = [profile(**e)['outcome']['texts'][0] for e in entries]
        prof = {'outcome': {'class': 'read', 'texts': texts, 'fraction_read': total}}
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / 'x'; p.mkdir()
            (p / 'profile.json').write_text(json.dumps(prof), encoding='utf-8')
            old = cw.tdir; cw.tdir = lambda folder: p
            try: return cw.read_bar('x')
            finally: cw.tdir = old

    def test_floor_text_beside_a_complete_text(self):
        floor = dict(read_share=7 / 9, floor_used=True, cipher_words=9, holes=2)
        ok, why = self.bar_of(floor, dict(read_share=1.0), total=0.9)
        self.assertTrue(ok, why)

    def test_low_total_needs_a_floor_text_or_a_measured_share(self):
        floor = dict(read_share=7 / 9, floor_used=True, cipher_words=9, holes=2)
        self.assertFalse(self.bar_of(dict(read_share=1.0), total=0.7)[0])
        self.assertFalse(self.bar_of(floor, {}, total=0.7)[0])
        self.assertFalse(self.bar_of(floor, dict(read_share=0.7), total=0.7)[0])


if __name__ == '__main__':
    unittest.main()
