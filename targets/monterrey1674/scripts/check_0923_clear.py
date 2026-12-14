"""Key v3 (key.tsv, unchanged) applied to the two cipher copies of 23 Sep 1674, scored with tools/holdout/measure.py's char
metric against the clear text of that letter found on f. 281r-v (images 284 R, 285 L) on 6 Dec 2026, beside 200 keys with
key v3's values shuffled among its codes (random seed 1). Key v3 was frozen on 3 Dec 2026, before f. 281 was seen, but no
protocol was frozen for this comparison, so it is a check, not a registered held-out test.
Run from the target folder: python3 -I scripts/check_0923_clear.py"""
import os, random, re, subprocess, sys
sys.path.insert(0, os.path.abspath('../../tools/holdout')); import measure as M
sys.path.insert(0, 'verification'); from prep_tokens import prep
key = M.load_key('key.tsv')
def toks(p):
    out = []
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4: continue
        out += [x for x in (prep(t) for t in re.findall(r'\{[^}]*\}|\S+', f[3])) if x]
    return out
def ref(p):
    s = '\n'.join(l.rstrip('\n').split('\t')[3] for l in open(p, encoding='utf-8') if l.count('\t') >= 3)
    return subprocess.run([sys.executable, '-I', 'verification/prep_reference.py', '/dev/stdin'], input=s, capture_output=True, text=True).stdout.strip()
R = 'transcription/raw/'
r = ref(R + '0923_clear_f281_H.tsv')
print(f'reference: {len(r)} letters')
for label, c in (('23 Sep copy 2 (f. 262, reader R3)', '0923_266R_R3'), ('23 Sep copy 2 (f. 262, reader R_A)', '0923_266R_RA'),
                 ('23 Sep copy 1 (f. 260, reader R3)', '0923_264R_R3'), ('control: 1 Sep cipher (f. 291, settled)', '../0901_cipher_settled')):
    g = toks(R + c + '.tsv')
    codes = list(key); vals = [key[x] for x in codes]; random.seed(1); cs = []
    for _ in range(200):
        random.shuffle(vals); cs.append(M.score_char(g, dict(zip(codes, vals)), r))
    print(f'{label}: {len(g)} tokens, char {M.score_char(g, key, r):.4f}, shuffled keys best {max(cs):.4f}, mean {sum(cs)/len(cs):.4f}')
