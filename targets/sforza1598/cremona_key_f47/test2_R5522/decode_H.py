"""Frozen decoder (PROTOCOL_H.md): one blind reader's key transcription applied to the same reader's letter transcription
(DECODE R5516's sibling R5522, ASMi cart. 1598), so that sign names match by construction.
usage: python -I decode_H.py key_Hn.tsv letter_Hn.txt"""
import sys, re, random
def norm_tok(t):
    t = t.split('|')[0].rstrip('?')
    return t
def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or '\t' not in line: continue
        v, s = line.rstrip('\n').split('\t', 1)
        v = v.split('?')[0].split('|')[0].strip()
        t = tuple(norm_tok(x) for x in s.split() if norm_tok(x))
        if not t or not v: continue
        v = 'NULL' if v.upper().startswith('NULL') else v.lower()
        if v == 'v': v = 'u'
        if t not in key: key[t] = v
    return key
def load_text(path):
    toks = []
    for line in open(path, encoding='utf-8'):
        if ':' not in line or line.startswith('#'): continue
        body = re.sub(r'<clear>.*?</clear>', ' {clear-text} ', line.split(':', 1)[1])
        toks += [norm_tok(t) for t in body.split() if norm_tok(t)]
    return toks
SEP = {'.', '|', ':', '-', '/'}
def bare(t):
    return re.sub(r"[\^~°'\",=/_]+$", '', t) if not t.startswith('{') else t
def decode(toks, key, maxlen=4):
    res = []; i = 0
    while i < len(toks):
        hit = None
        for L in range(maxlen, 0, -1):
            s = tuple(toks[i:i+L])
            if len(s) < L: continue
            if s in key: hit = (s, key[s], 'V'); break
            for j, t in enumerate(s):
                b = bare(t)
                if b != t and s[:j] + (b,) + s[j+1:] in key: hit = (s, key[s[:j] + (b,) + s[j+1:]], 'F'); break
            if hit: break
        if hit:
            s, v, kd = hit; res.append(('N' if v == 'NULL' else kd, s, v)); i += len(s)
        elif toks[i] in SEP: res.append(('S', (toks[i],), '')); i += 1
        else: res.append(('H', (toks[i],), '?')); i += 1
    return res
def spelling(v): return re.fullmatch(r'[a-z]{1,2}', v) and v not in ('si', 'no')
def permuted(key, seed):
    sp = [s for s, v in key.items() if spelling(v)]; vals = [key[s] for s in sp]; random.Random(seed).shuffle(vals)
    k2 = dict(key); k2.update(zip(sp, vals)); return k2
def render(res):
    out = []
    for k, s, v in res:
        if k in 'VF': out.append((v if spelling(v) else '[' + v + ']') + ('*' if k == 'F' else ''))
        elif k == 'H': out.append('<' + ' '.join(s) + '>')
        elif k == 'N': out.append('_')
    return ''.join(out)
if __name__ == '__main__':
    print(render(decode(load_text(sys.argv[2]), load_key(sys.argv[1]))))
