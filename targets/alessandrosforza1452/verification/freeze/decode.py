"""Frozen decoder (PROTOCOL.md). usage: python3 -I decode.py VALUES.tsv key_catalogue.tsv letter.txt
Struck-through spans ({struck...start} to {struck...end}) are dropped; catalogue tokens "-" (positions not seen) are ignored.
Token -> catalogue position (first position in file order with that token) -> value from VALUES.tsv."""
import sys, re
def load_values(p):
    v = {}
    for ln in open(p, encoding='utf-8').read().splitlines()[1:]:
        f = ln.split('\t'); v[f[0]] = f[1]
    return v
def load_catalogue(p, values):
    tok2pos = {}
    for ln in open(p, encoding='utf-8').read().splitlines()[1:]:
        f = ln.split('\t')
        if len(f) < 2: continue
        pos, tok = f[0].strip(), f[1].strip()
        if tok in ('-', '') or tok.startswith('{'): continue
        if pos in values and tok not in tok2pos: tok2pos[tok] = pos
    return tok2pos
def load_letter(p):
    """returns list of tokens; clear text and line ends become '#CLEAR#' / kept as breaks only for clear."""
    toks = []; skip = False
    for ln in open(p, encoding='utf-8').read().splitlines():
        if not re.match(r'^L\d+:', ln): continue
        body = ln.split(':', 1)[1]
        body = re.sub(r'<clear>.*?</clear>', ' #CLEAR# ', body)
        for t in body.split():
            if t == '/': continue
            if t.startswith('{struck') and 'start' in t: skip = True; continue
            if t.startswith('{struck') and 'end' in t: skip = False; continue
            if skip: continue
            toks.append(t)
    return toks
def norm(t):
    if t.startswith('{') or t == '[illegible]': return None
    if '|' in t: t = t.split('|')[0]
    return t.rstrip('?') if t != '?' else t
def decode(toks, tok2pos, values):
    """yields (token, kind, value): kind V spelled, N null, M name, H hole, C clear"""
    out = []
    for t in toks:
        if t == '#CLEAR#': out.append((t, 'C', '')); continue
        n = norm(t)
        pos = tok2pos.get(n) if n else None
        if pos is None: out.append((t, 'H', '?')); continue
        v = values[pos]
        if v == 'NULL': out.append((t, 'N', ''))
        elif v.startswith('NAME:'): out.append((t, 'M', v[5:]))
        elif v == '?': out.append((t, 'H', '?'))
        else: out.append((t, 'V', v))
    return out
def render(res):
    s = ''
    for t, k, v in res:
        if k == 'V': s += v
        elif k == 'H': s += '_'
        elif k == 'M': s += '[' + v + ']'
        elif k == 'C': s += ' | '
    return s
if __name__ == '__main__':
    vals = load_values(sys.argv[1]); t2p = load_catalogue(sys.argv[2], vals)
    print(render(decode(load_letter(sys.argv[3]), t2p, vals)))
