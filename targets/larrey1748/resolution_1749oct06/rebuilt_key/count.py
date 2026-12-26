"""Check words.tsv against the transcription and the key, and count.

words.tsv has one line for each cipher word: its numbers, what the key gives, the word of the clear copy, read yes/no. A number that stands
for a phrase is one word.

  python targets/larrey1748/resolution_1749oct06/rebuilt_key/count.py             whole text with key.tsv
  python targets/larrey1748/resolution_1749oct06/rebuilt_key/count.py --heldout   lines 28.21-29.05 with the values of lines 28.01-28.20 only
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as _d
sys.path.pop(0)


def words():
    with open(HERE / 'words.tsv', encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


def check():
    k, ws = _d.key(), words()
    assert [g for w in ws for g in w['groups'].split()] == [g for _, gs in _d.lines() for g in gs], 'groups differ from transcription.txt'
    for w in ws:
        assert w['key_gives'] == ''.join(k.get(g, '[?]') for g in w['groups'].split()), w
    return ws


if __name__ == '__main__':
    ws, k = check(), _d.key()
    print('groups', sum(len(g) for _, g in _d.lines()), '| words', len(ws), '| given by the key', sum(w['read'] == 'yes' for w in ws))
    if '--heldout' in sys.argv:
        old = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(HERE / 'key_frozen_before_test.tsv', encoding='utf-8') if not l.startswith('#')}
        h = [w for w in ws if w['line'] >= '28.21']
        full = [w for w in h if all(g in old for g in w['groups'].split())]
        ok = [w for w in full if ''.join(old[g] for g in w['groups'].split()) == w['key_gives'] and w['read'] == 'yes']
        print('held-out words', len(h), '| every group has a value in the first table', len(full), '| of these right', len(ok))
