"""Consistency check of the three leaves of issue #2529 (written at the integration, 17 Dec 2026; stdlib only).
Run from the repository root: python targets/anover1610/contributor_bauchau_242_35_59_60/check_pairs.py
It pairs each transcription line with its mechanical decryption line token for token, builds the sign-to-value table of
the three leaves, checks that no sign takes two values, counts the signs without a value, and compares the table with the
first 74 rows of targets/anover1610/key.tsv (the earlier key, Garvia Garcia) and with the aligned pair 242,59 / 242,60.
It checks the contributor's table for consistency; it does not check any transcription against the manuscript."""
import collections, difflib, pathlib
D = pathlib.Path(__file__).resolve().parent

def lines(name):
    out = []
    for l in (D / name).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            lab, toks = l.split('\t', 1)
            out.append((lab, toks.split()))
    return out

pairs = []
for nm in ('242_35', '242_59', '242_60'):
    tr, de = lines(f'transcription_{nm}.txt'), lines(f'decryption_{nm}.txt')
    assert [a for a, _ in tr] == [a for a, _ in de]
    for (lab, t), (_, d) in zip(tr, de):
        assert len(t) == len(d), (lab, len(t), len(d))
        pairs.append((lab, t, d))
tab = collections.defaultdict(collections.Counter)
for lab, t, d in pairs:
    for a, v in zip(t, d):
        tab[a][v] += 1
print('lines paired:', len(pairs), '; tokens:', sum(len(t) for _, t, _ in pairs), '; distinct signs:', len(tab))
print('signs with two values:', [a for a, c in tab.items() if len(c) > 1])
unread = [a for a, c in tab.items() if next(iter(c)).startswith('[')]
print('signs without a value:', len(unread), '; tokens:', sum(sum(tab[a].values()) for a in unread))
old = {}
for l in (D.parent / 'key.tsv').read_text(encoding='utf-8').splitlines():
    f = l.split('\t')
    if l.startswith('#') or f[0] == 'group':
        if l.startswith('# Added 17 Dec 2026'):
            break
        continue
    old[f[0]] = f[1]
common = [a for a in tab if a in old]
print('signs also in the earlier 74 rows:', len(common), '; same value:',
      sum(1 for a in common if next(iter(tab[a])) == old[a]), '; different:',
      [(a, next(iter(tab[a])), old[a]) for a in common if next(iter(tab[a])) != old[a]])
def letters(prefix):
    s = []
    for lab, t, d in pairs:
        if lab.startswith(prefix):
            s += [v for v in d]
    return s
m, n = letters('242,59'), letters('242,60')
bare = lambda L: ''.join(x if not x.startswith('[') else '?' for x in L)
print('242,59 / 242,60 decoded strings, difflib ratio:', round(difflib.SequenceMatcher(None, bare(m), bare(n), autojunk=False).ratio(), 2))
