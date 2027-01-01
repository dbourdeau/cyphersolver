"""Checks on Tom di Mino, "Ya Diktu" v2.7 (Dec 2026). Usage:
python -X utf8 -I preprint_checks.py <kaphtor clone> <our corpus.json>

1. C-w-y roots in kaphtor's root file (candidates for *301 under the preprint's method).
2. How often a word's consonants match a Semitic root under part of the preprint's spelling freedoms (voicing, emphasis,
   sibilants and r/l merged, gutturals unwritten, common affixes removable), real words against shuffled signs,
   with Linear B as a control. An approximation of the rules in the preprint, not a copy of them.
3. SA-RU in the lexicon.
"""
import json, re, random, collections, unicodedata, sys
K, CORPUS = sys.argv[1], sys.argv[2]
D = K + '/data/'
random.seed(1)
load = lambda p: json.load(open(p, encoding='utf8'))

CLS = {x: c for s, c in [('pbf', 'P'), ('tdṭṯḏ', 'T'), ('kgqḳ', 'K'), ('sšśṣz', 'S'), ('rl', 'R'), ('m', 'M'),
                         ('n', 'N'), ('w', 'W'), ('yj', 'J')] for x in s}
GUT = set('ʾʿʔʕhḥḫġɣ')
SER = dict(P='P', T='T', D='T', K='K', Q='K', S='S', Z='S', R='R', M='M', N='N', W='W', J='J')

full, cwy = set(), collections.defaultdict(list)
roots = load(D + 'semitic-roots/semitic_roots.json')['roots']
for r in roots:
    p = re.split(r'[,;/~]| \d', re.sub(r'\([^)]*\)', '', r['ps']))[0]
    p = unicodedata.normalize('NFC', p).replace('ṣ́', '§').replace('ẓ', '§')
    raw = [c for c in p if c in CLS or c in GUT or c == '§']
    if len(raw) == 3 and raw[1] == 'w' and raw[2] in 'yj':
        cwy[raw[0]].append(r['ps'])
    if 2 <= len(raw) <= 4:
        for alt in ('T', 'S') if '§' in raw else ('',):
            sk = ''.join(alt if c == '§' else CLS[c] for c in raw if c not in GUT)
            if len(sk) >= 2:
                full.add(sk)
print(len(roots), 'roots;', len(full), 'skeletons; C-w-y:', sum(map(len, cwy.values())), 'records,',
      len(cwy), 'first consonants')

def skel(w): return ''.join(SER[s[0]] for s in w if s[0] in SER)
def exact(w): return skel(w) in full
def affixes(w):
    c = {w}
    if len(w) > 2 and w[0] in ('A', 'I', 'U', 'JA', 'TA', 'DA', 'DU', 'SI'): c.add(w[1:])
    for x in list(c):
        if len(x) > 2 and x[-1][0] in 'NTMJ': c.add(x[:-1])
    return any(t in full for x in c for t in (skel(x), re.sub(r'(.)\1', r'\1', skel(x))))
def shuffled(ws):
    pool = [s for w in ws for s in w if s[0] in SER]; random.shuffle(pool); i = iter(pool)
    return [tuple(next(i) if s[0] in SER else s for s in w) for w in ws]
def run(label, W, N=400):
    for nm, f, ws in (('exact, 3 consonants', exact, [w for w in W if len(skel(w)) == 3]),
                      ('affixes, 3+ signs', affixes, [w for w in W if len(w) >= 3])):
        rate = lambda x: sum(map(f, x)) / len(x)
        o = rate(ws); n = [rate(shuffled(ws)) for _ in range(N)]
        print(f'{label} | {nm} | n {len(ws)} real {o:.3f} shuffled {sum(n)/N:.3f} '
              f'p {(1 + sum(x >= o - 1e-12 for x in n)) / (N + 1):.3f}')

A = sorted({tuple(w.split('-')) for r in load(CORPUS) for w in r['transliteratedWords']
            if isinstance(w, str) and re.fullmatch(r'[A-Z₂₃]+(-[A-Z₂₃]+){1,4}', w)})
run('Linear A', A)
t = open(D + 'share-alike/linear-b/linear_b_documents.jsonl', encoding='utf8').read()
B = sorted({tuple(x.upper().split('-')) for x in re.findall(r'\b[a-z]{1,2}[₂₃23]?(?:-[a-z]{1,2}[₂₃23]?){1,4}\b', t)})
B = [w for w in B if all(s[-1] in 'AEIOU₂₃23' for s in w)]
random.shuffle(B); run('Linear B', B[:800])

L = load(D + 'linear-a/lexicon.json'); L = L.get('entries', L) if isinstance(L, dict) else L
for e in (L if isinstance(L, list) else L.values()):
    if isinstance(e, dict) and re.match(r'SA-RU( |$)', e.get('word', '')):
        print(e['word'], '|', e['reading'], '|', e['meaning'], '|', e['attestations'])
