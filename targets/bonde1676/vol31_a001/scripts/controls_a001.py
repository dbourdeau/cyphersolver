# controls_a001.py CORPUS_DIR : the controls of controls/controls_a001.txt, with relative paths.
# (A) 5,000 shuffled keys at seeds 20261112 and 7, as ../despatches/scripts/run_controls.py (character 4-gram, add-0.01,
# Swedish Project Gutenberg corpus of ../despatches/controls/CORPUS.txt, w->v, letters only; tiers ABFPQTG, H word codes
# excluded; a clear word or an unknown number ends a run). (B) the same decode and score on shuffled CIPHERTEXT: the numbers
# permuted (same key, same run lengths), 5,000 shuffles a seed; reported: count >= true and the true text's rank.
# CORPUS_DIR holds pg14670.txt pg52710.txt pg52752.txt pg65580.txt (not in git); their sha256 are asserted.
import sys, os, re, math, random, collections, unicodedata, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(HERE); T = os.path.dirname(A)
sys.path.insert(0, os.path.join(T, 'despatches', 'scripts'))
import build
KEYF = os.path.join(T, 'despatches', 'keys', 'KEY_v10.tsv')
TX = os.path.join(A, 'transcription', 'a001_V31-01.txt')
assert hashlib.md5(open(KEYF, 'rb').read()).hexdigest() == 'f780c0f3008146d4a2f4f1a6563f5047'
CORPUS = {'pg14670.txt': '4145f46790db2ddef51c867adf2af6e6012f302c1608c8f1aab73fcd3f0006c9',
          'pg52710.txt': '110fe237ccf8aed38d21adac8d3e7088d002c4cbddce777e616281e474b64c27',
          'pg52752.txt': 'e5310489b89d80f9bc48d982db619efacecab0a4542c58a15255863084aac108',
          'pg65580.txt': '5318f05589bba9b885e77eafa459cfeb0b15beadad330b7faaa3a5737b87af46'}
def norm(t):
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]+', ' ', t).replace('w', 'v')
txt = ''
for f in sorted(CORPUS):
    p = os.path.join(sys.argv[1], f); assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == CORPUS[f], f
    raw = open(p, encoding='utf-8', errors='replace').read(); assert re.search(r'^Language: Swedish', raw, re.M)
    a = raw.find('*** START'); b = raw.find('*** END'); txt += norm(raw[a:b]).replace(' ', '') + ' '
cnt = collections.Counter(); ctx = collections.Counter()
for w in txt.split():
    for i in range(len(w) - 3): cnt[w[i:i+4]] += 1; ctx[w[i:i+3]] += 1
key = {g: norm(s).strip() for g, (s, t) in build.load_key(KEYF).items() if t in 'ABFPQTG'}
runs = []
for _, body in build.rlines(open(TX, encoding='utf-8').read(), 'all'):
    cur = []
    for part in re.findall(r'"[^"]*"|\S+', body):
        g = re.sub(r'[^0-9]', '', part)
        if part.startswith('"') or part.endswith('~') or g not in key:
            if cur: runs.append(cur)
            cur = []
        else: cur.append(g)
    if cur: runs.append(cur)
def total(k, rr_list):
    t = 0.0; n = 0
    for rr in rr_list:
        s = ''.join(k[g] for g in rr)
        for i in range(len(s) - 3): t += math.log((cnt[s[i:i+4]] + 0.01) / (ctx[s[i:i+3]] + 0.26)); n += 1
    return t / n
types = sorted({g for rr in runs for g in rr}); vals = [key[g] for g in types]; true = total(key, runs)
print('%s: runs %d tokens %d types %d true %.4f' % (os.path.basename(TX), len(runs), sum(map(len, runs)), len(types), true))
for seed in (20261112, 7):
    rnd = random.Random(seed); res = []
    for i in range(5000):
        v = vals[:]; rnd.shuffle(v); res.append(total(dict(zip(types, v)), runs))
    ge = sum(s >= true for s in res); res.sort()
    print('  (A) shuffled KEY  seed %d: >=true %d of 5000; best %.4f median %.4f%s' % (seed, ge, res[-1], res[2500], '  FAILED' if ge else ''))
    rnd = random.Random(seed); flat = [g for rr in runs for g in rr]; lens = [len(rr) for rr in runs]; res = []
    for i in range(5000):
        f = flat[:]; rnd.shuffle(f); rr2 = []; p = 0
        for L in lens: rr2.append(f[p:p+L]); p += L
        res.append(total(key, rr2))
    ge = sum(s >= true for s in res); rank = 1 + ge
    print('  (B) shuffled CIPHERTEXT seed %d: >=true %d of 5000; true rank %d of 5001; best %.4f median %.4f%s' % (seed, ge, rank, max(res), sorted(res)[2500], '  FAILED' if ge else ''))
