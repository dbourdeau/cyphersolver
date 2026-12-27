"""A2 test for the Berkenrode keys. Rules: PROTOCOL_A2_test.md (read that first; this file implements it).

  python3 code/a2_test.py decode KEY CIPHER OUT          -> writes a decode (one line per group)
  python3 code/a2_test.py compare KEY CIPHER CLEAR [FIRST_BLIND]  -> prints the scores and the controls

KEY    : tsv with header, columns group, value[, source]
CIPHER : transcription, '#' lines are comments, groups separated by spaces; trailing '-' (dash) and '?' are dropped
CLEAR  : plain text of the clear copy; lines starting with '#' are ignored
FIRST_BLIND : index (0-based) of the first group counted in the blind score; default 30
"""
import re, sys, random, os

# ---------- reading files ----------
def read_key(p):
    K = {}
    for l in open(p, encoding='utf8').read().splitlines()[1:]:
        if not l.strip(): continue
        f = l.split('\t'); K[f[0].strip()] = f[1].strip()
    return K

def read_cipher(p):
    return [t.rstrip('?').rstrip('-').rstrip('?') for l in open(p, encoding='utf8') if not l.startswith('#') for t in l.split()]

def read_clear(p):
    return ' '.join(l for l in open(p, encoding='utf8').read().splitlines() if not l.startswith('#'))

# ---------- normalising spelling (rule 3) ----------
def norm(w):
    w = w.lower().replace('ij', 'y').replace('ÿ', 'y')
    w = re.sub('[^a-z0-9]', '', w)
    if w.isdigit(): return w
    w = w.replace('ae', 'a').replace('ph', 'f').replace('th', 't').replace('ck', 'k')
    w = w.replace('c', 'k').replace('f', 'v').replace('s', 'z')
    w = re.sub(r'(.)\1+', r'\1', w)          # any doubled letter -> single
    w = re.sub(r'dt$', 't', w); w = re.sub(r'd$', 't', w)
    return w

NUM = {'twee':2,'drie':3,'vier':4,'vyf':5,'zez':6,'zeven':7,'acht':8,'achtt':8,'negen':9,'tien':10,'elv':11,'twalv':12,
       'dertien':13,'veertien':14,'vertien':14,'vyftien':15,'zeztien':16,'zeventien':17,'achtien':18,'negentien':19,
       'twintig':20,'dertig':30,'veertig':40,'vertig':40,'vyftig':50,'zeztig':60,'zeventig':70,'tachtig':80,'negentig':90,
       'honert':100,'duizent':1000}
def figure_parts(n):
    n = int(n)
    if n <= 20 or n % 10 == 0: return {n}
    if n < 100: return {n, n % 10, n - n % 10}
    return {n}

# ---------- key values (rule 2) ----------
AFFIX = {'ge', 'be', 'ont', 'lyk', 'kon', 'on', 'om'}
def alternatives(v):
    """'(zijne) majesteit' -> ['majesteit','zijne majesteit']; 'heb/hebbe' -> both; '?' removed"""
    out = []
    for a in v.replace('?', '').split('/'):
        a = a.strip()
        if not a: continue
        if '(' in a:
            out.append(re.sub(r'\s*\([^)]*\)\s*', ' ', a).strip())
            out.append(re.sub(r'[()]', '', a).strip())
        else: out.append(a)
    res = []
    for a in out:
        ws = [norm(x) for x in a.replace('-', ' ').split() if norm(x)]
        if ws and ws not in res: res.append(ws)
    return res

def tested(group, K):
    """rule 2: a group is tested if the key gives it a value with a word of 2+ letters that is not an affix,
    and it is not an s-group (first figure struck) and not an unmarked group 1-240 absent from the key."""
    if group not in K or group.startswith('s'): return False
    alts = alternatives(K[group])
    return any(max(len(w) for w in a) >= 2 and not (len(a) == 1 and a[0] in AFFIX) for a in alts)

# ---------- matching (rule 4) ----------
def stem(p):
    for e in ('en', 'n', 'e', 't'):
        if p.endswith(e) and len(p) - len(e) >= 3: return p[:-len(e)]
    return p

def word_match(p, w):
    """p = normalised key word, w = normalised clear word"""
    if not p or not w: return False
    if p == w: return True
    if w.isdigit():
        return p in NUM and NUM[p] in figure_parts(w)
    if len(p) < 4: return False                     # short words: exact only
    s = stem(p)
    if w.startswith(s) or w.startswith('ge' + s): return True
    return len(p) >= 4 and p in w                    # e.g. gelyk in inzgelyk

def value_spans(alts, C):
    """all (j, length) such that the value matches clear tokens C[j:j+length]"""
    out = set()
    W = len(C)
    for a in alts:
        k = len(a)
        for j in range(W):
            if j + k <= W and all(word_match(a[t], C[j + t]) for t in range(k)): out.add((j, k))
            # value written as one word, clear as two words, or the reverse
            if k == 1 and j + 2 <= W and a[0] == C[j] + C[j + 1]: out.add((j, 2))
            if k == 2 and (a[0] + a[1]) == C[j]: out.add((j, 1))
    return out

# ---------- order-preserving alignment (rule 5) ----------
def align(items, W):
    """items: list of (cipher_index, spans) in cipher order. Longest order-preserving matching.
    Returns number matched and the matched cipher indices."""
    row = [0] * (W + 1)                 # row[j] = best score using clear tokens [0, j)
    for ci, spans in items:
        new = row[:]                    # not matching this group
        for (j, k) in spans:
            if row[j] + 1 > new[j + k]: new[j + k] = row[j] + 1
        for j in range(1, W + 1):       # carry forward
            if new[j - 1] > new[j]: new[j] = new[j - 1]
        row = new
    return row[W]

def align_path(items, W):
    """same as align but also returns which cipher indices were matched (for the report)"""
    G = len(items)
    S = [[0] * (W + 1) for _ in range(G + 1)]
    sp = [dict() for _ in range(G)]
    for i, (ci, spans) in enumerate(items):
        for (j, k) in spans: sp[i].setdefault(j, []).append(k)
    for i in range(G - 1, -1, -1):
        for j in range(W, -1, -1):
            b = S[i + 1][j]
            if j < W and S[i][j + 1] > b: b = S[i][j + 1]
            for k in sp[i].get(j, []):
                if S[i + 1][j + k] + 1 > b: b = S[i + 1][j + k] + 1
            S[i][j] = b
    i = j = 0; hits = []
    while i < G and j <= W:
        if S[i][j] == S[i + 1][j]: i += 1; continue
        if j < W and S[i][j] == S[i][j + 1]: j += 1; continue
        for k in sp[i].get(j, []):
            if S[i + 1][j + k] + 1 == S[i][j]:
                hits.append((items[i][0], j, k)); i += 1; j += k; break
        else: break
    return S[0][0], hits

# ---------- commands ----------
def decode(Kp, Cp, out):
    K = read_key(Kp); g = read_cipher(Cp)
    with open(out, 'w', encoding='utf8') as f:
        f.write(f'# decode of {os.path.basename(Cp)} with {os.path.basename(Kp)}; T = tested group (rule 2); . = not in key\n')
        for i, x in enumerate(g):
            f.write(f"{i}\t{x}\t{K.get(x, '.')}\t{'T' if tested(x, K) else ''}\n")
    n = sum(1 for x in g if tested(x, K)); print(out, 'groups', len(g), 'in key', sum(x in K for x in g), 'tested', n)

def compare(Kp, Cp, Lp, first_blind=30, n_controls=1000, seed=17560808, quiet=False):
    K = read_key(Kp); g = read_cipher(Cp)
    C = [norm(w) for w in read_clear(Lp).split()]; C = [w for w in C if w]; W = len(C)
    idx = [(i, x) for i, x in enumerate(g) if tested(x, K)]
    types = sorted({x for _, x in idx})
    cache = {}
    def spans_of(v):
        if v not in cache: cache[v] = value_spans(alternatives(v), C)
        return cache[v]
    def score(V, part, content_only=False):
        items = [(i, spans_of(V[x])) for i, x in idx if part(i) and (not content_only or max(len(w) for a in alternatives(V[x]) for w in a) >= 4)]
        return align(items, W), len(items)
    parts = {'blind (groups %d to end)' % first_blind: lambda i: i >= first_blind,
             'opening (groups 0 to %d, not blind)' % (first_blind - 1): lambda i: i < first_blind,
             'whole letter': lambda i: True}
    rnd = random.Random(seed)
    shuffles = []
    for _ in range(n_controls):
        v = [K[x] for x in types]; rnd.shuffle(v); shuffles.append(dict(zip(types, v)))
    res = {}
    for name, part in parts.items():
        for content in (False, True):
            s, n = score(K, part, content)
            cs = sorted(score(D, part, content)[0] for D in shuffles)
            label = name + (' , content words only (values of 4+ letters)' if content else '')
            pct = 100 * s / n if n else 0
            res[label] = (s, n, pct, cs[-1], sum(cs) / len(cs))
            if not quiet:
                print(f'{label}: tested {n}, matched {s} = {pct:.1f}%; controls mean {100*sum(cs)/len(cs)/max(n,1):.1f}%, max {100*cs[-1]/max(n,1):.1f}%; ' +
                      ('PASS' if n and s / n >= 0.60 and s > cs[-1] else 'FAIL') + ' by the mark (60% and above every control)')
    if not quiet:
        items = [(i, spans_of(K[x])) for i, x in idx]
        s, hits = align_path(items, W)
        hit = {ci: (j, k) for ci, j, k in hits}
        clear_raw = [w for w in read_clear(Lp).split() if norm(w)]
        print('\nper group (index, group, key value, matched clear words or MISS):')
        for i, x in idx:
            print(i, x, K[x], ' '.join(clear_raw[hit[i][0]:hit[i][0] + hit[i][1]]) if i in hit else 'MISS', sep='\t')
    return res

if __name__ == '__main__':
    if sys.argv[1] == 'decode': decode(*sys.argv[2:5])
    elif sys.argv[1] == 'compare':
        compare(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 30)
