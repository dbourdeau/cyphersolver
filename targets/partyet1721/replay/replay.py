"""Replay of key.tsv on the legible groups of transcription.txt, against reading.md (issue #938, 10 Dec 2026).

    python targets/partyet1721/replay/replay.py      (writes nothing; the output is filed as replay.out)

1. Group count. Every legible group is looked up in key.tsv twice: in the published key (all rows, SHA-256 printed)
   and in the rows above the line "# values attested after the freeze", an approximation of the table frozen on
   28 Oct 2026 (key_v1.tsv is not in the repository, so the approximation is ours, not the frozen file). A group
   counts when the key has a value for it and its word is read exactly in reading.md (not a probable {x} word).
2. Segmentation. The letters of the reading's cipher passage (case, accents and punctuation dropped, v = u, j = i)
   are aligned with the sequence of groups, each group taking any of its key values (a/b = a or b; x(y) = x or xy;
   (x) = x). The program counts every alignment, by dynamic programming. The damaged 4? and the {r} it carries,
   and the {dé} carried by the group hidden in the binding, are left out on both sides. Where no exact alignment
   exists, it counts alignments with the fewest letters of the reading that no group gives (an unmarked letter) and
   prints them.
"""
import os, re, hashlib, unicodedata, itertools
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def fold(s):
    out = []
    for c in unicodedata.normalize('NFD', s.lower()):
        if c.isascii() and c.isalpha():
            out.append({'v': 'u', 'j': 'i'}.get(c, c))
    return ''.join(out)

def variants(v):
    v = v.replace('(?)', '').strip()
    out = set()
    for alt in v.split('/'):
        m = re.fullmatch(r'(\w*)\((\w+)\)', alt)
        if m:
            out.add(m.group(1) + m.group(2))
            if m.group(1): out.add(m.group(1))
        else:
            out.add(alt)
    return sorted({fold(x) for x in out if fold(x)})

def load_key():
    path = os.path.join(HERE, 'key.tsv')
    raw = open(path, 'rb').read()
    pub, frozen, section = {}, {}, 'frozen'
    for l in raw.decode('utf-8').splitlines():
        if l.startswith('# values attested after the freeze'): section = 'after'
        if l.startswith('#') or not l.strip(): continue
        p = l.split('\t')
        if not p[0].isdigit(): continue
        vs = variants(p[1])
        if not vs or p[1].strip() == '?': continue
        pub.setdefault(p[0], set()).update(vs)
        if section == 'frozen': frozen.setdefault(p[0], set()).update(vs)
    return hashlib.sha256(raw).hexdigest(), pub, frozen

def load_groups():
    gs = []
    for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if l.startswith('#') or '\t' not in l: continue
        label, body = l.rstrip('\n').split('\t')
        body = re.sub(r'\(\+\?[^)]*\)', ' ', body)
        for t in re.split(r'[.\s]+', body):
            t = t.strip('_')
            if t: gs.append((label, t, '?' in t))
    return gs

def load_reading():
    t = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    t = t.split('\n## ')[0]
    t = t[t.index('›') + 1:t.rindex('‹')]
    return t

# The word each group belongs to, from decryption.txt's group lines (the transcriber's division of groups into
# words); used only to know which groups sit in a probable word.
def word_of_groups():
    words, cur = [], []
    lines = open(os.path.join(HERE, 'decryption.txt'), encoding='utf-8').read().split('\n## ')[1:]
    out = []
    for blk in lines:
        ls = blk.split('\n')
        toks = ls[2].split()
        if '(+?' in ls[1]:          # the last token is carried by the group hidden in the binding, not transcribed
            toks = toks[:-1] + ['{' + toks[-1].strip('{}') + '>']  # kept glued to the group before it, see below
            toks[-2] = toks[-2] + toks[-1]; toks = toks[:-1]
        out.extend(toks)
    return out

def count_alignments(seq, text, key):
    """seq: list of groups; returns (n exact alignments, min unmarked letters, n alignments at that minimum, one path)."""
    INF = 10**9
    n, m = len(seq), len(text)
    # best[i][j] = (min extra letters, count, back) aligning seq[:i] with text[:j]
    best = [[(INF, 0, None) for _ in range(m + 1)] for _ in range(n + 1)]
    best[0][0] = (0, 1, None)
    for i in range(n + 1):
        for j in range(m + 1):
            c, k, _ = best[i][j]
            if c >= INF: continue
            if j < m:   # a reading letter no group gives
                cand = (c + 1, k)
                cur = best[i][j + 1]
                if cand[0] < cur[0]: best[i][j + 1] = (cand[0], cand[1], (i, j, None))
                elif cand[0] == cur[0]: best[i][j + 1] = (cur[0], cur[1] + cand[1], cur[2])
            if i < n:
                for v in key.get(seq[i], ()):
                    if text.startswith(v, j):
                        cur = best[i + 1][j + len(v)]
                        if c < cur[0]: best[i + 1][j + len(v)] = (c, k, (i, j, v))
                        elif c == cur[0]: best[i + 1][j + len(v)] = (cur[0], cur[1] + k, cur[2])
    c, k, _ = best[n][m]
    path, i, j = [], n, m
    while (i, j) != (0, 0) and best[i][j][2]:
        pi, pj, v = best[i][j][2]
        path.append((seq[pi] if v is not None else None, v if v is not None else text[pj]))
        i, j = pi, pj
    return c, k, path[::-1]

def main():
    sha, pub, frozen = load_key()
    gs = load_groups()
    legible = [g for g in gs if not g[2]]
    print('key.tsv SHA-256', sha)
    print('positions', len(gs), '| legible', len(legible), '| damaged', [g[1] for g in gs if g[2]])
    toks = word_of_groups()
    assert len(toks) == len(gs), (len(toks), len(gs))
    # probable words: a {..} token and the tokens of the same word before it on the line (dernie{r}, déci{dé})
    reading = load_reading()
    probable_words = [w for w in re.findall(r"[\w’']*\{[^}]*\}", reading)]
    print('probable words in reading.md:', probable_words)
    prob_groups = set()
    for w in probable_words:
        stem = fold(w.split('{')[0].split('’')[-1])
        # walk back from each {..} token collecting tokens until their letters spell the stem
        for idx, t in enumerate(toks):
            if '{' in t:
                acc, k = fold(t.split('{')[0]), idx - 1
                while k >= 0 and len(acc) < len(stem):
                    acc = fold(toks[k]) + acc; k -= 1
                if acc == stem:
                    prob_groups.update(range(k + 1, idx + 1))
    prob_groups = {i for i in prob_groups if not gs[i][2]} | {i for i in prob_groups if gs[i][2]}
    for name, key in (('published key.tsv', pub), ('rows before the freeze line (approximation of key_v1.tsv)', frozen)):
        ok, miss_key, in_prob = [], [], []
        for i, (lab, g, dmg) in enumerate(gs):
            if dmg: continue
            if i in prob_groups: in_prob.append(g); continue
            if g.strip('_') in key: ok.append(g)
            else: miss_key.append(g)
        print(f'\n[{name}] {len(key)} groups with a value')
        print(f'  legible groups with a key value, in words read exactly: {len(ok)} of {len(legible)}')
        print(f'  legible groups inside a probable word: {len(in_prob)} {in_prob}')
        print(f'  legible groups the key has no value for: {len(miss_key)} {miss_key}')
    # segmentation
    text = fold(re.sub(r'\{[^}]*\}', '', reading))
    seq = [g for (lab, g, dmg) in gs if not dmg]
    for name, key in (('published key.tsv', pub),):
        c, k, path = count_alignments(seq, text, key)
        print(f'\n[segmentation, {name}] reading letters {len(text)}, groups {len(seq)}')
        print(f'  fewest reading letters no group gives: {c}; alignments at that minimum: {k}')
        extra = [(n, v) for n, (g, v) in enumerate(path) if g is None]
        print('  letters no group gives (position in path, letter):', extra)
        print('  path:', ' '.join(f'{g}={v}' if g else f'+{v}' for g, v in path))

if __name__ == '__main__':
    main()
