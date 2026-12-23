"""Frozen decoder (PROTOCOL_K.md). Blind key reading K (Albertoni 97 c. 47r, new scan) applied unchanged to the blind
shape transcription of DECODE R5519. Optional mapping file: letter label -> key label, made by the key reader from
example crops before any decoding.
usage: python3 -I decode_K.py key_K_frozen.tsv letter_R5519.txt [mapping.tsv]"""
import sys, re, random
def first(t):
    if t == '|': return t
    return t.split('|')[0].rstrip('?')
def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or '\t' not in line: continue
        v, s = line.rstrip('\n').split('\t', 1)
        t = tuple(s.split())
        if t and t not in key: key[t] = v
    return key
def load_map(path):
    m = {}
    if not path: return m
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or '\t' not in line: continue
        a, b = line.rstrip('\n').split('\t')[:2]
        b = b.strip()
        if b and b not in ('NONE', '-'): m[a.strip()] = b
    return m
def load_text(path, mapping=None):
    toks = []
    for line in open(path, encoding='utf-8'):
        if not re.match(r'^[LM]\d\d:', line): continue
        body = re.sub(r'<clear>.*?</clear>', ' {clear-text} ', line.split(':', 1)[1])
        for raw in body.split():
            t = first(raw)
            if not t: continue
            if mapping and (raw in mapping or t in mapping): t = mapping.get(raw, mapping.get(t))
            toks.extend(t.split('+'))
    return toks
SEP = {'.', '|', ':', '-', '/', '{clear-text}'}
def decode(toks, key, maxlen=3):
    res = []; i = 0
    while i < len(toks):
        hit = None
        for L in range(maxlen, 0, -1):
            s = tuple(toks[i:i+L])
            if len(s) == L and s in key: hit = (s, key[s]); break
        if hit:
            s, v = hit
            res.append(('N' if v == 'NULL' else 'B' if v.startswith('BRACKET') else 'V', s, v)); i += len(s)
        elif toks[i] in SEP: res.append(('S', (toks[i],), '')); i += 1
        else: res.append(('H', (toks[i],), '?')); i += 1
    # the sheet's rule: whatever stands between the two note signs means nothing
    out = []; inside = False
    for r in res:
        if r[0] == 'B': inside = (r[2] == 'BRACKET_OPEN'); out.append(('N', r[1], 'NULL')); continue
        out.append(('N', r[1], 'NULL') if inside else r)
    return out
def spelling(v): return re.fullmatch(r'[a-z]{1,3}', v) is not None and v not in ('si', 'no', 'che', 'qua', 'que', 'qui')
def permuted(key, seed):
    sp = [s for s, v in key.items() if spelling(v)]; vals = [key[s] for s in sp]; random.Random(seed).shuffle(vals)
    k2 = dict(key); k2.update(zip(sp, vals)); return k2
def render(res):
    out = []
    for k, s, v in res:
        if k == 'V': out.append(v if spelling(v) else '[' + v.strip('[]') + ']')
        elif k == 'H': out.append('<' + ' '.join(s) + '>')
        elif k == 'N': out.append('_')
        elif k == 'S' and s[0] == '{clear-text}': out.append(' {clear} ')
    return ''.join(out)
if __name__ == '__main__':
    m = load_map(sys.argv[3]) if len(sys.argv) > 3 else {}
    print(render(decode(load_text(sys.argv[2], m), load_key(sys.argv[1]))))
