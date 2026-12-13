"""Score the independent scan transcriptions of 6991, 6993, 7000 and 7001 under the NATISK table and 500 random tables.

Run from the repository root:  python3 targets/natisk1920/check_blind.py
The Russian letter model is the Stomoniakov corpus, reduced to the 30-letter alphabet below (the alphabet of the
Series G key, which has the same letters); both pair phases are tried for every key."""
import collections
import gzip
import json
import math
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NATISK = HERE
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщьыюяэ'
CORPUS = HERE.parent / 'stomoniakov1921/ru_wiki_corpus.txt.gz'

def language_score(with_spaces):
    with gzip.open(CORPUS, 'rt') as handle:
        text = re.sub('[^'+ALPHABET+' ]', ' ', handle.read().lower().replace('ё','е').replace('й','и').replace('ъ','ь'))
    text = re.sub(' +', ' ', text)
    if not with_spaces:
        text = text.replace(' ', '')
    singles = collections.Counter(text)
    pairs = collections.Counter(zip(text,text[1:]))
    triples = collections.Counter(zip(text,text[1:],text[2:]))
    n = len(text)
    vocab = len(ALPHABET) + int(with_spaces)
    def score(s):
        gain = 0.
        for seq in re.split('[#.]+',s):
            for a,b,c in zip(seq,seq[1:],seq[2:]):
                p1 = (singles[c]+0.5)/(n+0.5*vocab)
                p2 = pairs[b,c]/max(singles[b],1)
                p3 = triples[a,b,c]/max(pairs[a,b],1)
                gain += math.log2((0.6*p3+0.3*p2+0.1*p1)/p1)
        return gain
    return score

def body_lines(path):
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith('#'):
            yield re.sub(r'^[\w ]+:','',line).replace(',', ' ').split()

def series_text(rows, alphabet):
    text = []
    for row in rows:
        for g in row:
            if not re.fullmatch(r'\d{6}',g.strip('.')):
                text.append('#')
                continue
            for h in (g[:3], g[3:]):
                n = int(h)-1
                text.append(alphabet[n//30]+alphabet[n%30] if 0<=n<900 else '##')
        text.append('#')
    return ''.join(text).replace('э',' ')

def pair_runs(rows):
    runs, fields = [], []
    for row in rows:
        for tok in row:
            if tok.startswith('['):
                if fields:
                    runs.append(''.join(fields))
                fields = []
            elif re.fullmatch(r'[\d?.]+',tok):
                fields.append(tok.replace('.','?').ljust(5,'?'))
    if fields:
        runs.append(''.join(fields))
    return runs

def test(path, series, doc, score):
    rng = random.Random(doc)
    rows = list(body_lines(path))
    if series:
        def run(k):return score(series_text(rows,k))
        key = ALPHABET
        def shuffle():
            chars = list(key)
            rng.shuffle(chars)
            return ''.join(chars)
    else:
        runs = pair_runs(rows)
        key = json.loads((NATISK/'frozen/key.json').read_text())['after_gloss']
        def run(k):
            return sum(max(score(''.join(k.get(s[i:i+2],'#') for i in range(ph,len(s)-1,2)))
                           for ph in (0,1)) for s in runs)
        def shuffle():
            keys = rng.sample([f'{i:02}' for i in range(100)],len(key))
            vals = list(key.values())
            rng.shuffle(vals)
            return dict(zip(keys,vals))
    true = run(key)
    best = max(run(shuffle()) for _ in range(500))
    print(path.name, f'{true:.3f} bits; best wrong key {best:.3f}')
    assert true > best

if __name__=='__main__':
    score = language_score(False)
    for path in sorted((NATISK/'evidence').glob('blind_*.txt')):
        test(path,False,int(path.stem.split('_')[1]),score)
