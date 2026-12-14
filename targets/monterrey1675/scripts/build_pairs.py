"""Rebuild the EM alignment inputs key_build/pairs_v1.json and pairs_v2.json from the settled files.
Run from the target folder: python3 -I scripts/build_pairs.py OUTDIR
v1 = the training letter (settled cipher, split at clear passages; translation of the cipher parts, one line per part).
v2 = v1 + the v1 held-out letter (verification/holdout_v1.txt split at '|'; verification/reference_source_v1.txt)."""
import json, os, re, subprocess, sys, unicodedata
T = os.path.basename(os.getcwd())
CFG = {'monterrey1675': ('transcription/0424_cipher_settled.tsv', 'transcription/0424_translation_cipherparts.txt', None),
       'condestable1675': ('transcription/0911_cipher_settled.tsv', 'transcription/0911_translation_cipherpart.txt', 'y doy a V[uestra]')}
settled, plainf, split2 = CFG[T]
def ref(text):
    p = subprocess.run([sys.executable, '-I', 'verification/prep_reference.py', '/dev/stdin'], input=text, capture_output=True, text=True)
    return p.stdout.strip()
def segs(tokens):
    out, cur = [], []
    for x in tokens:
        if x == '|':
            if cur: out.append(cur); cur = []
        elif x != '?': cur.append(x)
    if cur: out.append(cur)
    return out
body = ' '.join(l.rstrip('\n').split('\t')[3] for l in open(settled, encoding='utf-8') if l.count('\t') >= 3)
toks = subprocess.run([sys.executable, '-I', 'verification/prep_tokens.py', '/dev/stdin'], input=body, capture_output=True, text=True).stdout.split()
S = segs(toks)
lines = [l for l in open(plainf, encoding='utf-8') if l.strip() and not l.startswith('#')]
P = [ref(l.replace('{', '').replace('}', '')) for l in lines]
assert len(S) == len(P), (len(S), len(P))
v1 = [{'tokens': s, 'plain': p} for s, p in zip(S, P)]
H = segs(open('verification/holdout_v1.txt').read().split())
src = ''.join(l for l in open('verification/reference_source_v1.txt', encoding='utf-8') if not l.startswith('#'))
if split2:
    i = src.index(split2); HP = [ref(src[:i]), ref(src[i:])]
else:
    HP = [ref(l) for l in src.splitlines() if l.strip()]
assert len(H) == len(HP), (len(H), len(HP))
v2 = v1 + [{'tokens': s, 'plain': p} for s, p in zip(H, HP)]
o = sys.argv[1]; os.makedirs(o, exist_ok=True)
json.dump(v1, open(f'{o}/pairs_v1.json', 'w')); json.dump(v2, open(f'{o}/pairs_v2.json', 'w'))
print('pairs', [(len(x['tokens']), len(x['plain'])) for x in v2])
