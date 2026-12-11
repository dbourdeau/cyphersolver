"""Boundary-free tolerant isomorph search of 30v.7 over the Arabic corpora in lang/corpora (the method of
solve_12v/tolerant.py). Counts violated constraints (equal signs on different letters, different signs on equal letters)
at every position. Control: the 46v.11 + 13r.1 cipher planted in the stream.
Run: python corpus_search.py [chain-file-with-SEQ]   (default: chain.py)"""
import os, re, sys, glob, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
spec = importlib.util.spec_from_file_location('chain', sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'chain.py'))
chain = importlib.util.module_from_spec(spec); spec.loader.exec_module(chain)
CONTROL = "K tri D tri H W2 I T R T H 8 E tri D E tri T J W E2 Lp Pi E tri M E 8 J W2 A tri E2 tri E C1 E 8 E T H E tri R R2 T E T H E tri D K T D K H C3 T Hb K J tri Pi 8 Xb Hx E J W T Lp E tri M E 8".split()
PLANT = 'قلتلنفسيحينمالتاليوزارهالشاموفعلالاثاماينالحجياينالتقيتقنعيبقولهمهذااوزيرالشام'
DIA = re.compile('[ً-ْٰـ]')
TR = str.maketrans('أإآٱىةؤئ', 'ااااي' 'ه' 'وي')


def load(path):
    txt = DIA.sub('', open(path, encoding='utf8').read()).translate(TR).replace('ء', '')
    return re.sub('[^ا-ي]', '', txt)


def search(a, letters, seq, name, top=8):
    n = len(seq); N = len(a) - n
    first = {}
    for i, s in enumerate(seq): first.setdefault(s, i)
    eq = [(first[s], i) for i, s in enumerate(seq) if first[s] != i]
    reps = sorted(set(first.values()))
    bad = np.zeros(N, np.int16)
    for i, j in eq: bad += a[i:i+N] != a[j:j+N]
    for x in range(len(reps)):
        for y in range(x+1, len(reps)):
            bad += a[reps[x]:reps[x]+N] == a[reps[y]:reps[y]+N]
    print(f'{name}: {n} signs, {len(reps)} classes; min violations {bad.min()}; '
          + ', '.join(f'<={k}: {(bad<=k).sum()}' for k in (0, 3, 6, 10, 15)))
    for p in np.argsort(bad, kind='stable')[:top]:
        print('   ', int(bad[p]), int(p), letters[p:p+n])


parts = [load(p) for p in sorted(glob.glob(os.path.join(ROOT, 'lang', 'corpora', 'ar-*.txt')))]
letters = ''.join(parts)
mid = len(letters) // 2
letters = letters[:mid] + PLANT + letters[mid:]
a = np.frombuffer(letters.encode('utf-32-le'), dtype=np.uint32)
print('letters', len(a), 'control planted at', mid)
search(a, letters, CONTROL, 'control_46v13r', top=3)
search(a, letters, chain.SEQ, getattr(chain, 'NAME', '30v.7'))
# halves, in case the piece is two texts or the corpus has only part of it
h = len(chain.SEQ) // 2
search(a, letters, chain.SEQ[:h], 'first half', top=5)
search(a, letters, chain.SEQ[h:], 'second half', top=5)
