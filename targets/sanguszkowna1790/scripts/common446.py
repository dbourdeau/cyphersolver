"""Shared code for catalogue 446 tests: ciphertext loading, Polish corpus, n-gram model, word list.
All paths relative to targets/sanguszkowna1790."""
import os, re, sys, json, math, glob, unicodedata
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)                      # targets/sanguszkowna1790
REPO = os.path.dirname(os.path.dirname(BASE))
sys.path.insert(0, HERE)
from parse_tr import parse

SETTLED = os.path.join(BASE, 'transcription', 'transcription_settled_v1.txt')
SETTLED_V2 = os.path.join(BASE, 'transcription', 'transcription_settled_v2.txt')
# Wolne Lektury plain texts (Polish, Baroque and Enlightenment): fetch with scripts/fetch_corpus.py (git-ignored)
CORPUS_DIR = os.environ.get('CORPUS446', os.path.join(BASE, 'work', 'corpus'))
CACHE = os.path.join(BASE, 'work', 'cache')
MARKS = {'[n5]', '[^]'}

def first_choice(t):
    if t.startswith('{'):
        return t[1:-1].split('/')[0]
    return t

def load_cipher(path=SETTLED, pages=None):
    path = path or SETTLED
    """Return list of (line_id, [sign,...]) words; settled first choices, marks dropped, doubtful clear/cipher word dropped."""
    raw = open(path, encoding='utf-8').read()
    raw = raw.replace('{<się>/s.U}', '').replace('{<się>/W}', '')
    tmp = os.path.join(CACHE, '_tmp_tr.txt'); os.makedirs(CACHE, exist_ok=True)
    open(tmp, 'w', encoding='utf-8').write(raw)
    d = parse(tmp)
    out = []
    for lid, words in d.items():
        if pages and not any(lid.startswith(p) for p in pages): continue
        for w in words:
            w2 = [first_choice(t) for t in w if first_choice(t) not in MARKS and t not in MARKS]
            if w2: out.append((lid, w2))
    return out

PL_MAP = str.maketrans('ąćęłńóśźżĄĆĘŁŃÓŚŹŻ', 'acelnoszzACELNOSZZ')
V = 'aąeęioóuy'
def respell18(t):
    t = re.sub(rf'\bj(?=[{V}])', 'i', t)
    t = re.sub(rf'(?<=[{V}])j(?=[{V}])', 'i', t)
    return t.replace('j', 'y')

def norm_pl(t):
    t = t.lower()
    t = respell18(t)
    t = t.translate(PL_MAP)
    t = unicodedata.normalize('NFKD', t)
    t = ''.join(c for c in t if 'a' <= c <= 'z' or c.isspace())
    return re.sub(r'\s+', ' ', t)

def corpus_text():
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, 'pl_corpus_norm.txt')
    if not os.path.exists(f):
        parts = []
        for p in sorted(glob.glob(os.path.join(CORPUS_DIR, '*.txt'))):
            raw = open(p, encoding='utf-8', errors='ignore').read()
            raw = '\n'.join(l for l in raw.split('\n') if not re.search(r'(?i)wolne ?lektur|http|isbn|fundacj|licencj|creative commons|opracowan|przypis', l))
            parts.append(norm_pl(raw))
        open(f, 'w').write(' '.join(parts))
    return open(f).read()

class NGram:
    def __init__(self, text, n=4, alpha='abcdefghijklmnopqrstuvwxyz '):
        self.n = n; self.alpha = alpha; self.idx = {c: i for i, c in enumerate(alpha)}
        c = Counter(text[i:i+n] for i in range(len(text)-n+1))
        c1 = Counter(text[i:i+n-1] for i in range(len(text)-n+2))
        self.lp = {}
        A = len(alpha)
        self.c = c; self.c1 = c1; self.A = A
    def logp(self, g):
        num = self.c.get(g, 0) + 0.01
        den = self.c1.get(g[:-1], 0) + 0.01 * self.A
        return math.log(num/den)
    def score(self, s):
        s = ' ' + s + ' '
        return sum(self.logp(s[i:i+self.n]) for i in range(len(s)-self.n+1))

def wordlist(min_count=2):
    words = Counter(corpus_text().split())
    return {w for w, k in words.items() if k >= min_count}

def load_words_v2(path=None):
    """Post-test loader for v2: words joined only across a line end written '=' (true hyphen); '-' and '_' are dashes.
    Returns list of (line_id, [sign...]) with all {A/B} alternatives kept as written (first choice used)."""
    path = path or SETTLED_V2
    raw = open(path, encoding='utf-8').read().replace('{<się>/W}', '')
    lines = [l for l in raw.split('\n') if l and not l.startswith('#')]
    ends = {}
    for l in lines:
        lid, body = l.split(':', 1)
        b = re.sub(r'<[^>]*>', ' ', body).strip()
        ends[lid.replace(' ', '')] = b.endswith('=')
    words = load_cipher(path=path)
    out = []; prev = None
    for lid, w in words:
        if out and prev != lid and ends.get(prev) and lid[:3] == prev[:3]:
            out[-1] = (out[-1][0], out[-1][1] + w)
        else:
            out.append((lid, w))
        prev = lid
    return out

def load_joined(pages=None):
    """Like load_cipher, but a word at a line end written '-' or '=' is joined to the first word of the next line."""
    raw = open(SETTLED, encoding='utf-8').read().replace('{<się>/s.U}', '')
    lines = [l for l in raw.split('\n') if l and not l.startswith('#')]
    ends = {}
    for l in lines:
        lid, body = l.split(':', 1)
        b = re.sub(r'<[^>]*>', ' ', body).strip()
        ends[lid.replace(' ', '')] = b.endswith('-') or b.endswith('=')
    words = load_cipher(pages=pages)
    out = []; prev_lid = None
    for lid, w in words:
        if out and prev_lid != lid and ends.get(prev_lid) and lid[:3] == prev_lid[:3]:
            out[-1] = (out[-1][0], out[-1][1] + w)
        else:
            out.append((lid, w))
        prev_lid = lid
    return out
