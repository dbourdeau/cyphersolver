"""Lay out the values of key.tsv for every number, check the reading against them, and test the key against random keys.
python verify.py [--write] [LEXICON.json.gz]     standard library only"""
import csv, gzip, json, pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent
K = {r['number']: r['value_1']+r['value_2'].replace('/', '') for r in csv.DictReader((H/'key.tsv').open(encoding='utf-8'), delimiter='\t')}
lines = [l for l in (H/'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
tok = [re.findall('..', t) for l in lines for t in re.findall(r'[\d?]+', l)]
show = lambda t: ' '.join('/'.join(K[p]) if '?' not in p else '?' for p in t)
out = ''.join(' '.join(t)+'\t'+show(t)+'\n' for t in tok)
if '--write' in sys.argv: (H/'decryption.txt').write_text('# number\tvalues of key.tsv, first value first; nothing chosen\n'+out, encoding='utf-8', newline='\n')
assert (H/'decryption.txt').read_text(encoding='utf-8').split('\n', 1)[1] == out
fits = lambda w, t, k=K: len(w) == len(t) and all('?' not in p and c in k[p] for c, p in zip(w, t))
# the 20 words of the reading with the tokens that carry them
W = [('conm', 0), ('en', 1), ('mexico', 2), ('puse', 3), ('asunto', 4), ('manos', 5), ('presidente', (6, 7)), ('club', 8), ('obregonista', 9),
     ('martin', 10), ('roman', 11), ('teloloapan', (12, 13)), ('estan', 14), ('ordenes', 15), ('vd', 16), ('quinientos', 17), ('hombres', 18),
     ('armados', 19), ('m', 20), ('roman', 21)]
good = [w for w, i in W[1:] if fits(w, tok[i] if isinstance(i, int) else tok[i[0]]+tok[i[1]])]
print(f'{sum(map(len, tok))} numbers, {len(tok)} groups; {len(W)} words, {len(good)} spelled by the key: {" ".join(good)}')
lex = next((a for a in sys.argv[1:] if a.endswith('.gz')), None)
if lex:
    d = json.load(gzip.open(lex, 'rt', encoding='utf-8'))
    import unicodedata
    L = {}
    for w in (x for x in d if d[x] >= 20):
        w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if c.isalpha())
        if len(w) >= 4: L.setdefault(len(w), set()).add(w)
    T = [t for t in tok if len(t) >= 4 and not any('?' in p for p in t)]
    score = lambda k: sum(any(all(c in k[p] for c, p in zip(w, t)) for w in L.get(len(t), ())) for t in T)
    random.seed(1); abc = 'abcdefghijlmnopqrstuvxyz'; best = []
    for _ in range(300):
        s = dict(zip(abc, random.sample(abc, len(abc)))); best.append(score({p: ''.join(s.get(c, c) for c in v) for p, v in K.items()}))
    print(f'groups of 4 or more letters that can be a dictionary word: {score(K)} of {len(T)}; 300 keys with the letters permuted: mean {sum(best)/300:.1f}, best {max(best)}')
