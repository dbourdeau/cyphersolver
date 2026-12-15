"""Check both manuscript receptions and test the fixed key. Uses NumPy and Russian Wikipedia."""
import gzip
import hashlib
import re
import subprocess
import sys
import numpy as np
from pathlib import Path
from replay import D, alphabet, docs, key, project, row, witnesses


def numeric(n):
    return {k: [g for g in gs if not g.startswith('[')] for k, gs in witnesses(n).items()}


a = numeric(docs[0])['edition']
b = numeric(docs[1])
left, right = b['489rw_67'], b['490rw_68']
assert len(a) == 150 and sum(g.isdigit() for g in a) == 149
assert len(left) == 53 and len(right) == 50
assert left[:18] == right[:18] and left[18] == '28????' and right[18].startswith('28')
assert left[19:26] == right[35:42] and left[-3:] == right[-3:]
assert left[26:28] == ['576269', '330196'] and right[42:44] == ['476269', '2?????']
merge = right[:42] + ['?76269'] + left[27:41] + right[44:47] + left[41:]
assert merge == b['edition'] and len(merge) == 72 and sum(g.isdigit() for g in merge) == 62
assert merge[60] == '481003' and project('481003')[2] == 'нап' and project('489003')[2] == '?бп'
print('B manuscript alignment agrees. B61 test 489003 → ?бп, edition 481003 → нап.')
prefix = [project(g, i%2)[2] for i, g in enumerate(right[:39])]
assert ''.join(prefix).count('?') == 1 and prefix[31:34] == ['фео', 'дос', 'ияк']
print('B, p.68 fixed alternation, 116/117 in range:', '|'.join(prefix))

abc = key['alphabet']
if len(sys.argv) == 2:
    data = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == '0b108580d520074f46e0f5b9d39c203495ed75f3eef000e79be25f4e95c4d666'
else:
    name = 'targets/stomoniakov1921/ru_wiki_corpus.txt.gz'
    p = D.parents[1]/name
    data = gzip.decompress(p.read_bytes() if p.exists() else subprocess.check_output(
        ['git', 'show', 'HEAD:'+name], cwd=D.parents[1]))
print('Corpus SHA256', hashlib.sha256(data).hexdigest())
raw = data.decode('utf-8').lower()
fold = str.maketrans('ёйъэ', 'еиье')
heads = {''.join(dict.fromkeys(w.translate(fold))) for w in re.findall('[а-яё]+', raw)}
heads = sorted(h for h in heads if len(h) == 8 and set(h) <= set(abc))
if key['keyword'] not in heads:
    print('Adding the fixed test keyword to corpus alternatives.')
    heads.append(key['keyword'])
# Smooth each conditional distribution with half a count of the lower order model.
letters = np.array([abc.index(c) for c in raw.translate(fold) if c in abc], dtype=np.int32)
probs = (np.bincount(letters, minlength=29)+1)/(len(letters)+29)
q = letters
for order in (2, 3, 4):
    q = q[:-1]*29+letters[order-1:]
    counts = np.bincount(q, minlength=29**order).reshape((29,)*order)
    probs = (counts+0.5*probs)/(counts.sum(axis=-1, keepdims=True)+0.5)
lm = np.log(probs).astype(np.float32)
rng = np.random.default_rng(19210426)


def perm(r):
    return np.array([abc.index(c) for c in r])


def test(label, groups):
    seq = []
    positions = {k: [] for k in key['subtract']}
    for g in groups:
        if g.startswith('['):
            seq.append(-1)
            continue
        phase, pairs, text = project(g)
        if '?' not in text:
            positions[phase].append(len(seq))
        seq.extend(int(v)-1 if v in key['map'] else -1 for v in pairs)
    seq = np.array(seq)
    starts = np.flatnonzero(np.convolve(seq < 0, np.ones(4), 'valid') == 0)
    windows = starts[:, None]+np.arange(4)

    def score(table, values=seq):
        return float(lm[tuple(table[values[windows]].T)].sum())

    fixed = perm(row)
    actual = score(fixed)
    # Море, 631/3. Supply ф at 11, retain л at 15 and р at 16.
    other = score(perm('оадксхщяюшфпиглрбжмтцьычунзве'))
    better = sum(score(perm(alphabet(h))) > actual for h in heads)
    random = sum(score(rng.permutation(29)) >= actual for _ in range(10000))
    exceed = 0
    triples = [np.array(ix)[:, None]+np.arange(3) for ix in positions.values()]
    for _ in range(1999):
        shuffled = seq.copy()
        for ix in triples:
            shuffled[ix] = seq[rng.permutation(ix)]
        exceed += score(fixed, shuffled) >= actual
    print(label, len(starts), 'windows, score %.2f, Море %.2f' % (actual, other),
          'rank', better+1, 'of', len(heads), 'random >=', random, '/10000, shuffles >=', exceed, '/1999')


test('A', witnesses(docs[0])['edition'])
fields = witnesses(docs[1])['edition']
cut = fields.index('621111')
assert sum(not g.startswith('[') for g in fields[:cut]) == 59
assert set(a) & set(merge[:59]) == {'481002', '281407', '475477'}
test('B 1–59', fields[:cut])
test('B 1–59 excluding 1, 19, 20, 44', ['??????' if g in a or g == '330196' else g for g in fields[:cut]])
