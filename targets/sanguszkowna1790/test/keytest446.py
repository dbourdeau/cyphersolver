"""Family-key test (plan test/PLAN_446_KEYS.md): R7460/R7461 alphabet applied unchanged by sign shape."""
import os, sys, json, random, gzip
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from common446 import load_cipher, wordlist, norm_pl, BASE, REPO
words = load_cipher()
KEY = {'#': 's', 'L': 'x', 'P': 'b', 'I': 'h', 'X': 'i'}
pl = wordlist(2)
fr_path = os.path.join(REPO, 'lang', 'lexicons', 'fr.json.gz')
try:
    fr = json.load(gzip.open(fr_path, 'rt', encoding='utf-8'))
    fr = {norm_pl(w).strip() for w in (fr if isinstance(fr, list) else fr.keys())}
except Exception as e:
    fr = set(); print('fr lexicon not loaded:', e)
lex = pl | fr
def share(key):
    n = 0
    for _, w in words:
        if all(s in key for s in w) and ''.join(key[s] for s in w) in lex: n += 1
    return n / len(words)
real = share(KEY)
rng = random.Random(446)
vals = list(KEY.values()); ctrl = []
for _ in range(1000):
    rng.shuffle(vals); ctrl.append(share(dict(zip(KEY.keys(), vals))))
fully = sum(all(s in KEY for s in w) for _, w in words)
res = {'test': 'R7460/R7461 alphabet applied unchanged by sign shape', 'plan': 'test/PLAN_446_KEYS.md',
       'cipher_words': len(words), 'words_fully_keyed': fully, 'read_share': real,
       'control_max': max(ctrl), 'pass': real >= 0.5 and real > max(ctrl),
       'fully_keyed_words': [''.join(w) for _, w in words if all(s in KEY for s in w)]}
json.dump(res, open(os.path.join(BASE, 'test', 'results', 'RESULT_keytest_R7460.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res, ensure_ascii=False))
