"""python count_words.py [--check]: strict count of the cipher words, letter by letter -> COUNTS.json.
alignment.tsv gives every word with its signs. The script checks that the signs are those of the transcriptions in order, that the words are
those of the readings in order, and that every word without a bracket is exactly what key.tsv gives, from signs that carry no doubt mark.
The one exception: a doubtful sign of no. 350 or 351 that the duplicate copy has clear (column why), checked here.
A word with a bracket is a hole. One name code is one word. Signatures are left out."""
import collections, json, re, sys
import replay
fold = lambda s: re.sub(r'[^a-z]', '', s.lower()).replace('v', 'u').replace('j', 'i')
rows = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
K = {r[0]: r for r in replay.rows()}
DUP = 'doubtful sign, confirmed by '


def confirmed(sg, why):
    """a doubtful sign of no. 350 or 351 counts when the other copy has, at the place named, the same number without a doubt mark
    and every sign of the word gives the same value by the key"""
    if not why.startswith(DUP):
        return False
    doc, line = why[len(DUP):].split()
    for o in rows:
        t = o[2].split()
        if (o[0], o[1]) == (doc, line) and '[' not in o[4] and len(t) == len(sg) and all(
                K[replay.bare(x)][1] == K[replay.bare(y)][1] and (not x.endswith('?') or replay.bare(x) == y) for x, y in zip(sg, t)):
            return True
    return False


OWN = {'350': {'343', '436'}, '351': {'343', '436'}, '352': {'432', '382', '845', '87'}}  # known only from the decipherment of the same letter
C = collections.OrderedDict(); H = {}
for d in replay.DOCS:
    R = [r for r in rows if r[0] == d]
    s = [x for _, _, t in replay.lines([d]) for x in t]; a = [x for r in R for x in r[2].split()]
    assert s == a, ('signs', d)
    t = (replay.HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## View ', 1)[1]
    t = re.sub(r'(?m)^(## View )?\d+$', '', t); t = re.sub(r'\{[^}]*\}', ' ', t)
    assert re.sub(r'[,.;\s]', '', t) == ''.join(r[4] for r in R).replace(' ', ''), ('words', d)
    c = C[d] = dict(cipher_words=0, read=0, holes=0, read_without_values_known_only_from_this_letter=0); H[d] = []
    for _, line, sg, got, w, counted, why in R:
        sg = sg.split()
        if '[' not in w:
            assert confirmed(sg, why) or not any(x.endswith('?') for x in sg if K[replay.bare(x)][1] != '-'), (d, line, w)
            b = [replay.bare(x) for x in sg if K[replay.bare(x)][1] != '-']; v = ''.join(K[x][1] for x in b)
            assert w == v or w in K[b[0]][2].split('|') or fold(w) == v, (d, line, w, v)
        if counted != 'yes': continue
        c['cipher_words'] += 1
        if '[' in w: c['holes'] += 1; H[d].append(f'{line} {w} ({why})')
        else:
            c['read'] += 1
            c['read_without_values_known_only_from_this_letter'] += not (OWN.get(d, set()) & {replay.bare(x) for x in sg})
C['all'] = {f: sum(c[f] for c in C.values()) for f in C['307']}
for c in C.values(): c['share'] = round(c['read'] / c['cipher_words'], 3)
n = collections.Counter(replay.bare(x) for _, _, t in replay.lines() for x in t)
s = json.dumps({'signs': sum(n.values()), 'distinct': len(n), 'letters': C, 'holes': H}, ensure_ascii=False, indent=1) + '\n'; f = replay.HERE / 'COUNTS.json'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8'); print(s)
