"""Frozen decoder for R1369 with key R1368.  usage: python3 -I decode.py key.tsv letter.txt [--o-sign]
Rules (frozen before any decode, PROTOCOL.md):
- tokens inside [..] are clear Latin, copied as [..] and not scored;
- a token with a suffix two-dots (¨) or small circle (°) is a null;
- a token with suffix ~ (apex/tilde stroke) stands for its letter doubled;
- suffixes ˙ ´ ? are dropped before lookup; {..} struck tokens are dropped; '.' is punctuation and dropped;
- the null list: ∩ ++ ∞ ⊣ (with --o-sign, ⊣ is read as o instead: secondary arm only);
- a token not in the key prints '?'.
Output: one line per manuscript line: label, then the decoded letters (clear words kept in brackets)."""
import sys, re
def load_key(p, o_sign=False):
    k = {}
    for line in open(p, encoding='utf-8'):
        if not line.strip() or line.startswith('#'): continue
        pl, tok = line.rstrip('\n').split('\t')[:2]
        k[tok] = pl
    if o_sign: k['⊣'] = 'o'
    return k
def tokens(text):
    out = []; i = 0
    for m in re.finditer(r'\[[^\]]*\]|\{[^}]*\}|\S+', text):
        out.append(m.group(0))
    return out
def dec_token(t, k):
    if t.startswith('{'): return ''
    if t.startswith('['): return t
    if t == '.': return ''
    null = ('¨' in t) or ('°' in t)
    dbl = '~' in t
    base = re.sub(r'[¨°~˙´?]', '', t)
    if null: return ''
    v = k.get(base)
    if v is None: return '?'
    if v == 'null': return ''
    return v*2 if dbl else v
def decode_line(text, k):
    parts = []; cur = ''
    for t in tokens(text):
        d = dec_token(t, k)
        if d.startswith('['):
            if cur: parts.append(cur); cur = ''
            parts.append(d)
        else: cur += d
    if cur: parts.append(cur)
    return ' '.join(parts)
if __name__ == '__main__':
    k = load_key(sys.argv[1], '--o-sign' in sys.argv)
    for line in open(sys.argv[2], encoding='utf-8'):
        if not line.strip() or line.startswith('#'): continue
        lab, _, text = line.rstrip('\n').partition('\t')
        print(lab + '\t' + decode_line(text, k))
