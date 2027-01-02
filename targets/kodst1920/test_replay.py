"""Run with python3 targets/kodst1920/test_replay.py."""
import unittest
from unittest.mock import patch

import replay


class PartTests(unittest.TestCase):
    def setUp(self):
        self.keys = {
            '6258': dict(indicator='1?345', tau='0123456789', body_groups='3'),
            '6258.2': dict(indicator='55555', tau='9876543210', body_groups='5'),
        }
        self.sheet = ('{clear} 1?345 1234? ?7890 12614 [struck 13000]\n'
                      '// 55555 12345 67890 12345 67890\n@ other copy: 89898\n')
        self.enterContext(patch.object(replay, 'sheet_keys', return_value=self.keys))
        self.enterContext(patch.object(replay, '_read', side_effect=lambda _: self.sheet))

    def test_unknown_stays_in_place_across_fives(self):
        ind, us = replay.units('6258')
        self.assertEqual(ind, '1?345')
        self.assertEqual(us[:3], [('1234', '1234'), ('??78', '??78'), ('9012', '9012')])
        self.assertEqual(replay.body('6258'), ('1?345', ['1234', '9012']))

    def test_new_map_after_residue(self):
        # 6258's declared residue is 614. Neither it nor the marker enters a unit.
        us = replay.units('6258')[1]
        self.assertEqual(len(us), 8)
        self.assertEqual(us[3], ('1234', '8765'))
        self.assertEqual(us[-1], ('7890', '2109'))
        self.assertEqual(replay.body('6258.2')[0], '55555')

    def test_new_transmission(self):
        self.keys['6258.2']['indicator'] = '20804'
        self.sheet = self.sheet.replace('55555', '{second preamble} 20804')
        self.assertEqual(replay.units('6258')[1][3], ('1234', '8765'))

    def test_bad_structure(self):
        for bad in ('// 66666', '55555', '//', '// // 55555', '// 55x55', '// 5555'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                with patch.object(replay, '_read', return_value=self.sheet.replace('// 55555', bad)):
                    replay.units('6258')
        self.sheet = self.sheet.replace('12614', '12615')
        with self.assertRaises(ValueError):
            replay.units('6258')

    def test_bad_key_or_count(self):
        for key, val in [('tau', '0123456788'), ('body_groups', '4')]:
            with self.subTest(field=key), patch.dict(self.keys['6258.2'], {key:val}):
                with self.assertRaises(ValueError):
                    replay.units('6258')
        del self.keys['6258.2']
        with self.assertRaises(ValueError):
            replay.units('6258')

    def test_part_end_has_no_special_counting_rule(self):
        self.assertEqual(replay.count('⟨Licentia⟩ // ⟨[Fa]mosus⟩'), (2, 1))


class FolderTotalsAndSentencesTests(unittest.TestCase):
    def test_folder_counts_and_40pct_sentence_table(self):
        import json
        prof = json.loads(replay._read('profile.json'))
        texts = {t['doc']: t for t in prof['outcome']['texts']}
        self.assertEqual(len(texts), 212)
        self.assertEqual(replay.key()['3549'], 'ską')

        sent = {r['telegram']: r for r in replay._tsv('sentences_20270102.tsv')}
        self.assertEqual(len(sent), 137)
        yes_docs = {d for d, r in sent.items() if r['verdict'] == 'yes'}
        self.assertEqual(yes_docs, {'6560'})

        draft_added = {}
        for r in replay._tsv('clear_words_2026-12-30.tsv'):
            if r.get('decision') == 'counted':
                d = r['place'].split(':', 1)[0]
                draft_added[d] = draft_added.get(d, 0) + 1

        tw = tkh = th = rw = rkh = rh = rn = 0
        for doc in replay.DOCS:
            body = replay.reading_text(doc)
            for tok in body.split():
                if ']' in tok:
                    self.assertIn('[', tok, f'{doc}: unbalanced closing bracket in {tok!r}')
            w, kh = replay.count(body)
            h = kh - draft_added.get(doc, 0)
            tw += w; tkh += kh; th += h
            if texts[doc]['state'] in ('read', 'read in part'):
                rn += 1; rw += w; rkh += kh; rh += h

        self.assertEqual((rn, 212 - rn), (56, 156))
        self.assertEqual((rw - rkh, rw - rh, rw, rh), (1372, 1399, 2031, 632))
        self.assertEqual((tw - tkh, tw - th, tw, tkh, th), (4495, 4522, 8472, 3977, 3950))
        self.assertEqual(prof['outcome']['fraction_read'], 0.689)


if __name__ == '__main__':
    unittest.main()
