"""One count of the results ledger (docs/_counts.py): units, extents, the bridge to the solves, and the checks behind the gate."""
import pathlib, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'docs'))
import _build_stats as B
import _counts as C
import _methods as M


def prof(method=M.CT, cls='read', parts=None):
    return {'outcome': {'method': method, 'class': cls, 'parts': [dict(label='', method=m, extent=e) for m, e in parts or []]}}


def row(folder, method=M.CT, extent='complete', target='A letter'):
    return dict(key=M.KEY[method], method=method, folders=[folder], slugs=set(), extent=extent, target=target)


class Extents(unittest.TestCase):
    def read(self, rows, profs):
        return [e['read'] for e in C.entries(rows, profs)]

    def test_the_profile_decides_not_the_wording(self):
        self.assertEqual(self.read([row('a', extent='33 of 34 cipher words')], {'a': prof()}), ['complete'])
        self.assertEqual(self.read([row('a')], {'a': prof(cls='read in part')}), ['partial'])
        self.assertEqual(self.read([row('a', extent='partial')], {'a': prof(cls='not read')}), ['none'])

    def test_the_cell_decides_where_the_profile_cannot_say(self):
        split = [row('a', extent='complete'), row('a', M.KNOWN, 'partial')]
        self.assertEqual(self.read(split, {'a': prof(cls='read in part')}), ['complete', 'partial'])
        self.assertEqual(self.read([row('a', M.DECIPH, 'partial (61%)')], {'a': prof(M.DECIPH, 'already solved')}), ['partial'])
        self.assertEqual(self.read([row('gone', extent='complete')], {}), ['complete'])

    def test_unsolved_entries_have_no_extent(self):
        self.assertEqual(self.read([row('a', M.NOT, '&mdash;')], {'a': prof(M.NOT, 'not read')}), [None])

    def test_summary_adds_up(self):
        s = C.summary(C.entries([row('a'), row('b'), row('c', M.NOT)], {'a': prof(), 'b': prof(cls='not read'), 'c': prof(M.NOT, 'not read')}))
        self.assertEqual((s['total'], s['read'], s['unread']), (3, 1, 1))
        self.assertEqual(s['methods']['ct'], dict(entries=2, complete=1, partial=0, none=1))


class Problems(unittest.TestCase):
    def test_entry_and_profile_that_disagree(self):
        profs = {'a': prof(M.ADJ_PT)}
        self.assertIn('files "A letter"', C.problems(C.entries([row('a')], profs), profs, {})['a'][0])

    def test_cell_and_profile_that_disagree(self):
        profs = {'a': prof(cls='read in part')}
        self.assertIn('says complete', C.problems(C.entries([row('a')], profs), profs, {})['a'][0])

    def test_mixed_methods_need_a_ruling(self):
        profs = {'a': prof(parts=[(M.CT, 'complete'), (M.KNOWN, 'complete')])}
        ents = C.entries([row('a')], profs)
        self.assertIn('counts as a solve', C.problems(ents, profs, {})['a'][0])
        self.assertEqual(C.problems(ents, profs, {'a': {'solutions': []}}), {})

    def test_two_pages_with_two_totals(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d); (root / 'docs').mkdir()
            (root / 'docs/index.html').write_text('<a>All 1,674 write-ups</a>', encoding='utf-8')
            (root / 'docs/writeups.html').write_text('<p>Index &middot; 1,671 write-ups</p>', encoding='utf-8')
            self.assertEqual(len(C.shown_problems(root)), 1)
            (root / 'docs/index.html').write_text('<a>All 1,671 write-ups</a>', encoding='utf-8')
            self.assertEqual(C.shown_problems(root), [])


class Ledger(unittest.TestCase):
    """The repository's own records."""
    @classmethod
    def setUpClass(cls):
        import json
        import _progress
        cls.items = B.load()
        rules = json.loads((ROOT / 'docs/_progress_rules.json').read_text(encoding='utf-8'))
        cls.bridge = C.bridge(cls.items, _progress.measure(cls.items, C.profiles(), rules))

    def test_entries_and_profiles_agree(self):
        self.assertEqual(C.problems(), {})

    def test_bridge_from_entries_to_solves(self):
        b = self.bridge
        self.assertEqual(b['entries'], C.summary()['methods']['ct']['entries'])
        self.assertEqual(b['counted'] + b['unread'] + b['excluded'], b['entries'])
        self.assertLessEqual(abs(b['solves'] - b['counted']), 5)      # a few entries share a case or hold two

    def test_no_entry_is_dated_in_the_future(self):
        self.assertLessEqual(max(it['year'] for it in self.items if it['year']), B.YEAR_NOW)


class Years(unittest.TestCase):
    def test_numbers_that_are_not_the_documents_year(self):
        for cell, year in [('Arabe 2702: 16th century; Arabe 2718: 1052 H (1642-43)', 1550), ('found 2015', None),
                           ('undated (volume catalogued 16th century; 17th in Zellmann-Rohrer 2016)', 1550),
                           ('c.1950s', 1955), ('17th c.', 1650), ('30 May 1893; 2 Jun 1893', 1893), ('c. 2600–1900 BCE', -2600),
                           ('9th c.', 850), ('c. 800', 800), ('Before 749 CE', 749), ('179–180 AD', 179)]:
            self.assertEqual(B.parse_year(cell), year, cell)


if __name__ == '__main__': unittest.main()
