"""key_test.py [TRANSCRIPTION.tsv] [train_prefixes]   (default: transcription/transcription_A.tsv, lines 229.01-229.08)
Step 1: derive a sign->letters key from the clerk's interlinear on the TRAIN lines only (equal-length word pairs),
        write it to key_train.tsv and print its sha256 (freeze).
Step 2: decode every TEST line word by word with that frozen key and compare with the clerk's interlinear.
Sign normalisation fixed in advance: b->6, 9->g (judged one sign on the image); 4 and q kept apart.
"""
import os as _os; _os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
import sys, re, hashlib, unicodedata, collections
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
TR = ARGS[0] if ARGS else 'transcription/transcription_A.tsv'
TRAIN = tuple((ARGS[1] if len(ARGS) > 1 else '229.01,229.02,229.03,229.04,229.05,229.06,229.07,229.08').split(','))
ABBR = {'rd': 'vre', 'sq': 'exce'}          # cipher abbreviations: vo(stre) ex(cellence)

def norm_c(w):
    w = re.sub(r'\(\?\)', '', w)
    return w.replace('b', '6').replace('9', 'g').strip(',.=')

def norm_p(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(ch for ch in w if unicodedata.category(ch) != 'Mn')
    return re.sub(r"[^a-z]", '', w)

rows = []
for ln in open(TR, encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    lid, c, p = ln.rstrip('\n').split('\t')
    c = re.sub(r'\[[^\]]*\]', ' ', c)
    p = p.split('|')[0]
    cw = [norm_c(x) for x in c.split() if norm_c(x)]
    pw = [norm_p(x) for x in p.split() if norm_p(x)]
    rows.append((lid, cw, pw))

def pairs(cw, pw):
    """word pairs where the line has equal word counts, else empty"""
    return list(zip(cw, pw)) if len(cw) == len(pw) else []

key = collections.defaultdict(collections.Counter)
for lid, cw, pw in rows:
    if not lid.startswith(TRAIN):
        continue
    for c, p in pairs(cw, pw):
        if c in ABBR or len(c) != len(p):
            continue
        for a, b in zip(c, p):
            key[a][b] += 1
out = ''.join(f"{s}\t{' '.join(f'{k}:{v}' for k, v in key[s].most_common())}\n" for s in sorted(key))
open('verification/key_train_rebuilt.tsv', 'w').write(out)
print('verification/key_train_rebuilt.tsv sha256 (frozen copy: verification/key_train.tsv)', hashlib.sha256(out.encode()).hexdigest())
print(out)
if '--freeze-only' in sys.argv:
    sys.exit()

# ---- test ----
KS = {s: set(key[s]) for s in key}
n = ok = bad = unk = 0
for lid, cw, pw in rows:
    if lid.startswith(TRAIN):
        continue
    pr = pairs(cw, pw)
    if not pr:
        print(lid, 'word counts differ', len(cw), len(pw), ' '.join(cw), '|', ' '.join(pw))
        continue
    for c, p in pr:
        n += 1
        if c in ABBR:
            ok += ABBR[c] == p; continue
        if any(s not in KS for s in c):
            unk += 1; print(lid, 'unknown sign', c, p); continue
        if len(c) == len(p) and all(b in KS[a] for a, b in zip(c, p)):
            ok += 1
        else:
            bad += 1
            print(lid, 'MISMATCH', c, '->', '/'.join(''.join(sorted(KS[a])) for a in c), '| clerk:', p)
print(f'test words {n}: agree {ok}, disagree {bad}, unknown sign {unk}')
