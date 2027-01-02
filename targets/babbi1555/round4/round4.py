"""Round 4: decode, word table and counts for 445 c. 386r and 402 A c. 675r. Standard library only.

    python3 targets/babbi1555/round4/round4.py            print counts and tests, compare the stored outputs
    python3 targets/babbi1555/round4/round4.py --write    write decryption_*.txt and words_*.tsv again

Transcription: `5.` dot below, `5^` dot above, no mark = no dot; `?` = the blind copy was unsure of the shape and the option was picked
with key and sentence; `Z` = a figure the image does not give. Key: key.tsv (sign + place of the dot). A figure with a dot
below is a letter; other figures go in pairs; a pair with a dot above each figure is a null. In the decryption `[51^]` is
a sign without a value, `[Z..]` a sign with a figure not seen, `|` a null, `<..>` a word sign.
Word rule: the division files reading/words_*.txt may only contain what the key gives; a word with an unknown sign (#), an unseen
figure (#) or a supplied letter ({a}) is a hole.
"""
import csv, math, random, re, sys
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
PAGES = ('445_386', '402A_675')
DOT = {0: 'none', 1: 'above'}


def rows(p):
    return list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))


KEY = {(r['sign'], r['dot']): (r['value'], r['kind']) for r in rows(H / 'key.tsv')}
OLD = {r['symbol']: r['value'] for r in rows(H.parent / 'key.tsv')}
# round-2 labels written as figures: 1y = 19, u = 15, 92 = 42, 5y = 59, y. = 9.; the lone y and the old "9." are dropped
OLD = {{'1y': '19', 'u': '15', '92': '42', '5y': '59', 'y.': '9.', '9.': 'x', 'y': 'x'}.get(k, k): v for k, v in OLD.items()}

# Signs Jason Alan Merchant had published by 10 Dec 2026 (lead2330/: addendum, CONTRIBUTOR_NOTES.md, p2dec.py), in our figures: his 92 is 42, 93 is
# also 43, 84 is 54. 52 without a dot he gives as "?cap.no". With the round-2 table they make the "his values" count.
MERCHANT = {(x, 'none') for x in '18 30 40 11 22 50 23 42 43 53 54 65 93 52'.split()} | {(x, 'above') for x in '38 52 55 67 68'.split()}


def signs(line):
    """(sign, dot, unsure, unseen) for every sign of a line."""
    ts, out, i = line.replace('Z/', 'Z/').split(), [], 0
    while i < len(ts):
        t = ts[i]
        if t == 'Z/':
            out.append(('Z', 'none', True, True)); i += 1
        elif '.' in t:
            out.append((t[0], 'below', '?' in t, 'Z' in t)); i += 1
        else:
            u = ts[i + 1]
            a = ('^' in t) + ('^' in u)
            out.append((t[0] + u[0], 'null' if a == 2 else DOT[a], '?' in t + u, 'Z' in t + u)); i += 2
    return out


def lines(page):
    return [(l[:3], signs(l[5:])) for l in open(H / f'transcription_{page}.txt', encoding='utf-8')]


def value(s, key=KEY):
    """Text of a sign, or None when the key has none."""
    if s[3]:
        return None
    if s[1] == 'null':
        return ''
    v = key.get(s[:2])
    return v[0] if v else None


def name(s):
    return s[0] + {'below': '.', 'above': '^', 'null': '^^', 'none': ''}[s[1]]


def decode(page):
    out = []
    for n, ss in lines(page):
        t = ''
        for s in ss:
            v = value(s)
            t += '|' if s[1] == 'null' and not s[3] else f' [{name(s)}] ' if v is None else \
                f' <{v}> ' if KEY[s[:2]][1] == 'word' else v
        out.append(n + ': ' + re.sub(' +', ' ', t).strip())
    return '\n'.join(out) + '\n'


def words(page):
    flat = [(n,) + s for n, ss in lines(page) for s in ss]
    ws = []
    for l in open(H / 'reading' / f'words_{page}.txt', encoding='utf-8'):
        for w in l[5:].split():
            if ws and ws[-1].endswith('-'):
                ws[-1] = ws[-1][:-1] + w
            else:
                ws.append(w)
    k, out = 0, []
    for w in ws:
        want, got, used = re.sub(r"\{[^}]*\}|'", '', w), '', []
        while got != want:
            assert k < len(flat) and len(got) <= len(want), (page, w, got)
            s = flat[k]; k += 1
            v = value(s[1:])
            got += '#' if v is None else v
            if v != '':
                used.append(s)
        hole = '#' in w or '{' in w
        st = 'hole' if hole else 'context' if any(s[3] for s in used) else 'image'
        new = not hole and any(OLD.get(s[1] + ('.' if s[2] == 'below' else '')) != value(s[1:]) for s in used)
        out.append((used[0][0], w, ' '.join(name(s[1:]) + ('?' if s[3] else '') for s in used), st, 'yes' if new else 'no'))
    assert all(value(s[1:]) == '' for s in flat[k:]), 'figures left over'
    return out


def table(page):
    return 'line\tword\tsigns\tstatus\tneeds_a_round4_value\n' + ''.join('\t'.join(r) + '\n' for r in words(page))


def counts():
    tot = Counter()
    for page in PAGES + ('both',):
        if page != 'both':
            r = words(page)
            c = Counter(n=len(r), image=sum(x[3] == 'image' for x in r), ctx=sum(x[3] == 'context' for x in r),
                        old=sum(x[3] != 'hole' and x[4] == 'no' for x in r), his=his_words(page))
            tot += c
        else:
            c = tot
        rd = c['image'] + c['ctx']
        print(f"{page}: {c['n']} words, {rd} read ({rd / c['n']:.1%}), {c['n'] - rd} holes; image alone {c['image']} "
              f"({c['image'] / c['n']:.1%}); with the round-2 values only {c['old']} ({c['old'] / c['n']:.1%}); "
              f"with those and Merchant's {c['his']} ({c['his'] / c['n']:.1%})")


def his_words(page):
    """Words of the full count whose every sign is in the round-2 table or among Merchant's published signs."""
    lab = {'.': 'below', '^': 'above'}

    def known(t):
        t = t.rstrip('?')
        s = (t.rstrip('.^'), lab.get(t[-1], 'none'))
        return s in MERCHANT or OLD.get(s[0] + ('.' if s[1] == 'below' else '')) == KEY[s][0]
    return sum(r[3] != 'hole' and all(known(t) for t in r[2].split()) for r in words(page))


def same(a, b):
    f = lambda x: x.lower().replace('v', 'u').replace('.', '')
    return f(a) == f(b)


def test_281r():
    """Every sign of the published alignment of 456 c. 281r (not used for the key) against the key, and 1,000 shuffled keys."""
    txt = (H.parent / 'lead2330' / 'babbi1555_456_281r_alignment.txt').read_text(encoding='utf-8')
    lab = {'1y': '19', 'y.': '9.', '5y': '59', 'y3': '93'}
    pairs = [(lab.get(a, a), b) for a, b in re.findall(r'(\S+)=([^\s\[]+)', txt)]

    def look(key, s):       # the alignment does not record dots above: try both
        if s.endswith('.'):
            return [key[(s[0], 'below')][0]] if (s[0], 'below') in key else []
        return [key[(s, d)][0] for d in ('none', 'above') if (s, d) in key]
    agree = sum(any(same(v, x) for x in look(KEY, s)) for s, v in pairs)
    none = Counter(s + ' ' + v for s, v in pairs if not look(KEY, s))
    against = Counter(s + ' ' + v for s, v in pairs if look(KEY, s) and not any(same(v, x) for x in look(KEY, s)))
    rnd, best = random.Random(1), 0
    for _ in range(1000):
        q = {}
        for kind in ('letter', 'word'):
            ks = [k for k in KEY if KEY[k][1] == kind]; vs = [KEY[k] for k in ks]; rnd.shuffle(vs); q.update(zip(ks, vs))
        best = max(best, sum(any(same(v, x) for x in look(q, s)) for s, v in pairs))
    print(f'456 c. 281r: {len(pairs)} signs, {agree} agree, {sum(against.values())} against {dict(against)}, '
          f'{sum(none.values())} not in the key {dict(none)}; best of 1,000 shuffled keys {best}')


def test_bare():
    """Planned test 2 (frozen/PROTOCOL.md): letter 4-grams of the bare pages against 1,000 shuffles of the letter values. The model is
    made from the period clear texts in slips/ only (small: about 3,000 letters), add-0.1 smoothing."""
    txt = ''
    for f in sorted((H.parent / 'slips').glob('*.txt')):
        txt += re.sub('[^a-z]', '', f.read_text(encoding='utf-8').lower().replace('v', 'u'))
    for n in (4, 3):
        big, small = (Counter(txt[i:i + m] for i in range(len(txt) - m + 1)) for m in (n, n - 1))
        for page in PAGES:
            seq = [x for _, ss in lines(page) for x in ss if x[1] != 'null']

            def score(key):
                t = ''.join(key[x[:2]][0] if x[:2] in key and key[x[:2]][1] == 'letter' and not x[3] else ' ' for x in seq)
                g = [r[i:i + n] for r in t.split() for i in range(len(r) - n + 1)]
                return sum(math.log((big[x] + .1) / (small[x[:-1]] + 2.6)) for x in g) / len(g)
            rnd, ks, sh = random.Random(1), [k for k in KEY if KEY[k][1] == 'letter'], []
            for _ in range(1000):
                vs = [KEY[k] for k in ks]; rnd.shuffle(vs); sh.append(score({**KEY, **dict(zip(ks, vs))}))
            print(f'{page}: letter {n}-grams {score(KEY):.3f}; 1,000 shuffled keys: mean {sum(sh) / 1000:.3f}, best {max(sh):.3f}')


def main():
    ok = True
    for page in PAGES:
        for f, t in ((H / f'decryption_{page}.txt', decode(page)), (H / f'words_{page}.tsv', table(page))):
            if '--write' in sys.argv:
                f.write_text(t, encoding='utf-8')
            s = f.read_text(encoding='utf-8') == t
            ok &= s
            print('SAME     ' if s else 'DIFFERENT', f.name)
    counts()
    test_281r()
    test_bare()
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
