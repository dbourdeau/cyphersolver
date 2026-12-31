import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'docs'))
import _methods as M
from _progress import measure


def profile(method=M.CT, key='recovered', states=('read',)):
    return dict(outcome=dict(method=method, key=key, **{'class': 'read in part'}),
                documents=[dict(id=str(i), read=s) for i, s in enumerate(states)])


def count(profiles, rules=None):
    rows = [dict(cat=M.KEY[p['outcome']['method']], folders=[name]) for name, p in profiles.items()]
    return measure(rows * 2, profiles, rules or {})['totals']


class ProgressTests(unittest.TestCase):
    def test_reuse_and_duplicate_rows(self):
        self.assertEqual(count({'a': profile(states=['read'] * 99 + ['read in part'])}),
                         dict(messages=100, complete=99, partial=1, keys=1, solutions=1))

    def test_methods_and_key_only(self):
        actual = count({'a': profile(M.KNOWN), 'b': profile(M.DECIPH),
                        'c': profile(M.CT, states=['not read']),
                        'd': profile(M.ADJ_PT, 'partial'), 'e': profile(M.EXT_KEY)})
        self.assertEqual(actual, dict(messages=3, complete=3, partial=0, keys=2, solutions=0))

    def test_reviewed_identities(self):
        rules = {'a': dict(messages={'0': ['x', 'y']}, keys=['k', 'l'], solutions=['s']),
                 'b': dict(messages={'0': ['x']}, keys=['k'], solutions=['s'])}
        self.assertEqual(count({'a': profile(states=['read in part']), 'b': profile()}, rules),
                         dict(messages=2, complete=1, partial=1, keys=2, solutions=1))

    def test_conflicts_and_missing_document_states(self):
        p = profile(states=['read', None, None])
        p['outcome']['texts'] = [dict(doc='0', state='decoded, not read'),
                                 dict(doc='1', state='read in part')]
        self.assertEqual(count({'a': p})['messages'], 1)

    def test_mixed_and_stale(self):
        p = profile()
        p['outcome']['parts'] = [dict(method=M.DECIPH)]
        self.assertEqual(count({'a': p})['messages'], 0)
        with self.assertRaises(ValueError):
            count({'a': p}, {'a': dict(messages={'obsolete': []})})

    def test_shared_ids_across_profiles_and_status_upgrades(self):
        rules = {name: dict(messages={'0': ['letter']}, keys=['key'], solutions=['attack'])
                 for name in ('a', 'b')}
        for first, second in [('a', 'b'), ('b', 'a')]:
            partial = profile(key='partial', states=['read in part'])
            full = profile()
            full['outcome']['class'] = 'read'
            rows = [dict(cat='ct', folders=['a', 'b', 'a'])] * 2
            data = measure(rows, {first: partial, second: full}, rules)
            for metric in ('messages', 'keys', 'solutions'):
                self.assertEqual(data['breakdown'][metric], dict(complete=1, partial=0))
                self.assertEqual(data['totals'][metric], 1)

    def test_key_extent_independent_of_solution(self):
        p = profile(key='partial')
        p['outcome']['class'] = 'read'
        row = dict(cat='ct', folders=['a'])
        data = measure([row], {'a': p}, {})
        self.assertEqual(data['breakdown']['keys'], dict(complete=0, partial=1))
        self.assertEqual(data['breakdown']['solutions'], dict(complete=1, partial=0))
        p = profile(states=['read in part'])
        data = measure([row], {'a': p}, {})
        self.assertEqual(data['breakdown']['keys'], dict(complete=1, partial=0))
        self.assertEqual(data['breakdown']['solutions'], dict(complete=0, partial=1))

    def test_unknown_key_and_partial_key_without_reading(self):
        profiles = {'a': profile(key='unknown'), 'b': profile(key='partial', states=['not read'])}
        data = measure([dict(cat='ct', folders=['a', 'b'])], profiles, {})
        self.assertEqual(data['keys'], {'b': 'partial'})
        self.assertEqual(data['solutions'], {'a': 'partial'})

    def test_split_group_and_companion(self):
        p = profile(states=['read in part'])
        rule = {'items': {'0': {'letter': 'complete', 'telegram': 'partial'},
                          '@companion': {'letter': 'partial', 'third': 'partial'}}}
        data = measure([dict(cat='ct', folders=['a'])], {'a': p}, {'a': rule})
        self.assertEqual(data['messages'], {'letter': 'complete', 'telegram': 'partial', 'third': 'partial'})
        with self.assertRaises(ValueError):
            count({'a': p}, {'a': dict(items={'old': {'x': 'complete'}})})

    def test_conflicting_positive_readings(self):
        p = profile()
        p['outcome']['texts'] = [dict(doc=['0'], state='read in part')]
        self.assertEqual(count({'a': p})['partial'], 1)

    def test_schema_default_and_multiple_passages(self):
        p = profile(states=[None, None, 'read in part', 'read'])
        p['outcome']['texts'] = [
            dict(doc='0'), dict(doc='0', state='read in part'),
            dict(doc='1'), dict(doc=['2', '3'], state='decoded, not read')]
        actual = count({'a': p})
        self.assertEqual((actual['complete'], actual['partial']), (1, 1))

    def test_reviewed_reading_in_unread_collection(self):
        p = profile(states=['read in part', 'read in part'])
        p['outcome']['class'] = 'not read'
        rules = {'a': {'items': {'0': {'a/0': 'partial'}}}}
        actual = count({'a': p}, rules)
        self.assertEqual((actual['messages'], actual['solutions']), (1, 0))

    def test_new_reading_after_unsuccessful_attempt(self):
        p = profile(states=['read in part', 'read in part'])
        p['outcome']['texts'] = [
            dict(doc='0', state='decoded, not read'),
            dict(doc='1', state='decoded, not read'), dict(doc='1', state='read in part')]
        self.assertEqual(count({'a': p})['partial'], 1)
        with self.assertRaises(ValueError):
            count({'a': p}, {'a': {'messages': {'1': ['x', 'x']}}})

    def test_ledger_conservation(self):
        from _reconciliation import reconcile
        rows = [dict(cat='ct', folders=['a'], name='First'),
                dict(cat='ct', folders=['a'], name='Second'),
                dict(cat='ct', folders=['b'], name='Repeat'),
                dict(cat='ct', folders=['c'], name='Contributed')]
        profiles = {'a': profile(), 'b': profile(key='partial'), 'c': profile(key='unknown')}
        rules = {'a': dict(keys=['K', 'L'], row_keys={'First': ['K'], 'Second': ['L']},
                           key_extents={'L': 'partial'}),
                 'b': dict(keys=['K']), 'c': dict(key_state='unknown')}
        data = measure(rows, profiles, rules)
        report = reconcile(rows, profiles, rules, data)
        self.assertEqual(len(report), 4)
        self.assertEqual(report[2]['status'], 'shared or repeated')
        self.assertEqual(data['breakdown']['keys'], dict(complete=1, partial=1, unknown=1))
        for field in ('complete_added', 'partial_added', 'unclassified_added'):
            self.assertEqual(sum(row[field] for row in report), 1)

    def test_site_audits_match_unique_identities(self):
        import csv
        import json
        root = Path(__file__).resolve().parents[1] / 'docs'
        data = json.loads((root / 'progress.json').read_text(encoding='utf8'))
        with (root / 'recovery-audit.csv').open(encoding='utf8', newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), sum(data['recovery_rows'].values()))
        self.assertEqual({uid for row in rows for uid in row['key_ids'].split(' | ') if uid},
                         set(data['keys']))
        with (root / 'message-audit.csv').open(encoding='utf8', newline='') as f:
            messages = list(csv.DictReader(f))
        self.assertEqual(len(messages), len(data['messages']))
        self.assertEqual({row['message_id']: row['extent'] for row in messages}, data['messages'])
        with (root / 'profile-audit.csv').open(encoding='utf8', newline='') as f:
            sources = list(csv.DictReader(f))
        self.assertEqual({row['profile'] for row in sources if row['profile']}, set(data['profiles']))
        self.assertEqual(len({(row['profile'], row['document']) for row in sources}), len(sources))
        credited = set()
        for row in sources:
            ids = set(filter(None, row['message_ids'].split(' | ')))
            for state in ('complete', 'partial'):
                self.assertEqual(int(row[state + '_added']),
                                 sum(data['messages'][uid] == state for uid in ids - credited))
            credited.update(ids)
        self.assertEqual(credited, set(data['messages']))
        html = (root / 'index.html').read_text(encoding='utf8')
        self.assertIn('href="profile-audit.csv"', html)
        self.assertIn(f"≈{len(credited):,}</b> messages deciphered", html)
        self.assertGreaterEqual(html.count(f"{data['totals']['complete']:,} read in full · "
                                          f"{data['totals']['partial']:,} read in part"), 2)
        for metric, counts in data['breakdown'].items():
            self.assertEqual(sum(counts.values()), len(data[metric]))
