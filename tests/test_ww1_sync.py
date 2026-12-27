"""tools/ww1_sync.py: reading George Lasry's Undeciphered page and recording what left it (no network)."""
import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import ww1_sync as S  # noqa: E402

TODAY = datetime.date(2026, 12, 24)
PAGE = '''<main><details><summary>Naval Codes<span class="n">2 <span>(2 not deciphered)</span></span></summary>
<details><summary>AFB</summary><a href="/message/a-1-afb">A</a></details></details>
<details><summary>Unidentified</summary><a href="/message/b-2-unidentified">B</a></details></main>'''


def entry(slug, **more):
    return {'id': 1, 'counted': True, 'status': 'Listed as undeciphered by the WWI Cipher Repository.',
            'links': [{'href': f'https://www.ww1ciphers.com/message/{slug}'}],
            'ww1': {'listing': 'unidentified', 'checked': '2026-11-22'}, **more}


class Sync(unittest.TestCase):
    def test_index(self):
        self.assertEqual(S.read_index(PAGE), {'a-1-afb': ['Naval Codes', 'AFB'], 'b-2-unidentified': ['Unidentified']})

    def test_credit_line(self):
        t = '<main><h2>Decryption</h2>\n<div>Modern decryption by <a href="/x">Mark Allan</a>, December 2026</div><p>text</p></main>'
        self.assertEqual(S.credit_line(t), 'Modern decryption by Mark Allan, December 2026')
        self.assertEqual(S.credit_line('<main><p>no field</p></main>'), '')

    def test_outcome(self):
        for line, want in (
                ('Modern decryption by Mark Allan and Vincent Johansson, December 2026 – assignment coverage 100% (15/15)',
                 'a modern decryption by Mark Allan and Vincent Johansson, in George'),
                ('Partial reading by Mark Allan, December 2026 – assignment coverage 23% (23/101)', 'a modern decryption by Mark Allan, in part, in George'),
                ('Modern decryption by Yueh-Chen Tseng, December 2026, with key 28', 'a modern decryption by Yueh-Chen Tseng, in George'),
                ('Read with the reconstructed codebook – assignment coverage 43% (10/23)', 'a modern decryption, in part, in George'),
                ('Plaintext draft of the Foreign Office (PAAA) – assignment coverage 91% (49/54)', 'a contemporary decryption on record, in George')):
            with self.subTest(line=line):
                self.assertIn(want, S.outcome_of(line))

    def test_read_elsewhere(self):
        e = entry('c-3-abc')
        self.assertEqual(S.record_left(e, 'c-3-abc', 'Modern decryption by Mark Allan, December 2026', {}, TODAY), 'read')
        self.assertFalse(e['counted'])
        self.assertEqual(e['status'], 'Modern decryption by Mark Allan, December 2026 (WWI Cipher Repository, checked 24 Dec 2026).')
        self.assertEqual(e['ww1']['checked'], '2026-12-24')

    def test_renamed_but_still_listed_stays_open(self):
        e = entry('a-1-unidentified')
        self.assertEqual(S.record_left(e, 'a-1-afb', '', S.read_index(PAGE), TODAY), 'renamed')
        self.assertNotIn('outcome', e)
        self.assertTrue(e['counted'])
        self.assertEqual((S.slug_of(e), e['ww1']['listing']), ('a-1-afb', 'undeciphered'))

    def test_less_than_half_read_stays_open(self):
        e = entry('c-3')
        self.assertEqual(S.record_left(e, 'c-3', 'Partial reading by Mark Allan, December 2026 – assignment coverage 23% (23/101)', {}, TODAY), 'partial')
        self.assertNotIn('outcome', e)
        self.assertTrue(e['counted'])
        self.assertIn('by Mark Allan', e['status'])
        once = e['status']
        S.record_left(e, 'c-3', 'Partial reading by Mark Allan, December 2026 – assignment coverage 23% (23/101)', {}, TODAY)
        self.assertEqual(e['status'], once)         # a second look does not pile up
        self.assertFalse(S.mostly_unread('Plaintext in Washington No. 244 – assignment coverage 38% (6/16)'))

    def test_a_status_written_here_is_kept(self):
        e = entry('c-3', status='Tried here with 16 variants.')
        S.record_left(e, 'c-3', 'Modern decryption by Mark Allan, December 2026', {}, TODAY)
        self.assertTrue(e['status'].endswith('Earlier: Tried here with 16 variants.'))

    def test_no_credit_line_changes_nothing_but_the_address(self):
        e = entry('d-4')
        self.assertEqual(S.record_left(e, 'd-4', '', {}, TODAY), 'unclear')
        self.assertEqual(e, entry('d-4'))

    def test_new_address_already_held(self):
        e = entry('d-4')
        self.assertEqual(S.record_left(e, 'a-1-afb', '', S.read_index(PAGE), TODAY, {'a-1-afb'}), 'duplicate')
        self.assertEqual(e, entry('d-4'))


if __name__ == '__main__':
    unittest.main()
