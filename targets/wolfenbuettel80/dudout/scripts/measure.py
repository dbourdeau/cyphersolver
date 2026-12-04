"""Mesure unique HAB 80.4 Aug. 8° — voir prereg/PREREG.md. Usage: python3 -I measure.py <racine dossier> <lexicons dir> [--calib]"""
import sys, gzip, json, random, re, os
ROOT, LEXDIR = sys.argv[1], sys.argv[2]
CALIB = '--calib' in sys.argv
def norm(w): return w.lower().translate(str.maketrans('vjy', 'uii'))
def load_key(p):
    k = {}
    for line in open(p, encoding='utf-8').read().splitlines()[1:]:
        f = line.split('\t')
        if len(f) >= 2 and f[0]: k[f[0]] = f[1]
    return k
# lexique
lex = set()
for l in ('la', 'de'):
    d = json.load(gzip.open(os.path.join(LEXDIR, l + '.json.gz')))
    lex |= {norm(w) for w, c in d.items() if len(w) >= 4 and c >= 3 and w.isalpha()}
alch = {norm(w) for w in open(os.path.join(ROOT, 'scripts/alchimie.txt'), encoding='utf-8').read().split()}
short = {norm(w) for w in open(os.path.join(ROOT, 'scripts/courts.txt'), encoding='utf-8').read().split()}
lex |= {w for w in alch if len(w) >= 4}
shortset = short | {w for w in alch if len(w) <= 3}
dels = set()
for w in lex:
    for i in range(len(w)): dels.add(w[:i] + w[i+1:])
prefixes = set()
for w in lex:
    for i in range(4, len(w) + 1): prefixes.add(w[:i])
def ed1(w):
    # distance d'edition <= 1 (substitution, insertion, suppression), par index de suppressions
    if w in dels: return True            # w = mot du lexique moins une lettre
    for i in range(len(w)):
        d = w[:i] + w[i+1:]
        if d in lex or d in dels: return True   # w a une lettre en trop / substitution (approx.)
    return False
cache = {}
def is_word(w):
    if w in cache: return cache[w]
    r = False
    if len(w) <= 3: r = w in shortset
    else:
        r = w in lex or w in prefixes or (len(w) >= 5 and ed1(w))
        if not r:
            for i in range(3, len(w) - 2):
                a, b = w[:i], w[i:]
                if (a in lex or a in shortset) and (b in lex or b in shortset) and len(a) >= 3 and len(b) >= 3:
                    r = True; break
    cache[w] = r; return r
TOK = re.compile(r'\[([^\]/]+)/[^\]]*\]|\{[^}]*\}|.')
def signs(lab):
    out = []
    for m in TOK.finditer(lab):
        s = m.group(0)
        if s.startswith('['): out.append(m.group(1) if len(m.group(1)) == 1 else '?')
        elif s.startswith('{'): out.append('?')
        else: out.append(s)
    return out
def groups_heldout():
    G = []
    excl = {('074', '1', '1'), ('074', '2', '3'), ('155', '3', '1'), ('155', '4', '5'), ('155', '7', '1')}
    for line in open(os.path.join(ROOT, 'transcription/AVEUGLE-A.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('page'): continue
        f = line.rstrip('\n').split('\t')
        if len(f) < 4: continue
        if (f[0], f[1], f[2]) in excl or f[0] == '074': continue
        lab = f[3]
        if lab.startswith('='): continue
        s = signs(lab)
        known = [x for x in s if x not in '?#']
        if len(s) < 2 or len(known) < 2 or lab.startswith('{') and len(s) == 1: continue
        G.append(s)
    return G
def groups_calib():
    src = open(os.path.join(ROOT, 'scripts/calib_passages.txt'), encoding='utf-8').read().split()
    return [list(g) for g in src]
def score(G, key):
    tot = ok = 0
    for g in G:
        n = len(g); tot += n
        if any(x not in key for x in g): continue
        w = norm(''.join(key[x] for x in g))
        if is_word(w): ok += n
    return ok / tot if tot else 0.0
G = groups_calib() if CALIB else groups_heldout()
print('portion', 'CALIBRATION (passages Bourdeau)' if CALIB else 'RESERVEE', 'groupes', len(G), 'signes', sum(map(len, G)))
for name, kf in (('KA archive 219', 'prereg/CLE-KA-archive-219.tsv'), ('KD Bourdeau', 'prereg/CLE-KD-bourdeau-737f346947.tsv')):
    key = load_key(os.path.join(ROOT, kf))
    s = score(G, key)
    rng = random.Random(3897)
    labs, vals = list(key), list(key.values())
    wit = []
    for _ in range(200):
        v = vals[:]; rng.shuffle(v); wit.append(score(G, dict(zip(labs, v))))
    print(f'{name}: accord={s:.3f} temoins max={max(wit):.3f} moy={sum(wit)/len(wit):.3f}')
