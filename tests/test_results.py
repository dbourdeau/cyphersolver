"""The results ledger (results.json, docs/_results.py): the RESULTS.md tables are written from it and stay in step."""
import copy, pathlib, sys, tempfile, unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'docs'))
import _results as R


class Ledger(unittest.TestCase):
    def test_records_are_well_formed(self):
        self.assertEqual(R.problems(), [])

    def test_results_tables_match_the_ledger(self):
        self.assertFalse(R.sync_results(check=True), 'RESULTS.md differs from results.json: run python docs/_results.py')

    def test_results_round_trip(self):
        # what RESULTS.md shows parses back to the ledger: nothing is lost by writing the tables from the JSON
        data, bad = R.parse_tables(R.RESULTS.read_text(encoding='utf-8'))
        self.assertEqual(bad, [])
        self.assertEqual(data, R.load())

    def test_regeneration_only_writes_results(self):
        with tempfile.TemporaryDirectory() as folder:
            readme = pathlib.Path(folder) / 'README.md'
            results = readme.with_name('RESULTS.md')
            readme.write_text('# Project', encoding='utf-8')
            with patch.object(R, 'README', readme), patch.object(R, 'RESULTS', results):
                self.assertTrue(R.sync_results(check=True))
                self.assertFalse(results.exists())
                self.assertTrue(R.sync_results())
                self.assertFalse(R.sync_results())
                self.assertEqual(readme.read_text(encoding='utf-8'), '# Project')

    def test_readme_links_to_each_section_without_embedding_tables(self):
        text = R.README.read_text(encoding='utf-8')
        self.assertNotIn(R.START, text)
        self.assertNotIn('| Target | Date |', text)
        for section in R.load()['sections']:
            anchor = section['heading'].lower().replace(' ', '-')
            self.assertIn(f'](RESULTS.md#{anchor})', text)

    def test_rows_carry_links(self):
        rows = R.rows()
        self.assertEqual(len(rows), sum(len(s['rows']) for s in R.load()['sections']))
        row = next(r for r in rows if 'write-up](' in r['where'] and 'targets/' in r['where'])
        self.assertTrue(row['slugs'] and row['folders'] and row['dirs'])
        self.assertIn(row['key'], R.KEYS)


class Add(unittest.TestCase):
    def setUp(self):
        self.data = {'sections': [dict(key=k, heading=R.HEADING[k], intro='', rows=[],
                                       columns=['Target', 'Date', 'State', 'Where'] if k == R.ACTIVE else
                                       ['Target', 'Date', 'Landed', 'Extent', 'Result', 'Where']) for k in R.KEYS]}
        self.rec = dict(target='**A → B**', date='1600', landed='2 Dec 2026', extent='partial', result='Half read.',
                        where='[`targets/ab1600/`](targets/ab1600/) · [write-up](https://cyphersolver.com/ab1600.html)')

    def test_add_goes_to_the_head(self):
        R.add(self.data, 'ct', dict(self.rec, where='[`targets/zz/`](targets/zz/)'))
        R.add(self.data, 'ct', self.rec)
        self.assertEqual([r['target'] for r in R.section(self.data, 'ct')['rows']], ['**A → B**', '**A → B**'])
        self.assertIn('ab1600', R.section(self.data, 'ct')['rows'][0]['where'])
        self.assertEqual(R.problems(self.data), [])

    def test_add_replaces_the_same_page_and_moves_it(self):
        R.add(self.data, 'notsolved', dict(self.rec, extent='&mdash;'))
        gone = R.add(self.data, 'known', dict(self.rec, extent='complete'))
        self.assertEqual(len(gone), 1)
        self.assertEqual(R.section(self.data, 'notsolved')['rows'], [])
        self.assertEqual(R.section(self.data, 'known')['rows'][0]['extent'], 'complete')

    def test_folders_sharing_a_page_keep_their_records(self):
        # 28 Dec 2026: on group pages each new record overwrote the one before it
        other = dict(self.rec, where=self.rec['where'].replace('targets/ab1600', 'targets/ab1600b'))
        self.assertEqual(R.add(self.data, 'ct', self.rec), [])
        self.assertEqual(R.add(self.data, 'ct', other), [])
        self.assertEqual(len(R.add(self.data, 'ct', self.rec)), 1)
        self.assertEqual(len(R.section(self.data, 'ct')['rows']), 2)

    def test_add_refuses_wrong_fields(self):
        before = copy.deepcopy(self.data)
        with self.assertRaises(SystemExit):
            R.add(self.data, 'active', self.rec)
        self.assertEqual(self.data, before)

    def test_a_cell_cannot_break_the_table(self):
        R.add(self.data, 'ct', dict(self.rec, result='a | b'))
        self.assertTrue(R.problems(self.data))


if __name__ == '__main__':
    unittest.main()
