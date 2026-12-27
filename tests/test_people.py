"""The contributor pages (docs/_people_pages.py): which layout a person gets, what the list and its filters carry, and the
fields a contributor chooses in contributors.json."""
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'docs'), str(ROOT / 'tools')]
import _credits as CR           # noqa: E402
import _people_pages as P       # noqa: E402


def ent(*pairs):
    """An entry as _credits.tally makes it, from (folder, role) pairs."""
    items = [(f, {'who': 'x', 'role': r}) for f, r in pairs]
    return {'targets': {f for f, _ in items}, 'roles': Counter(r for _, r in pairs), 'items': items}


def ctx(**profiles):
    return {'pages_by_folder': {}, 'profiles': profiles, 'dates': {}}


def prof(year=1600, method='key recovered from ciphertext-only', cls='read in part', **outcome):
    return {'title': f'Letter of {year}', 'documents': [{'year': year, 'language': 'fr'}],
            'outcome': {'method': method, 'class': cls, **outcome}}


class Layout(unittest.TestCase):
    def test_by_number_of_targets(self):
        for n, want in ((1, 'small'), (3, 'small'), (4, 'medium'), (30, 'medium'), (31, 'large')):
            with self.subTest(n=n):
                self.assertEqual(P.layout_of({}, ent(*((f't{i}', 'verification') for i in range(n)))), want)

    def test_only_built_on_is_a_scholar_however_many(self):
        e = ent(*((f't{i}', 'prior solution') for i in range(40)))
        self.assertEqual(P.layout_of({}, e), 'scholar')
        e['items'].append(('t1', {'who': 'x', 'role': 'pointer'}))
        self.assertEqual(P.layout_of({}, e), 'large')


class Fields(unittest.TestCase):
    def test_orcid_check_digit(self):
        self.assertTrue(P.orcid_ok('0000-0002-1825-0097'))
        self.assertTrue(P.orcid_ok('0000-0002-1694-233X'))
        self.assertFalse(P.orcid_ok('0000-0002-1825-0098'))
        self.assertFalse(P.orcid_ok('1825-0097'))

    def test_orcid_from_the_url_only_when_it_is_an_orcid_record(self):
        self.assertEqual(P.orcid_of({'url': 'https://orcid.org/0000-0002-1825-0097'}), '0000-0002-1825-0097')
        self.assertEqual(P.orcid_of({'url': 'https://example.org/0000-0002-1825-0097'}), '')

    def test_problems_are_named(self):
        reg = {'x': {'highlights': ['mine', {'target': 'other', 'why': 'w' * 300}], 'orcid': '0000', 'affiliation': '', 'publications': [{'title': 'T'}]}}
        self.assertEqual(len(P.registry_problems(reg, {'x': {'mine'}})), 5)
        self.assertEqual(P.registry_problems({'x': {'highlights': ['mine']}}, {'x': {'mine'}}), [])

    def test_the_registry_itself(self):
        reg = CR.registry()
        want = {w for w, c in reg.items() if c.get('highlights')}
        credited = {w: set() for w in want}
        if want:
            for folder, p in CR.load_all().items():
                for c in CR.credits_of(p):
                    if c.get('who') in want: credited[c['who']].add(folder)
        self.assertEqual(P.registry_problems(reg, credited), [])


class Rows(unittest.TestCase):
    PR = {'solves': []}

    def test_each_target_once_with_every_role(self):
        e = ent(('a', 'solution'), ('a', 'new cipher'), ('b', 'verification'))
        rs = P.rows(e, self.PR, ctx(a=prof(1700), b=prof(1500)))
        self.assertEqual([a['r'] for a, _ in rs], ['verification', 'solution|new cipher'])     # oldest first
        self.assertEqual(rs[0][0]['c'], '15th century')

    def test_notes_are_escaped(self):
        e = ent(('a', 'solution')); e['items'][0][1]['note'] = '<script>x</script>'
        self.assertNotIn('<script>', P.rows(e, self.PR, ctx(a=prof()))[0][1])

    def test_a_long_list_carries_the_first_rows_and_a_link_to_all(self):
        n = P.SHOWN + 5
        rs = P.rows(ent(*((f't{i}', 'solution') for i in range(n))), self.PR, ctx(**{f't{i}': prof(1500 + i) for i in range(n)}))
        h = P.list_html('x', rs)
        self.assertEqual(h.count('<li data-r='), P.SHOWN)
        self.assertIn('data-all="people/all/x.html"', h)
        self.assertEqual(P.all_page('x', {'name': 'X'}, rs, 'v').count('<li data-r='), n)

    def test_a_share_never_rounds_up_to_the_bar(self):
        m = 'key recovered from ciphertext-only'
        self.assertIn('partial, 94.7%', P.extent_html(m, 'partial', .947, ''))
        self.assertIn('partial, 99.6%', P.extent_html(m, 'partial', .996, ''))
        self.assertIn('partial, 91%', P.extent_html(m, 'partial', .912, ''))
        self.assertEqual(P.extent_html('not solved', 'none', None, ''), '')


class Opening(unittest.TestCase):
    """The sentence at the top claims no more than the credits do."""
    def said(self, e, c):
        fg = dict(sol_targets=sorted(e['targets']), n_new=0, n_chk=0, n_key=0, n_tr=0)
        return P.lede({}, e, fg, c)

    def test_a_key_without_a_text_is_not_a_decipherment(self):
        c = ctx(a=prof(method='read with known key', cls='not read'))
        self.assertNotIn('ecipher', self.said(ent(('a', 'solution')), c).replace('decipherment', ''))

    def test_a_partial_reading_says_so(self):
        c = ctx(a=prof(method='read with known key', cls='read in part'))
        self.assertEqual(self.said(ent(('a', 'solution')), c), 'Deciphered one cipher in part with an existing key or decipherment.')

    def test_what_they_did_most_of_comes_first(self):
        e = ent(('a', 'pointer'), *((f'k{i}', 'key or decipherment used') for i in range(3)))
        c = ctx(a=prof(), **{f'k{i}': prof() for i in range(3)})
        self.assertTrue(self.said(e, c).startswith('Source of a key or decipherment used on three targets'))


class Words(unittest.TestCase):
    def test_short_year(self):
        for year, want in (('1520', '1520'), ('-1325', '1325 BC'), ('11 &ndash; 20 February 1666', '1666'), ('', 'undated'),
                           ('21 September 1638 &ndash; 25 August 1640', '1638–1640'), ('about the year 1340', 'c. 1340')):
            with self.subTest(year=year):
                self.assertEqual(P.short_year(year, 0), want)

    def test_first_sentences_keeps_abbreviations_whole(self):
        t = 'The letter is in BnF fr. 3251 and was written at Saluzzo in November. ' + 'Another sentence follows it here. ' * 9
        self.assertTrue(P.first_sentences(t).startswith('The letter is in BnF fr. 3251 and was written at Saluzzo in November.'))
        self.assertLessEqual(len(P.first_sentences(t)), P.WHY_MAX)


class Built(unittest.TestCase):
    """The pages as committed."""
    def test_scholars_are_not_ranked(self):
        pages = [f.read_text(encoding='utf-8') for f in (ROOT / 'docs' / 'people').glob('*.html')]
        scholars = [s for s in pages if 'phero p-scholar' in s]
        if not scholars: self.skipTest('pages not rebuilt yet')
        for s in scholars:
            name = re.search(r'<h1>(.*?)</h1>', s).group(1)
            for word in ('class="rkline"', 'id="points"', 'id="badges"'):
                self.assertNotIn(word, s, name)

    def test_every_preview_image_exists(self):
        for f in (ROOT / 'docs' / 'people').glob('*.html'):
            m = re.search(r'og:image" content="https://cyphersolver\.com/(people/cards/[^"]+)"', f.read_text(encoding='utf-8'))
            if m: self.assertTrue((ROOT / 'docs' / m.group(1)).is_file(), f.name)


if __name__ == '__main__':
    unittest.main()
