"""tools/ww1_notify.py: which pull requests and issues George Lasry is told about, and what the notice says."""
import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import ww1_notify as W  # noqa: E402

PAGE = 'https://www.ww1ciphers.com/message/nara-rg59-m367-r141-1264-sbi'
WW1 = W.ww1_entries([
    {'id': 3413, 'year': 1918, 'ww1': {}, 'links': [{'href': PAGE}]},
    {'id': 12025, 'year': 1917, 'links': []},
    {'id': 450, 'year': 1589, 'links': []},
])


def pr(title='', body='', state='open', merged=None, labels=()):
    return {'number': 1, 'title': title, 'body': body, 'state': state, 'user': {'login': 'someone'},
            'labels': [{'name': n} for n in labels], 'pull_request': {'merged_at': merged}}


def issue(title='', body='', state='open', reason=None, labels=()):
    return {'number': 2, 'title': title, 'body': body, 'state': state, 'state_reason': reason, 'user': {'login': 'someone'},
            'labels': [{'name': n} for n in labels]}


class Matching(unittest.TestCase):
    def test_catalogue_numbers(self):
        for text, want in (('Solution: catalogue 12025', {12025}), ('Catalogues 7330, 7334 and 7338', {7330, 7334, 7338}),
                           ('cat. 10799-10801', {10799, 10800, 10801}), ('(cat 12028)', {12028}), ('Cat #12028', {12028}),
                           ('No. 208 of 1917', set()), ('category 5', set())):
            with self.subTest(text=text):
                self.assertEqual(W.catalogue_numbers(text), want)

    def test_only_ww1_entries(self):
        self.assertEqual(WW1, {3413: PAGE, 12025: None})

    def test_folder_year(self):
        self.assertEqual(W.match(pr(), ['targets/msb1917/NOTES.md', 'targets/hess1861/NOTES.md', 'docs/x1917.html'], WW1)['folders'], ['msb1917'])
        self.assertFalse(any(W.match(pr(), ['targets/chicherin1920no523/key.txt'], WW1).values()))

    def test_message_link_counts_but_a_bare_mention_does_not(self):
        self.assertEqual(W.match(pr(body=f'see {PAGE}.'), [], WW1)['pages'], [PAGE])
        self.assertFalse(any(W.match(pr(body='searched ww1ciphers.com, nothing found; compare catalogue 3413'), [], WW1).values()))

    def test_target_field_of_the_solution_form(self):
        found = W.match(issue('Solution: Ludendorff', '### Target\n\ncatalogue 3413\n\n### Key\n\ncatalogue 12025'), [], WW1)
        self.assertEqual((found['catalogue'], found['pages']), ([3413], [PAGE]))

    def test_reports_a_result(self):
        self.assertTrue(W.reports_a_result(pr()))
        self.assertTrue(W.reports_a_result(issue('Solution: catalogue 12025')))
        self.assertTrue(W.reports_a_result(issue('Catalogue 12199 and 12200 are already read on the WWI Cipher Repository')))
        self.assertFalse(W.reports_a_result(issue('Working on: catalogue 12025')))
        self.assertFalse(W.reports_a_result(issue('x', labels=['claim'])))
        self.assertFalse(W.reports_a_result(issue('Attempt notes: catalogue 12025, not solved')))

    def test_his_own_pull_requests_are_left_out(self):
        self.assertFalse(W.reports_a_result(dict(pr(), user={'login': 'GeorgeLasry'})))


class Stage(unittest.TestCase):
    def test_stage(self):
        self.assertEqual(W.stage(pr()), 'submitted')
        self.assertEqual(W.stage(pr(state='closed', merged='2026-12-24')), 'accepted')
        self.assertIsNone(W.stage(pr(state='closed')))
        self.assertEqual(W.stage(issue(state='closed', reason='completed')), 'accepted')
        self.assertIsNone(W.stage(issue(state='closed', reason='not_planned')))


class Notice(unittest.TestCase):
    def test_a_submission_is_never_presented_as_accepted(self):
        t = W.notice('submitted', pr(), {'pages': [], 'folders': ['msb1917'], 'catalogue': []})
        self.assertIn('NOT been reviewed', t)
        self.assertNotIn('reviewed and merged', t)
        self.assertIn('/pull/1', t)

    def test_his_github_account_is_never_mentioned(self):
        for kind in ('submitted', 'accepted'):
            for item in (pr(), issue()):
                self.assertNotIn('@', W.notice(kind, item, {'pages': [], 'folders': ['msb1917'], 'catalogue': [3413]}))

    def test_a_closed_issue_is_not_called_accepted(self):
        t = W.notice('accepted', issue(state='closed', reason='completed'), {'pages': [PAGE], 'folders': [], 'catalogue': []})
        self.assertIn('does not mean the solution was accepted', t)
        self.assertNotIn('merged', t)

    def test_text_from_the_contributor_is_not_repeated(self):
        item = pr('@everyone <b>x</b>', f'{PAGE} @someoneelse')
        t = W.notice('submitted', item, W.match(item, [], WW1))
        self.assertNotIn('@everyone', t)
        self.assertNotIn('@someoneelse', t)

    def test_accepted_line(self):
        prof = {'outcome': {'class': 'read', 'fraction_read': 0.965, 'method': 'key recovered from ciphertext-only', 'credits': [
            {'who': 'vandergalien', 'role': 'solution'}, {'who': 'lasry', 'role': 'key or decipherment used'}]}}
        line = W.folder_line('ludendorff1918', prof, {'vandergalien': 'Craig Vander Galien', 'lasry': 'George Lasry'}, True)
        self.assertIn('read (96.5% of the text)', line)
        self.assertIn('credit: Craig Vander Galien', line)
        self.assertNotIn('George Lasry', line)
        self.assertIn('https://cyphersolver.com/ludendorff1918.html', line)

    def test_long_lists_are_capped(self):
        t = W.notice('accepted', pr(), {'pages': [PAGE], 'folders': [f'x{n}' for n in range(40)], 'catalogue': list(range(40))})
        self.assertEqual(t.count('and 25 more'), 2)


class Mail(unittest.TestCase):
    ITEM = dict(pr(f'see {PAGE}'), number=7)

    def run_main(self, item, env, comments=(), fail=False):
        """main() with GitHub and the mail server replaced: (exit code, messages sent, [(path, data) written])."""
        sent, written = [], []

        def api(path, data=None):
            if data is not None:
                written.append((path, data))
                return {}
            return item if path.endswith(f"/issues/{item['number']}") else list(comments) if '/comments' in path else []

        def send(msg, user, password):
            if fail:
                raise OSError('mail server')
            sent.append(msg)
        with mock.patch.object(W, 'api', api), mock.patch.object(W, 'send', send), \
                mock.patch.dict(W.os.environ, env, clear=False), mock.patch.object(sys, 'argv', ['x', '--only', '7']), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            try:
                code = W.main()
            except OSError:
                code = 'raised'
        return code, sent, written

    ENV = {'WW1_MAIL_USER': 'sender@example.org', 'WW1_MAIL_PASSWORD': 'x'}

    def test_sent_to_the_ww1_address_and_recorded_by_labels_only(self):
        code, sent, written = self.run_main(self.ITEM, self.ENV)
        self.assertEqual((code, len(sent), sent[0]['To']), (0, 1, 'ww1.ciphers@gmail.com'))
        self.assertIn(PAGE, sent[0].get_content())
        self.assertEqual([(p.rsplit('/', 1)[1], d) for p, d in written],
                         [('labels', {'labels': ['ww1ciphers', 'ww1-emailed-submitted']})])

    def test_sent_once(self):
        done = dict(self.ITEM, labels=[{'name': 'ww1ciphers'}, {'name': 'ww1-emailed-submitted'}])
        self.assertEqual(self.run_main(done, self.ENV), (0, [], []))
        old = [{'body': W.MARK.format('submitted') + ' an earlier comment'}]
        self.assertEqual(self.run_main(self.ITEM, self.ENV, old), (0, [], []))

    def test_accepted_follows_submitted(self):
        merged = dict(self.ITEM, state='closed', pull_request={'merged_at': '2026-12-26'}, labels=[{'name': 'ww1-emailed-submitted'}])
        code, sent, _ = self.run_main(merged, self.ENV)
        self.assertEqual((code, len(sent)), (0, 1))
        self.assertIn('1 merged or closed', sent[0]['Subject'])

    def test_nothing_is_recorded_when_the_mail_does_not_go(self):
        self.assertEqual(self.run_main(self.ITEM, self.ENV, fail=True), ('raised', [], []))
        self.assertEqual(self.run_main(self.ITEM, {'WW1_MAIL_USER': '', 'WW1_MAIL_PASSWORD': ''}), (1, [], []))


if __name__ == '__main__':
    unittest.main()
