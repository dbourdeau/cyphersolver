"""The two letters of 1676 (BNE Mss/2413), read with key v6 and the new values, and the word count.

    python replay.py            prints the counts and checks words.tsv and decryption/*-1676_keyv6.txt
    python replay.py --write    writes those files
    python docs/_replay.py monterrey1675    compares the key's output with the reading

Groups: transcription/mss2413_1676/<letter>_cipher.txt, with corrections.tsv. Key: verification/key_v6.tsv, then the
values marked "used" in verification/key_v7_additions.tsv. Rules of scripts/prepare_keyv6.py: N repeats the group before
it, and a code word before a vowel sign is a stem. A group with ? (doubtful, or cut by the binding) gives nothing in the
strict count. A word of reading/<letter>_reading.md counts when its groups spell it exactly; a word in [ ] is a hole. … stands for signs
at the start or the end that belong to no word; it is not counted.
The three letters of 1675 have their own count, scripts/count_keyv6.py."""
import difflib, functools, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ['1118-1676', '0406-1676']
VOWELS = {'+', '#dcross', '#wave', 'T'}
WORD_VALUES = {'ue': 'V.E.', 'suma': 'S.M.'}
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'verification/key_v6.tsv and key_v7_additions.tsv',
           'transcription': 'transcription/mss2413_1676/*_cipher.txt', 'reading': 'reading/*-1676_reading.md'}


def text(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def table(name):
    return [l.split('\t') for l in text(name).splitlines() if l.strip()]


def load_key(additions=True):
    k = {r[0]: (r[1] if len(r) > 1 else '') for r in table('verification/key_v6.tsv')}
    if additions:
        k.update({r[0]: r[1] for r in table('verification/key_v7_additions.tsv')[1:] if r[5] == 'used'})
    return k


def groups(doc, key, corrected=True):
    """-> [(line, group, doubtful, value or None)]"""
    fix = {(r[1], int(r[2])): (r[3], r[4]) for r in table('transcription/mss2413_1676/corrections.tsv')[1:] if r[0] == doc}
    out = []
    for l in text('transcription/mss2413_1676/%s_cipher.txt' % doc).splitlines():
        m = re.match(r'([rv]\d\d)\t(.*)', l)
        if not m:
            continue
        row = []
        for i, g in enumerate(re.sub(r'\{[^}]*\}', ' ', m[2]).split(), 1):
            doubt, g = g.endswith('?'), g.rstrip('?')
            if corrected and (m[1], i) in fix:
                old, new = fix[m[1], i]
                assert g == old, (doc, m[1], i, g)
                g = new
            if g == 'N' and row and not row[-1][1].startswith('#'):
                g = row[-1][1]
            row.append([m[1], g, doubt])
        for a, b in zip(row, row[1:]):
            if a[1] + "'" in key and b[1] in VOWELS:
                a[1] += "'"
        out += row
    return [(l, g, d, key.get(g.replace('#', 'sg_'))) for l, g, d in out]


def words(doc):
    body = text('reading/%s_reading.md' % doc).split('## Reading\n')[1].split('\n## ')[0]
    return re.sub(r'[,;:]|\.(?=\s|$)(?<!E\.)(?<!M\.)', '', body).split()


@functools.lru_cache(maxsize=None)
def likeness(a, b):
    """For holes only: places the groups of a miswritten or cut word beside it. It does not touch the count."""
    same = sum(m.size for m in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks())
    return 2 * same - len(a) - len(b)


@functools.lru_cache(maxsize=None)
def judge(doc, additions=True, corrected=True, strict=True):
    """-> [(word, first group, last group + 1, 1 if the groups spell it)], the division that makes most words exact."""
    G = groups(doc, load_key(additions), corrected)
    V = [None if v is None or (strict and d) else v for _, _, d, v in G]
    best, back = {0: (0, 0)}, []
    W = words(doc)
    for k, w in enumerate(W):
        marked = '[' in w
        bare = re.sub(r'[\[\],]|(?<=[a-zú])\.', '', w)
        t = {v: k for k, v in WORD_VALUES.items()}.get(bare, bare.lower())
        new, b = {}, {}
        near = len(V) * k / len(W)
        for i, s in best.items():
            if abs(i - near) > 50 and len(best) > 1:
                continue
            for j in range(i, min(len(V), i + 16) + 1):
                known = ''.join(v or '' for v in V[i:j])
                hit = int((not marked or not strict) and j > i and None not in V[i:j] and known == t)
                sc = (s[0] + hit, s[1] + (0 if hit or w == '…' else likeness(''.join(v or '' for *_, v in G[i:j]), t)))
                if j not in new or sc > new[j]:
                    new[j], b[j] = sc, (i, hit)
        best = new
        back.append(b)
    j, out = len(V), []
    for w, b in zip(reversed(words(doc)), reversed(back)):
        i, hit = b[j]
        out.append((w, i, j, hit))
        j = i
    return G, out[::-1]


def counts(doc, **how):
    res = [r for r in judge(doc, **how)[1] if r[0] != '…']
    return sum(r[3] for r in res), len(res)


def outputs():
    files = {}
    rows = ['letter\tword_no\tline\tword\tgroups\tkey_output\tstate']
    for doc in DOCS:
        G, res = judge(doc)
        for n, (w, i, j, hit) in enumerate(res, 1):
            rows.append('\t'.join([doc, str(n), G[min(i, len(G) - 1)][0], w, ' '.join(g + '?' * d for _, g, d, _ in G[i:j]),
                                   ' '.join('_' if v == '' else '[%s]' % g if v is None else v + '?' * d for _, g, d, v in G[i:j]),
                                   'not a word' if w == '…' else 'exact' if hit else 'hole']))
        lines = {}
        for l, g, d, v in groups(doc, load_key(False), False):
            lines.setdefault(l, []).append('_' if v == '' else '[%s]' % g if v is None else v + '?' * d)
        files['decryption/%s_keyv6.txt' % doc] = ('# replay.py: key v6 alone on the copy as sent, no corrections. _ = null, [x] = no value, ? = doubtful or cut\n'
                                                  + ''.join('%s\t%s\n' % (l, ' '.join(v)) for l, v in lines.items()))
    files['reading/words_1676.tsv'] = '\n'.join(rows) + '\n'
    return files


def mechanical():
    out = []
    for doc in DOCS:
        G, res = judge(doc)
        out.append((doc, [[(g, None if v is None or d else v) for _, g, d, v in G[i:j]] for _, i, j, _ in res if j > i]))
    return out


def reading():
    """A word that its groups do not spell is a hole here too, one # for each letter that the key gives."""
    out = {}
    for doc in DOCS:
        G, res = judge(doc)
        out[doc] = ' '.join({v: k for k, v in WORD_VALUES.items()}.get(w, w) if hit else
                            '[%s]' % ('#' * sum(1 if d or v is None else len(v) for _, _, d, v in G[i:j])) for w, i, j, hit in res if j > i)
    return out


if __name__ == '__main__':
    for doc in DOCS:
        unmarked = [r[0] for r in judge(doc)[1] if not r[3] and '[' not in r[0] and r[0] != '…']
        assert not unmarked, (doc, 'holes without a mark', unmarked)
        print(doc, 'strict %d of %d' % counts(doc), '| key v6 unchanged %d of %d' % counts(doc, additions=False, corrected=False),
              '| with the doubtful and cut groups as copied %d' % counts(doc, strict=False)[0])
    for name, body in outputs().items():
        if '--write' in sys.argv:
            with open(os.path.join(HERE, name), 'w', encoding='utf-8', newline='\n') as f:
                f.write(body)
        else:
            assert text(name) == body, name + ' is out of date'
    print('files written' if '--write' in sys.argv else 'files match')
