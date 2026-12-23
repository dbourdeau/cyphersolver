"""H4/H5 held-out files (PROTOCOL_v4.md). Cipher: reader R1 on f. 174r l19-21 and f. 174v (0916_178R_R1.tsv), a group R1
lost at a line end taken from reader R4 when R4's line has the same number of groups (179L only; R4 numbers 178R
differently), then the fresh copy f. 177r (0916_181R_R4.tsv, cipher lines 1-8). Tokens by verification/prep_tokens.py
('|' at each line join is not used: one stream). Reference: f. 175r settled (0916_translation_f175r_settled.tsv) by
verification/prep_reference.py. Run from the target folder: python3 -I build_holdout_v4.py M1674DIR OUTDIR"""
import re, subprocess, sys, os
M, O = sys.argv[1:3]
sys.path.insert(0, 'verification'); from prep_tokens import prep
def rows(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) >= 4: d[(f[0] + f[1], int(f[2]))] = [t for t in re.findall(r'\{[^}]*\}|\S+', f[3]) if not t.startswith('{')]
    return d
R1, R4, E = rows('transcription/raw/0916_178R_R1.tsv'), rows('transcription/raw/0916_178R_R4.tsv'), rows('transcription/raw/0916_181R_R4.tsv')
toks, filled = [], 0
for k in sorted(R1, key=lambda k: (k[0], k[1])):
    g = list(R1[k])
    if not g: continue
    if k[0] == '179L' and g[-1] == '[lost]' and k in R4 and len(R4[k]) == len(g) and R4[k][-1] != '[lost]':
        g[-1] = R4[k][-1]; filled += 1
    toks += g
for k in sorted(E, key=lambda k: k[1]):
    toks += E[k]
out = [p for p in (prep(t) for t in toks) if p and p != '|']
os.makedirs(O, exist_ok=True)
open(f'{O}/holdout_v4.txt', 'w').write(' '.join(out) + '\n')
src = f'{M}/0916_translation_f175r_settled.tsv'
txt = '\n'.join(re.sub(r'\[del:[^\]]*\]', '', l.rstrip('\n').split('\t')[3]).replace('\\', '').replace('/', '') for l in open(src, encoding='utf-8'))
open(f'{O}/reference_source_v4.txt', 'w').write(txt + '\n')
ref = subprocess.run([sys.executable, '-I', 'verification/prep_reference.py', f'{O}/reference_source_v4.txt'], capture_output=True, text=True, check=True).stdout
open(f'{O}/reference_v4.txt', 'w').write(ref)
print(len(out), 'groups;', out.count('?'), 'illegible;', filled, 'filled from R4; reference', len(ref.strip()), 'letters')
