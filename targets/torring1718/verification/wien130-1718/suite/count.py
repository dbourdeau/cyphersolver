"""Checks and counts the enciphered words of the other pages of Wien 130 (outside views 104-132). Run: python count.py. Same rules as ../count.py.

words.txt            the word division, by hand
copies/final.txt     the settled copy (mkfinal.py); the numbers of words.txt must be exactly its numbers, in the same order
../cle-1718-AB.tsv   the frozen key; persons.tsv = persons proved in this part, added to names.tsv; ~# a person whose number is in doubt
the table in The Hague (number + 27) and ../../../torring1721/key.tsv grade A (number + 27)
../../contributor_beling/names.tsv   persons; only those with a gloss or a clear document count as read
A word is sure when some choice of these values spells it (accents left out, u = v, i = j = y) and nobody marked it ! or ~.
Writes ../../decryption/<text>.txt and count.txt."""
import re, pathlib, collections, unicodedata, itertools
H = pathlib.Path(__file__).resolve().parent; D = H.parents[2]
def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', s.replace('v', 'u').replace('j', 'i').replace('y', 'i'))
def forms(v):
    """'don-ne' -> don, donne; 'ar | armer' -> ar, armer"""
    out = set()
    for a in v.split('|'):
        p = a.strip().split('-')
        for i in range(1, len(p) + 1): out.add(norm(''.join(p[:i])))
    return out - {''}
def rows(f): return [l.split('\t') for l in f.read_text(encoding='utf-8').splitlines()[1:]]
G = {int(p[0]): p[1] for p in rows(H.parent / 'cle-1718-AB.tsv')}
C = {int(p[0]): p[1] for p in rows(D / 'key.tsv') if p[0].isdigit() and p[2][:1] == 'C'}
T = collections.defaultdict(list)
for p in rows(D.parent / 'dalonne1712keys/tables/scan094.tsv'): T[int(re.sub(r'\D', '', p[0])) - 27] += [v.strip() for v in p[1].split(' | ')]
B = {int(p[0]) - 27: p[1] for p in rows(D.parent / 'torring1721/key.tsv') if p[0].isdigit() and p[2][:1] == 'A'}
N = {int(p[0]): p[1:3] for f in (D / 'contributor_beling/names.tsv', H / 'persons.tsv') for p in rows(f)}
def spells(ns, word, keys):
    c = []
    for n in ns:
        s = set()
        for k in keys:
            v = k.get(n)
            for x in ([v] if isinstance(v, str) else v or []): s |= forms(x)
        if not s: return False
        c.append(s)
    return any(''.join(x) == norm(word) for x in itertools.product(*c))
def classify(nums, word):
    if word == '~#': return 'probable', N[int(nums)][0]
    if word[0] == '#':
        who, basis = N.get(int(nums) if nums.isdigit() else 0, ('not known', 'none'))
        return 'name, ' + (basis if basis in ('gloss', 'document', 'context') else 'none'), who
    m = word[0] if word[0] in '!~' else ''; word = word.strip('!~')
    ns = [None if '?' in x else int(x) for x in nums.split('.')]
    val = ' + '.join('?' if n is None else f"{G.get(n, '-')} / {' or '.join(T[n]) or '-'}" + (f" / {B[n]}" if n in B and n not in G else '') for n in ns)
    k = 'sure, glossed key' if spells(ns, word, [G]) else 'sure, with the table' if spells(ns, word, [G, T, B]) else 'open'
    if m == '!': k = 'restored'
    if m == '~': k = 'probable'
    return k, f'{word} : {val}'
# numbers of the settled copy, by page
page = collections.defaultdict(list)
for l in (H / 'copies/final.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'(\d+[LR])\.\d+: (.*)', l)
    if m: page[m[1]] += re.findall(r'[\d?]{2,3}', re.sub(r'\{[^}]*\}+', ' ', re.sub(r'\[barre:[^\]]*\]', ' ', m[2])))
text, res, seq = None, collections.OrderedDict(), collections.defaultdict(list)
for l in (H / 'words.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('## '): text, *pp = l[3:].split(); res[text] = (pp, []); continue
    if l[0] == '#': continue
    p, *ws = l.split()
    for w in ws:
        g, word = w.split('=', 1); seq[text] += g.split('.'); res[text][1].append((p, g, word) + classify(g, word))
out = []; tot = collections.Counter()
def line(name, c, n):
    s = c['sure, glossed key'] + c['sure, with the table']; per = sum(v for k, v in c.items() if k.startswith('name')); a = c['name, gloss'] + c['name, document']; w = sum(c.values())
    return (f"{name}: {n} numbers, {w} enciphered words with {per} numbers for persons; sure {s + a} of {w} ({(s+a)/w:.3f}); probable {c['probable']}, restored {c['restored']}, "
            f"not read {c['open'] + per - a} (persons {per - a}). Without the persons: {s} of {w-per}" + (f" ({s/(w-per):.3f})" if w > per else '') + f", {c['sure, glossed key']} with the glossed key alone.")
for t, (pp, ws) in res.items():
    want = [x for p in pp for x in page[p]]
    assert want == seq[t], (t, [(i, a, b) for i, (a, b) in enumerate(zip(want, seq[t])) if a != b][:3], len(want), len(seq[t]))
    c = collections.Counter(w[3] for w in ws); tot += c; r = line(t, c, len(want)); out.append(r)
    (D / 'decryption' / (t + '.txt')).write_text('# numbers : word as spelled by the numbers : value in ../key.tsv, grades A and B / in ../../dalonne1712keys/tables/scan094.tsv (number + 27) / in ../../torring1721/key.tsv grade A (number + 27) : class\n# written by ../verification/wien130-1718/suite/count.py, nothing corrected\n'
        + ''.join(f'{a} {g} : {v} : {k}\n' for a, g, w, k, v in ws) + '# ' + r + '\n', encoding='utf-8')
used = {p for pp, _ in res.values() for p in pp}; assert all(not v or k in used for k, v in page.items())
out.append(line('All', tot, sum(map(len, seq.values()))))
(H / 'count.txt').write_text('\n'.join(out) + '\n', encoding='utf-8'); print('\n'.join(out))
print([w[1:4] for _, ws in res.values() for w in ws if w[3] in ('open', 'probable', 'restored')])
