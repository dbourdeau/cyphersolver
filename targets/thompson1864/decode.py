"""Letter of 13 October 1864: apply key.tsv to transcription.txt, count, and test the key on the part it was not learnt from.

python decode.py            write decryption.txt (the unedited output of the key, line by line)
python decode.py --check    rebuild it, compare, and compare the reading and the counts in profile.json
python decode.py --test     learn the 26 shifts from the part with a known clear text only and apply them to sheets 1-4
python decode.py --count    how often the number under a sign is the next in the count of its clear letter (sheets 1-4)
python decode.py --oct19    write oct19/key_fit.txt: the same key against the answer of 19 October
"""
import collections, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = 'abcdefghijklmnopqrstuvwxyz'
# The part whose clear text stands on image 327 and in the trial books: it begins at "P- c2 y20" on sheet 4.
START = ['P-', 'c2', 'y20']


def text(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def rows(name):
    return [l for l in text(name).splitlines() if l.strip() and not l.startswith('#')]


def key():
    return {c: int(s) for c, s, _ in (l.split('\t') for l in rows('key.tsv')[1:])}


def lines():
    """[(sheet, line, [group, ...], runs_on)], a group being a list of signs such as 'c2'."""
    out, sheet, n = [], 0, 0
    for l in rows('transcription.txt'):
        if l.startswith('@sheet'):
            sheet, n = int(l.split()[1]), 0
            continue
        n += 1
        out.append((sheet, n, [[t for t in g.split() if t != '='] for g in l.split('|')], l.endswith('=')))
    return out


def groups():
    """Groups in order, a word that runs over a line end joined."""
    out, join = [], False
    for sheet, _, gs, on in lines():
        for g in gs:
            if join:
                out[-1][1].extend(g)
            else:
                out.append((sheet, list(g)))
            join = False
        join = on
    return out


def idle(t):
    return t[0].isupper() and t[1:] == '-'


def number(t):
    return None if t[1:] == '?' else 0 if t[1:] == '-' else int(t[1:])


def letter(t, k):
    n = number(t)
    return '?' if n is None or t[0] == '?' else A[(n + k[t[0].lower()]) % 26]


def decode(g, k):
    return ''.join(letter(t, k) for t in g if not idle(t))


def start(gs):
    return next(i for i, (_, g) in enumerate(gs) if g[:3] == START)


def decryption():
    k = key()
    o = ['# The key (key.tsv) applied to every sign of transcription.txt; nothing edited. ? = sign not settled on the image.',
         '# s = signs, k = output of the key. Written by decode.py.']
    for sheet, n, gs, on in lines():
        o += [f'{sheet}.{n} s  ' + ' | '.join(' '.join(g) for g in gs) + (' =' if on else ''),
              f'{sheet}.{n} k  ' + ' | '.join(decode(g, k) for g in gs) + (' =' if on else '')]
    return '\n'.join(o) + '\n'


def table():
    """words.tsv: group(s), output of the key, word of the reading."""
    return [l.split('\t') for l in rows('work/words.tsv')[1:]]


def clear():
    """The known clear text cut as the groups are; _ = a sign with nothing against it."""
    return ' '.join(rows('work/known_clear.txt')).split()


def learn(pairs):
    v = collections.defaultdict(collections.Counter)
    for t, p in pairs:
        if p != '_' and number(t) is not None and t[0] != '?':
            v[t[0].lower()][(A.index(p) - number(t)) % 26] += 1
    return {c: x.most_common(1)[0][0] for c, x in v.items()}, sum(x.most_common(1)[0][1] for x in v.values()), sum(sum(x.values()) for x in v.values())


def test():
    gs = groups()
    s = start(gs)
    known, new, cl = [[t for t in g if not idle(t)] for _, g in gs[s:]], [g for _, g in gs[:s]], clear()
    assert [len(g) for g in known] == [len(c) for c in cl]
    pairs = [(t, p) for g, c in zip(known, cl) for t, p in zip(g, c)]
    k, fit, n = learn(pairs)
    print(f'learnt from the known part: {len(k)} cipher letters, {fit} of {n} signs agree; same as key.tsv: {k == key()}')
    slid = [learn([(pairs[i][0], pairs[(i + d) % len(pairs)][1]) for i in range(len(pairs))])[1] for d in range(1, len(pairs))]
    print(f'control: the clear text slid along by 1 to {len(pairs) - 1} places, at most {max(slid)} of {n} agree')
    want = [''.join(c for c in w[4]) for w in table()]
    want = [w for w, r in zip(want, table()) if r[0].startswith('new')]
    got = [''.join(decode(g, k) for g in j) for j in joined(new)]
    assert len(got) == len(want), (len(got), len(want))
    hit = lambda kk: sum(''.join(decode(g, kk) for g in j) == w for j, w in zip(joined(new), want))
    print(f'held out, sheets 1-4 to the last word before the known part: {hit(k)} of {len(want)} words come out exactly as read')
    random.seed(1864)
    r = []
    for _ in range(1000):
        v = list(k.values())
        random.shuffle(v)
        r.append(hit(dict(zip(k, v))))
    print(f'control: 1000 keys with the same shifts dealt out at random, at most {max(r)} words, {sum(r) / len(r):.2f} on average')


def joined(gs):
    """Groups put together as in words.tsv (the clerk cut some words in two or ran two together)."""
    out, i = [], 0
    for r in table():
        n = int(r[1])
        if not r[0].startswith('new'):
            break
        out.append(gs[i:i + n])
        i += n
    assert i == len(gs), (i, len(gs))
    return out


def count():
    """The count, on the signs of the new part whose letter the key gives as read."""
    k, last, by, n, seen = key(), {}, collections.Counter(), 0, collections.Counter()
    for j, r in zip(joined([g for _, g in groups()[:start(groups())]]), table()):
        signs = [t for g in j for t in g if not idle(t)]
        if r[4] == 'thesame':   # sheet 4, line 4: every letter starts again at 0 here
            last = {}
        if len(signs) != len(r[4]):
            signs, word = (signs[1:], r[4]) if r[4] == 'washington' else (signs, 'tousands')
        else:
            word = r[4]
        for t, c in zip(signs, word):
            due = (last.get(c, -1) + 1) % 26
            if letter(t, k) == c:
                n += 1
                last[c] = number(t)
                by['next' if number(t) == due else 'other'] += 1
            else:
                last[c] = due
    print(f'{n} signs whose letter the key gives as read:', dict(by))
    v = collections.Counter(l.rstrip('\n').split('\t')[8] for l in rows('work/slips.tsv')[1:])
    print('the letters it gives wrongly (work/slips.tsv):', dict(v))


def oct19():
    k = key()
    cipher = ' '.join(rows('oct19/transcription.txt')).split()
    body = text('oct19/clear_text.md').split('Oct. 19, 1864', 1)[1].lower()
    clear_ = re.findall('[a-z]+', body)
    assert [len(c) for c in cipher] == [len(c) for c in clear_]
    fit = lambda kk: [[None if x == '?' else (A.index(p) - kk[x]) % 26 for x, p in zip(c, w)] for c, w in zip(cipher, clear_)]
    f = fit(k)
    flat = [n for w in f for n in w if n is not None]
    low = sum(n < 5 for n in flat)
    whole = sum(all(n is not None and n < 5 for n in w) for w in f)
    random.seed(1864)
    best = []
    for _ in range(1000):
        v = list(k.values())
        random.shuffle(v)
        c = collections.Counter(n for w in fit(dict(zip(k, v))) for n in w)
        best.append(max(sum(c[(b + i) % 26] for i in range(5)) for b in range(26)))
    o = ['# The key of the letter of 13 October against the answer. The sheet has no numbers; the last column is the number each sign would need for the clear letter (? = letter not settled).',
         f'# {low} of {len(flat)} signs need a number from 0 to 4; {whole} of {len(f)} words need nothing else.',
         f'# Control: 1000 keys with the shifts dealt out at random, best run of five numbers for each: at most {max(best)}, {sum(best) / len(best):.0f} on average.',
         'cipher\tclear text (images 337, 338)\tnumbers']
    o += [f"{c}\t{w}\t{' '.join('?' if n is None else str(n) for n in x)}" for c, w, x in zip(cipher, clear_, f)]
    return '\n'.join(o) + '\n'


def reading_words():
    body = text('reading.md').split('October 13th 1864', 1)[1]
    body = body.replace('[t]he same', '[t]hesame')
    return [w.strip('.,').lower() for w in body.split()]


if __name__ == '__main__':
    if '--test' in sys.argv:
        test()
    elif '--check' in sys.argv:
        t = table()
        out = [decode(g, key()) for _, g in groups()]
        i, same = 0, True
        for r in t:
            same = same and ' '.join(out[i:i + int(r[1])]) == r[3]
            i += int(r[1])
        new = [r for r in t if r[0] == 'new']
        holes = sum('[' in r[5].replace('{-}', '') for r in new)   # {+x}: given by the count (count_decode.py), read
        e = next(x for x in json.loads(text('profile.json'))['outcome']['texts'] if x['doc'] == 'thompson-13oct1864')
        checks = {'decryption.txt is the output of the key': text('decryption.txt') == decryption(),
                  'work/words.tsv has that output, group by group': same and i == len(out),
                  'reading.md has the marked words of work/words.tsv': reading_words() == [r[5] for r in t],
                  f'counts in profile.json ({len(t)} words, {holes} holes)': (e['cipher_words'], e['holes'], e['read_share']) == (len(t), holes, round(1 - holes / len(t), 3)),
                  'oct19/key_fit.txt': text('oct19/key_fit.txt') == oct19()}
        for n, v in checks.items():
            print('ok  ' if v else 'FAIL', n)
        ok = all(checks.values())
        sys.exit(0 if ok else 1)
    elif '--count' in sys.argv:
        count()
    elif '--oct19' in sys.argv:
        with open(os.path.join(HERE, 'oct19/key_fit.txt'), 'w', encoding='utf-8') as f:
            f.write(oct19())
    else:
        with open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8') as f:
            f.write(decryption())
