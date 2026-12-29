"""Single measurement of frozen/PROTOCOL.md: 4-gram score of lines 18-26 under key_fit.tsv against 200 shuffled keys.
Usage: python3 frozen/measure.py pg48529.txt pg49168.txt pg58801.txt   (Montaigne, Project Gutenberg, UTF-8)"""
import json, math, pathlib, random, re, sys, unicodedata
from collections import Counter
H = pathlib.Path(__file__).parent
AL = 'abcdefghilmnopqrstuxyzk'
def norm(s):
    s = s.replace('æ', 'ae').replace('œ', 'oe')
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return s.replace('v', 'u').replace('j', 'i').replace('w', 'u')
C = Counter()
for p in sys.argv[1:]:
    for x in open(p, encoding='utf8').read().split('\n\n'):
        if re.search(r'\b(vn|vne|estre|estoit|auec|aussi|auoit|nostre|cette|ie)\b', x) and not re.search(r'\b(était|avait|être)\b', x):
            l = re.sub('[^a-z]', '', norm(x))
            C.update(l[i:i+4] for i in range(len(l) - 3))
T3 = Counter()
for g, k in C.items(): T3[g[:3]] += k
def lp(g): return math.log((C[g] + .05) / (T3[g[:3]] + 1.15)) if T3[g[:3]] > 5 else math.log(.004)
key = dict(l.split() for l in open(H / 'key_fit.tsv') if l.strip())
JOIN = {('4', 'O'): '4O', ('X', 'IX'): 'XIX', ('X', 'X', 'IJ'): 'XXIJ', ('X', 'XJ'): 'XXJ'}
rows = []
for l in open(H / 'transcription.txt'):
    t = l.split()[1:]; r = []; i = 0
    while i < len(t):
        for n in (3, 2):
            if tuple(t[i:i+n]) in JOIN: r.append(JOIN[tuple(t[i:i+n])]); i += n; break
        else: r.append(t[i]); i += 1
    rows.append([x for x in r if x != 'DASH'])
S = rows[17:]
def score(k):
    v = n = 0
    for l in S:
        s = ''.join(k[x] for x in l if x in k)
        for i in range(len(s) - 3): v += lp(s[i:i+4]); n += 1
    return v / n / math.log(10)
true = score(key); R = random.Random(20651); w = []
for _ in range(200):
    v = list(key.values()); R.shuffle(v); w.append(score(dict(zip(key, v))))
print(json.dumps(dict(true=round(true, 4), best_shuffled=round(max(w), 4), margin=round(true - max(w), 4), mean_shuffled=round(sum(w)/200, 4),
                      held_out_signs=sum(map(len, S)), without_value=sum(x not in key for l in S for x in l))))
