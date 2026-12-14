"""Decode the settled number lines with the settled key. usage: python -I decode.py key_settled.tsv settled.txt"""
import sys, re, random
def load_key(f):
    key = {}
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        p, c = ln.rstrip('\n').split('\t')
        for g in c.split(): key[g] = '' if p == 'NULL' else p
    return key
def load_text(f):
    lines = {}
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('#') or ':' not in ln: continue
        lab, rest = ln.split(':', 1)
        lines[lab.strip()] = re.findall(r'\[[^\]]*\]|\S+', rest)
    return lines
def decode_tokens(toks, key):
    out = []
    for t in toks:
        g = t.rstrip('!')
        if t.startswith('['): out.append(('S', t))
        elif g in key: out.append(('N', '') if key[g] == '' else ('V', key[g]))
        else: out.append(('H', t))
    return out
def permuted(key, seed):
    letters = sorted(g for g, v in key.items() if v)
    vals = [key[g] for g in letters]; random.Random(seed).shuffle(vals)
    k = dict(key); k.update(zip(letters, vals)); return k
GROUPS = [['T1', 'T2'], ['C1', 'C2', 'C3', 'C4']]
def stream(lines, key):
    res = []
    for grp in GROUPS:
        for lab in grp: res += decode_tokens(lines[lab], key)
        res.append(('B', ''))
    return res
if __name__ == '__main__':
    key = load_key(sys.argv[1]); lines = load_text(sys.argv[2])
    for grp in GROUPS:
        for lab in grp:
            print(lab, ' '.join(v if k == 'V' else ('.' if k == 'N' else ('#' if k == 'H' else s)) for k, v, s in [(a, b, b) for a, b in decode_tokens(lines[lab], key)]))
