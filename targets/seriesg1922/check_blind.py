"""Score the independent scan transcriptions under the real Series G key and 500 permuted alphabets.

Run from the repository root:  python3 targets/seriesg1922/check_blind.py
(The NATISK blind tests are in targets/natisk1920/check_blind.py.)"""
import collections
import gzip
import json
import math
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHABET = json.loads((HERE / 'frozen/key.json').read_text())['alphabet']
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

def test(path, doc, score):
    rng = random.Random(doc)
    rows = list(body_lines(path))
    def run(k):
        return score(series_text(rows, k))
    def shuffle():
        chars = list(ALPHABET)
        rng.shuffle(chars)
        return ''.join(chars)
    true = run(ALPHABET)
    best = max(run(shuffle()) for _ in range(500))
    print(path.name, f'{true:.3f} bits; best wrong key {best:.3f}')
    assert true > best

if __name__=='__main__':
    score = language_score(True)
    for path in sorted((HERE/'evidence').glob('blind_*.txt')):
        test(path, int(path.stem.split('_')[1]), score)
    for doc in (6962, 6963):
        test(HERE/'frozen'/f'{doc}.txt', doc, score)
