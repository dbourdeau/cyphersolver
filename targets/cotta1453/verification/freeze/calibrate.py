"""Positive controls (plants) for PROTOCOL.md. usage: python3 -I calibrate.py VALUES.tsv key_catalogue.tsv source_text.md outdir tag [swap=0.20 hole=0.10]
Writes plant_<tag>_clean.txt and plant_<tag>_noisy.txt (20% tokens swapped for random key tokens, 10% made unreadable)."""
import sys, re, random, os
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_values
vals = load_values(sys.argv[1])
cat = [l.split('\t') for l in open(sys.argv[2], encoding='utf-8').read().splitlines()[1:] if '\t' in l]
inv = {}
seen = set()
for f in cat:
    pos, tok = f[0].strip(), f[1].strip()
    if pos not in vals or tok in seen: continue
    seen.add(tok); v = vals[pos]
    if pos[0] in 'AD' and v not in ('NULL', '?'): inv.setdefault(v, []).append(tok)
txt = open(sys.argv[3], encoding='utf-8').read()
txt = re.sub(r'\[\.\.\.\]', ' ', txt); txt = re.sub(r'^#.*$', '', txt, flags=re.M)
txt = re.sub(r'[^a-zà-ù ]', '', txt.lower().replace('[', '').replace(']', ''))
txt = txt.translate(str.maketrans('àèéìòù', 'aeeiou')).replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('k', 'c').replace('w', 'u').replace('h', 'h')
letters = txt.replace(' ', '')[:330]
SW = float(sys.argv[6]) if len(sys.argv) > 6 else 0.20; HO = float(sys.argv[7]) if len(sys.argv) > 7 else 0.10
rng = random.Random(7); toks = []; i = 0
while i < len(letters):
    two = letters[i:i + 2]
    if two in inv and rng.random() < 0.4: toks.append(rng.choice(inv[two])); i += 2; continue
    c = letters[i]
    if c in inv: toks.append(rng.choice(inv[c]))
    i += 1
alltok = sorted(seen)
noisy = []
for t in toks:
    r = rng.random()
    if r < SW: noisy.append(rng.choice(alltok))
    elif r < SW + HO: noisy.append('{x}')
    else: noisy.append(t)
os.makedirs(sys.argv[4], exist_ok=True)
for name, tt in (('clean', toks), ('noisy', noisy)):
    with open(os.path.join(sys.argv[4], f'plant_{sys.argv[5]}_{name}.txt'), 'w') as f:
        for k in range(0, len(tt), 35): f.write(f'L{k // 35 + 1}: ' + ' '.join(tt[k:k + 35]) + '\n')
print(len(letters), len(toks))
