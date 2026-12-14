#!/usr/bin/env python3
"""usage: mesure_3kana.py TRANSCRIPTION SEED NCTRL  -- formule de Tomokiyo (threekana.py de dbourdeau/cyphersolver, inchangée)."""
import csv, os, random, sys
H = os.path.dirname(os.path.abspath(__file__))
TW = {}
for r in csv.DictReader(open(os.path.join(H, 'tw.csv'), encoding='utf8')):
    for c in r['code'].split(): TW.setdefault(int(c), r['character'])
S1 = ['a','ka','sa','ta','na','ha','ma','ya','ra','wa','i','ki','shi','chi','ni','hi','mi','ri','wi','u','ku','su','tsu','nu','fu','mu','yu','ru','e','ke','se','te','ne','he','me','re','we','o','ko','so','to','no','ho','mo','yo','ro']
S2 = ['a','i','u','e','o','ka','ki','ku','ke','ko']
S3 = ['ho','he','fu','hi','ha','no','ne','nu','ni','na','to','te','tsu','chi','ta','so','se','su','shi','sa']
SYL = sorted(set(S1+S2+S3+['ye','yo']), key=len, reverse=True)
TERMES = [('張勳','張勛'), ('李烈鈞',), ('林虎',), ('江西',)]
def kana(s):
    out, i = [], 0
    while i < len(s):
        for k in SYL:
            if s.startswith(k, i): out.append(k); i += len(k); break
        else: out.append('?'+s[i]); i += 1
    return out
def code(t, s1, s2, s3):
    a, b, c = t
    a = 'we' if a == 'ye' else a; b = 'e' if b == 'ye' else b; c = 'e' if c == 'ye' else c
    try: return 200*s1.index(a) + 10*s3.index(c) + s2.index(b) + 1
    except ValueError: return None
def decode(k, s1, s2, s3):
    out = []
    for i in range(0, len(k) - len(k) % 3, 3):
        c = code(k[i:i+3], s1, s2, s3)
        out.append((k[i:i+3], c, TW.get(c) if c else None))
    return out
def termes(txt): return sum(any(v in txt for v in t) for t in TERMES)
lines = [l.split('#')[0] for l in open(sys.argv[1], encoding='utf8')]
s = ''.join(''.join(ch for ch in l.lower() if ch.isalpha()) for l in lines)
k = kana(s); out = decode(k, S1, S2, S3)
txt = ''.join(ch or '□' for _, _, ch in out)
ok = sum(1 for _, _, ch in out if ch)
rnd = random.Random(int(sys.argv[2])); n = int(sys.argv[3]); cmax = 0; cok = []
for _ in range(n):
    a, b, c = S1[:], S2[:], S3[:]; rnd.shuffle(a); rnd.shuffle(b); rnd.shuffle(c)
    o = decode(k, a, b, c); t = ''.join(ch or '□' for _, _, ch in o)
    cmax = max(cmax, termes(t)); cok.append(sum(1 for _, _, ch in o if ch))
print(f'kana={len(k)} triplets={len(out)} reste={len(k)%3} avec_caractere={ok} part={ok/max(1,len(out)):.4f} termes={termes(txt)}/4 ctrl_termes_max={cmax} ctrl_part_moy={sum(cok)/n/max(1,len(out)):.4f}')
if '--texte' in sys.argv:
    print(txt)
    for i, (g, c, ch) in enumerate(out): print(i, '-'.join(g), c, ch)
