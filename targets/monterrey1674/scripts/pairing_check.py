"""Pairing check run before key v3 was built (3 Dec 2026): key v2 (verification/key_v2.tsv) applied to each candidate
training cipher, scored with tools/holdout/measure.py's char metric against the whole candidate translation, beside
20 keys with v2's values shuffled among its codes (random seed 1). A true pair scores far above the shuffled keys.
Run from the target folder: python3 -I scripts/pairing_check.py"""
import os, random, re, subprocess, sys
sys.path.insert(0, os.path.abspath('../../tools/holdout')); import measure as M
sys.path.insert(0, 'verification'); from prep_tokens import prep
key = M.load_key('verification/key_v2.tsv')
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
for label, c, t in (('7 Sep copy 1', '0907_cipher_copy1_RB1', '0907_translation_RB1'), ('7 Sep copy 2', '0907_cipher_copy2_RB1', '0907_translation_RB1'),
                    ('6 Sep', '0906_cipher_RB2', '0906_translation_RB2'), ('2 Apr first letter', '0402a_cipher_RB3', '0402a_translation_RB3'),
                    ('1 Sep (?) vs f. 289 clear', '0901_cipher_RB2', '0901_clear_f289_RC'), ('1 Sep (?) vs f. 293 clear (8 Oct)', '0901_cipher_RB2', '1008_clear_f293_RB2')):
    g, r = toks(R + c + '.tsv'), ref(R + t + '.tsv')
    codes = list(key); vals = [key[x] for x in codes]; random.seed(1); cs = []
    for _ in range(20):
        random.shuffle(vals); cs.append(M.score_char(g, dict(zip(codes, vals)), r))
    print(f'{label}: char {M.score_char(g, key, r):.3f}, best of 20 shuffled keys {max(cs):.3f}')
