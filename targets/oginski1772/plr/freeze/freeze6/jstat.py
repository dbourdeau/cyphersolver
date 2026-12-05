# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# jstat.py v1.2 5Dec2026 (v1.2: uses the decoder module dec.py in DEC_DIR when present, decoding the block as one stream; v1.1: text and lexicon in the lexicon's own 'early' spelling, j->i v->u, as lang/lm.py norm(scheme='early'); v1.0 missed this and could not match je, vous, Votre): the PREREG_H1 s4 control statistic J and its key-shuffle ranks.
# J = share of decoded letters covered by French lexicon words (lang/lexicons/fr.json.gz, words of 2+ letters seen 3+ times)
# in a best segmentation by dynamic programming, over the window's 120 decoded entries.
# Shuffle: the values of valued codes are permuted among valued codes (random.Random(seed).shuffle), the same decoder
# (dec6.py) re-decodes the same consensus groups, and J is recomputed on the first 120 decoded entries. 5,000 shuffles per seed.
# Rank = 1 + number of shuffles with J >= real J (ties count against).
# Run: python -I -B -X utf8 jstat.py KEY.tsv DEC_DIR GROUPS_FILE [seed ...]   (GROUPS_FILE: side TAB line TAB groups, block order)
import sys, gzip, json, random, re, unicodedata
sys.path.insert(0, sys.argv[2])
try:
    from dec import load_key, load_rows, decode_rows
except ImportError:
    from dec6 import load_key, load_rows, decode_tokens
    def decode_rows(rows, K): return [(None, c, v) for s, l, g in rows for c, v in decode_tokens(g, K)]
LEX = 'C:/cb/main/lang/lexicons/fr.json.gz'
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(ch for ch in s if 'a' <= ch <= 'z')
    return s.replace('j', 'i').replace('v', 'u')
W = {norm(w) for w, n in json.load(gzip.open(LEX)).items() if n >= 3 and len(norm(w)) >= 2}
MAXL = max(len(w) for w in W)
def J(text):
    n = len(text)
    if n == 0: return 0.0
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        b = best[i - 1]
        for L in range(2, min(MAXL, i) + 1):
            if text[i - L:i] in W: b = max(b, best[i - L] + L)
        best[i] = b
    return best[n] / n
def window_text(rows, K):
    ents = []
    for _, code, shown in decode_rows(rows, K):
        if shown in ('.', '¶', ','): continue
        ents.append(shown)
    ents = ents[:120]
    return ''.join(norm(re.sub(r'^\[\d+\]$', '', e)) for e in ents)
if __name__ == '__main__':
    K = load_key(sys.argv[1]); rows = load_rows(sys.argv[3]); seeds = [int(x) for x in sys.argv[4:]] or [20261112, 7]
    real = J(window_text(rows, K)); print('real J', round(real, 4))
    codes = sorted(K); vals = [K[c] for c in codes]
    for seed in seeds:
        rng = random.Random(seed); ge = 0
        for _ in range(5000):
            v = vals[:]; rng.shuffle(v)
            if J(window_text(rows, dict(zip(codes, v)))) >= real: ge += 1
        print('seed', seed, 'shuffles 5000', 'J>=real', ge, 'rank', 1 + ge)
