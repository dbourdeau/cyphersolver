"""tools/ww1_poll.py: reading George Lasry's pages and comparing them with ours (no network)."""
import datetime
import sys
import types
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import ww1_poll as W  # noqa: E402

TODAY = datetime.date(2026, 12, 31)


def cell(code, read, kind='ig-cell'):
    return f'<div class="{kind}"><span class="ig-code">{code}</span><span class="ig-mid">&nbsp;</span><span class="ig-read">{read}</span></div>'


def page(label, credit, cells=''):
    return (f'<span class="msg-status" title="Message readable">{label}</span><h1>A to B<sup><a>1</a></sup></h1><dl>'
            f'<div><dt>Date</dt><dd>10 January 1917</dd></div><div><dt>Decryption</dt><dd>{credit}</dd></div></dl>{cells}')


def rec(credit='Modern decryption by <a href="/x">Mark Allan</a>, December 2026', read=9, groups=10, label='Modern decryption'):
    return W.parse_message(page(label, credit, cell('1', 'am') * read + cell('2', '?') * (groups - read)))


def entry(**more):
    return {'id': 7, 'counted': True, 'status': 'Listed as undeciphered by the WWI Cipher Repository.', 'ww1': {'checked': '2026-12-01'},
            'links': [{'href': 'https://www.ww1ciphers.com/message/a-1'}], **more}


def repo(catalogue=(), profiles=None, decisions=None):
    profiles = profiles or {}
    return types.SimpleNamespace(catalogue=list(catalogue), leads=[], profiles=profiles, decisions=decisions or {}, notes={}, pages=set(), ref='x',
                                 links={f: W.links_in(p) for f, p in profiles.items()},
                                 people=[{'id': 'allan', 'name': 'Mark Allan'}, {'id': 'bourdeau', 'name': 'Daniel Bourdeau'}])


def state(p, unsolved=()):
    return {'slugs': {'a-1': '5'}, 'pages': {'5': p}, 'unsolved': {i: {'title': 't', 'path': ['x'], 'seen': 'd'} for i in unsolved}}


class Pages(unittest.TestCase):
    def test_message(self):
        p = rec()
        self.assertEqual((p['title'], p['date'], p['credit']), ('A to B', '10 January 1917', 'Modern decryption by Mark Allan, December 2026'))
        self.assertEqual((p['read'], p['groups']), (9, 10))

    def test_share(self):
        h = cell('1', 'am') + cell('2', '″') + cell('3', '?') + cell('4', '') + cell('5', '[?]') + cell('x', 'Berlin', 'ig-cell ig-clair')
        self.assertEqual(W.share_read(h), (2, 5))
        self.assertEqual((rec('Partial – assignment coverage 23% (23/101)')['read']), 23)       # his own count wins

    def test_state(self):
        self.assertEqual(W.deciphered(rec(read=8)), 'read')
        self.assertEqual(W.deciphered(rec(read=7)), 'part')
        self.assertEqual(W.deciphered(rec(read=0, groups=0)), 'unmeasured')
        self.assertEqual(W.deciphered(rec(read=1, label='Contemporary decryption')), 'read')
        self.assertEqual(W.deciphered(rec('', label='Unsolved')), 'unsolved')

    def test_list(self):
        h = ('<div class="breadcrumb"><a>Overview</a><span>/</span><a>Unsolved</a><span>/</span><a>Naval Codes</a><span>/</span>Log of U 63</div>'
             '<p>2 unsolved messages in AFB</p><a href="/m/11"><span class="tile-title">One <span class="msg-status">AFB</span></span>'
             '<span class="tile-preview">x</span></a><a href="/m/12"><span class="tile-title">Two</span></a>')
        self.assertEqual(W.parse_list(h), ({'11': 'One', '12': 'Two'}, ['Naval Codes', 'Log of U 63'], 2, 1))
        more = '<p>1 message in German codes</p><a class="list-page" href="/unsolved/x?page=2">2</a><a class="list-page" href="/unsolved/x?page=3">3</a>'
        self.assertEqual(W.parse_list(more)[2:], (1, 3))


class Compare(unittest.TestCase):
    def kinds(self, r, s):
        return [(f['kind'], f['his']) for f in W.compare(r, s)]

    def test_open_entry(self):
        self.assertEqual(self.kinds(repo([entry()]), state(rec())), [('catalogue open', '5')])
        self.assertEqual(self.kinds(repo([entry()]), state(rec(), ['5'])), [])      # still on his list

    def test_applied_entry_is_quiet(self):
        for read in (9, 6, 2):
            with self.subTest(read=read):
                e, s = entry(), state(rec(read=read))
                W.apply_sync([e], W.compare(repo([e]), s), s['pages'], TODAY)
                self.assertEqual(self.kinds(repo([e]), s), [])
                self.assertEqual(e['counted'], read == 2)
                self.assertEqual(', in part' in e.get('outcome', ''), read == 6)

    def test_hand_written_status_is_kept(self):
        e, s = entry(status='Tried here.'), state(rec())
        W.apply_sync([e], W.compare(repo([e]), s), s['pages'], TODAY)
        self.assertTrue(e['status'].endswith('Earlier: Tried here.'))

    def test_target(self):
        doc = {'id': 'd1', 'read': 'not read', 'src': 'https://www.ww1ciphers.com/m/5'}
        prof = {'t1': {'documents': [doc], 'outcome': {'credits': [{'who': 'bourdeau'}]}}}
        self.assertEqual(self.kinds(repo(profiles=prof), state(rec())), [('target behind', '5'), ('target credit', '5')])
        quiet = {'5': {'credit': rec()['credit']}}
        self.assertEqual(self.kinds(repo(profiles=prof, decisions=quiet), state(rec())), [])
        self.assertEqual(len(self.kinds(repo(profiles=prof, decisions={'5': {'credit': 'older'}}), state(rec()))), 2)

    def test_new_messages(self):
        new, blind = W.new_messages(repo([entry()]), state(rec(), ['5', '6']))
        self.assertEqual((list(new), blind), (['6'], []))


class Entry(unittest.TestCase):
    def test_new_entry_passes_the_gate(self):
        import _check_catalogue as K
        p = {**rec('', 0, 0, 'Unsolved'), 'ref': 'NARA, M316, roll 41'}
        e = W.new_entry(9, '6', {'title': 'A to B', 'path': ['Naval Codes', 'Log']}, p, TODAY)
        self.assertEqual(K.entry_problems(e), [])
        self.assertEqual((e['year'], e['repository'], e['date']), (1917, 'nara', '10 January 1917'))


if __name__ == '__main__':
    unittest.main()
