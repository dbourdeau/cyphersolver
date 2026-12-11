import csv, re, collections, unicodedata
UNIFY = {'a113': {'b': 'sixloop', 'd': 'dcurl', '6': 'b', '0': 'oo', 'p': 'pbar', 'koppa': 'venus', '[b/8]': 'sixloop', '[6/b]': 'b'},
         'a114': {'b': 'sixloop', 'd': 'dcurl', '6': 'b', '0': 'oo', 'p': 'pbar', 'koppa': 'venus', '[6/b]': 'b'},
         'a116': {'6': 'sixloop'}, 'a117': {'6': 'sixloop'}, 'a118': {}, 'a112': {'6': 'sixloop'}}
SEP = {'|', ',', '-', '=', 'eq'}
def norm_tok(p, t):
    t = UNIFY.get(p, {}).get(t, t)
    m = re.match(r'^\[([^/\]]+)/', t)
    if m: t = m.group(1)
    return t
def is_num(t): return bool(re.match(r'^[~:]*\d+$', t)) and len(re.sub(r'\D', '', t)) >= 2
def norm_word(w):
    if w.startswith('x:') or w == '?': return ''
    w = w.replace('(?)', '').replace('[', '').replace(']', '')
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if c.isalpha() and ord(c) < 128)
    return w.replace('j', 'i').replace('v', 'u')
def load(D, PAGES):
    rows = []  # (page, rowid, tokens[(tok,x)], letters[(ch,x,wordidx)], words)
    for p in PAGES:
        C = collections.defaultdict(list)
        for r in csv.DictReader(open(f'{D}/transcription/{p}.tsv'), delimiter='\t'):
            C[int(r['rangee'])].append(r)
        G = [r for r in csv.DictReader(open(f'{D}/gloss/{p}.tsv'), delimiter='\t') if r['type'] == 'glose']
        rowy = {k: sum(float(t['y_centre']) for t in v) / len(v) for k, v in C.items()}
        assign = collections.defaultdict(list)
        for g in G:
            y = float(g['y_centre']); cand = [(rowy[k] - y, k) for k in rowy if 5 < rowy[k] - y < 95]
            if cand: assign[min(cand)[1]].append(g)
        for k in sorted(C):
            toks = [(norm_tok(p, t['jeton']), float(t['x_centre'])) for t in C[k] if not t['jeton'].startswith('«')]
            toks = [t for t in toks if t[0] not in SEP and t[0] != '?']
            gw = sorted(assign.get(k, []), key=lambda g: float(g['x_debut']))
            letters = []; words = []
            for wi, g in enumerate(gw):
                w = norm_word(g['mot'])
                if not w: continue
                x0, x1 = float(g['x_debut']), float(g['x_fin'])
                for i, ch in enumerate(w):
                    letters.append((ch, x0 + (x1 - x0) * (i + .5) / len(w), len(words)))
                words.append((w, x0, x1))
            if toks and letters: rows.append((p, k, toks, letters, words))
    return rows
