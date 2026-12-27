"""Score the No 17 test (PROTOCOL.md). Written and committed before any scan of No 17 was opened for the test.

python3 score.py              No 17: reads key-stage2.tsv, no17-cipher.txt and no17-decipher.txt in this folder,
                              writes result.json and groups.tsv here.
python3 score.py --letter 27  the same measures on ../no27-cipher.txt and ../no27-decipher.txt, printed only
                              (a check of the script on a letter we already hold; not part of the test).
Standard library only. Text is compared after the normalisation of compare_vienna.py (PR #4013): letters only,
j and y as i, v as u, ii as i.

Measure 1, chain: decode each group with the key; find the longest chain of decoded values that occur in the
decipherment in the same order, without overlapping; count its letters and groups. Control: the same count with the
decoded values shuffled among the groups that have one. Counted for each set of values in SETS, for values of any
length and of three letters or more.

Measure 2, fits between anchors, one source at a time (ours, both, v4): the anchors are the chain of the values from
the other two sources. A group of the source judged fits if its value occurs in the decipherment between the anchors
on either side of it. Control: the same count with that source's values shuffled among its groups. For the codes
where our value replaced v4's, v4's value is judged the same way, at the same places.

Each control uses SHUFFLES shuffles from one random generator seeded with SEED, in the order the measures run.
"""
import bisect, json, pathlib, random, re, sys, unicodedata

D = pathlib.Path(__file__).resolve().parent
SHUFFLES, SEED = 1000, 1809
MIN_LETTERS = (1, 3)
SOURCES = ('ours', 'both', 'v4')
SETS = {    # name: (column of key-stage2.tsv holding the value, sources used; None = every row with that column)
    'all': ('value', set(SOURCES)),          # the key as fixed
    'ours alone': ('value', {'ours'}),       # values v4 does not give, or where ours was preferred to v4's
    'both': ('value', {'both'}),             # values the two keys give independently
    'v4 alone': ('value', {'v4'}),           # values of v4 that we did not find
    'v4 as published': ('v4_value', None),   # table v4 by itself, none of our values
}
COLS = ['code', 'value', 'source', 'v4_code', 'v4_value', 'v4_status', 'our_value', 'our_class', 'note']


def norm(s):   # the rule of compare_vienna.py (PR #4013)
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z').replace('j', 'i').replace('v', 'u').replace('y', 'i')
    return s.replace('ii', 'i')


def load_key():
    key = {}
    for line in open(D / 'key-stage2.tsv', encoding='utf-8'):
        if line.startswith('#') or line.startswith('code\t') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        key[p[0]] = dict(zip(COLS, p))
    return key


def load_groups(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        t = line.split()
        out += [(t[0], g) for g in t[1:]]
    return out


def load_text(path):
    return norm(''.join(line for line in open(path, encoding='utf-8') if not line.startswith('#')))


def key_rows(groups, key):   # the key row of each group; None for a group typed with a doubt or with no known code
    return [key.get(g) if re.fullmatch(r'\d+[#+:ov~]', g) else None for _, g in groups]


def values(rows, column='value', sources=None):
    return [(norm(r[column]) or None) if r and (sources is None or r['source'] in sources) else None for r in rows]


class Chain:
    """Longest in-order, non-overlapping chain of values found in the text, by letters, then by groups."""

    def __init__(self, text):
        self.text, self.occ = text, {}

    def starts(self, v):
        if v not in self.occ:
            s, i = [], self.text.find(v)
            while i >= 0:
                s.append(i)
                i = self.text.find(v, i + 1)
            self.occ[v] = s
        return self.occ[v]

    def run(self, vals, minlen=1):
        # a step function over text positions: best[k] holds from pos[k] to pos[k+1]-1; score = letters * 4096 + groups
        pos, best, ptr = [0], [0], [None]
        for gi, v in enumerate(vals):
            if not v or len(v) < minlen:
                continue
            cand = []
            for s in self.starts(v):
                k = bisect.bisect_right(pos, s) - 1
                cand.append((s + len(v), best[k] + len(v) * 4096 + 1, (gi, s, ptr[k])))
            for e, c, p in cand:
                k = bisect.bisect_right(pos, e) - 1
                if c <= best[k]:
                    continue
                if pos[k] == e:
                    best[k], ptr[k] = c, p
                    j = k + 1
                else:
                    pos.insert(k + 1, e)
                    best.insert(k + 1, c)
                    ptr.insert(k + 1, p)
                    j = k + 2
                m = j
                while m < len(pos) and best[m] <= c:
                    m += 1
                del pos[j:m], best[j:m], ptr[j:m]
        c, p, hits = best[-1], ptr[-1], {}
        while p:
            gi, s, p = p
            hits[gi] = s
        return c // 4096, c % 4096, hits


def shuffled(vals, idx, rng):
    pool = [vals[i] for i in idx]
    rng.shuffle(pool)
    vs = list(vals)
    for i, v in zip(idx, pool):
        vs[i] = v
    return vs


def control(observed, counts):
    return dict(shuffle_mean=round(sum(counts) / len(counts), 1), shuffle_max=max(counts),
                shuffles_at_or_above=sum(x >= observed for x in counts))


def chain_measure(chain, vals, minlen, rng):
    idx = [i for i, v in enumerate(vals) if v and len(v) >= minlen]
    letters, groups, hits = chain.run(vals, minlen)
    sh = [chain.run(shuffled(vals, idx, rng), minlen)[0] for _ in range(SHUFFLES)]
    return dict(groups_with_value=len(idx), letters_of_those=sum(len(vals[i]) for i in idx), letters_in_order=letters,
                groups_in_order=groups, **control(letters, sh)), hits


def fits_measure(chain, rows, source, rng):
    text = chain.text
    _, _, hits = chain.run(values(rows, 'value', set(SOURCES) - {source}))
    anchors = sorted(hits.items())
    aidx = [i for i, _ in anchors]
    aspan = [(s, s + len(norm(rows[i]['value']))) for i, s in anchors]

    def fits(v, i):
        k = bisect.bisect_left(aidx, i)
        return v in text[aspan[k - 1][1] if k else 0: aspan[k][0] if k < len(aidx) else len(text)]

    idx = [i for i, r in enumerate(rows) if r and r['source'] == source and norm(r['value'])]
    vals = values(rows, 'value', {source})
    flags = {i: fits(vals[i], i) for i in idx}
    obs = sum(flags.values())
    sh = []
    for _ in range(SHUFFLES):
        vs = shuffled(vals, idx, rng)
        sh.append(sum(fits(vs[i], i) for i in idx))
    out = dict(groups=len(idx), anchors=len(aidx), fit=obs, **control(obs, sh))
    v4flags = {}
    if source == 'ours':   # where our value replaced v4's: v4's value at the same places, against the same anchors
        rep = [i for i in idx if rows[i]['v4_value']]
        v4flags = {i: fits(norm(rows[i]['v4_value']), i) for i in rep}
        out['replaced'] = dict(places=len(rep), ours_fits=sum(flags[i] for i in rep), v4_fits=sum(v4flags.values()),
                               ours_only=sum(flags[i] and not v4flags[i] for i in rep),
                               v4_only=sum(v4flags[i] and not flags[i] for i in rep))
    return out, flags, v4flags


def main():
    key = load_key()
    letter = sys.argv[sys.argv.index('--letter') + 1] if '--letter' in sys.argv else None
    cipher = D.parent / f'no{letter}-cipher.txt' if letter else D / 'no17-cipher.txt'
    decipher = D.parent / f'no{letter}-decipher.txt' if letter else D / 'no17-decipher.txt'
    groups, text = load_groups(cipher), load_text(decipher)
    rows, chain, rng = key_rows(groups, key), Chain(text), random.Random(SEED)
    res = dict(letter=letter or '17', groups=len(groups), letters_of_decipherment=len(text), shuffles=SHUFFLES, seed=SEED,
               chain={}, fits_between_anchors={})
    hits_all = {}
    for name, (column, sources) in SETS.items():
        vals = values(rows, column, sources)
        for minlen in MIN_LETTERS:
            r, hits = chain_measure(chain, vals, minlen, rng)
            res['chain'][f'{name}, {minlen}+ letters'] = r
            if name == 'all' and minlen == 1:
                hits_all = hits
    flags, v4flags = {}, {}
    for source in SOURCES:
        r, f, v = fits_measure(chain, rows, source, rng)
        res['fits_between_anchors'][source] = r
        flags.update(f)
        v4flags.update(v)
    print(json.dumps(res, indent=1))
    if letter:
        return
    (D / 'result.json').write_text(json.dumps(res, indent=1) + '\n', encoding='utf-8')
    vals = values(rows)
    with open(D / 'groups.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('# One row per group of No 17, decoded with key-stage2.tsv; written by score.py. in_chain: part of the longest\n'
                '# in-order chain for the set "all", values of any length. fits: fits between the anchors of the other two sources\n'
                '# (score.py, measure 2). v4_value and v4_fits: for codes where our value replaced v4\'s. there: the decipherment\n'
                '# around the value where the chain placed it (normalised text).\n')
        f.write('n\tline\tgroup\tvalue\tsource\tv4_status\tour_class\tin_chain\tfits\tv4_value\tv4_fits\tthere\n')
        for i, ((lab, g), v) in enumerate(zip(groups, vals)):
            r = rows[i] if v else None
            s = hits_all.get(i)
            there = '' if s is None else text[max(0, s - 8):s] + '[' + v + ']' + text[s + len(v):s + len(v) + 8]
            f.write('\t'.join([str(i + 1), lab, g, r['value'] if r else '', r['source'] if r else '',
                               r['v4_status'] if r else '', r['our_class'] if r else '',
                               '' if not r else '1' if s is not None else '0',
                               '' if i not in flags else str(int(flags[i])),
                               r['v4_value'] if i in v4flags else '', '' if i not in v4flags else str(int(v4flags[i])),
                               there]) + '\n')


if __name__ == '__main__':
    main()
