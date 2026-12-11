# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# dec.py (dec7) v1.0 5Dec2026: decoder for round 7, from dec6.py v1.1 with the round-6 findings (H5 NOTES_H.md items 1-7).
# Rules:
#  (1) nulls are dropped: every code ending in 0; the bands 68-100, 223-399, 457-473, 485-499, 680-799, 1000-1999, 2400-2499,
#      2890-2999, 3140-3299, 3300-4899, 4900-4999, 5140-5999, 6300 and up; a code in a band (not ending in 0) that the key
#      values is not null (e.g. 3142 yeux);
#  (2) a digit 1-9 right after a code of 500 or more strikes the last n letters of that word ('_' not counted); a value
#      ending in '-' is a stem and is not struck; a digit after a code below 500, or a lone digit, is a stray and is dropped;
#  (3) the groups of a block are decoded as one stream, so a digit at the start of a line joins the last word of the line before;
#  (4) 219 '.', 222 '¶' (their key values are ignored); the symbol tokens x + 0/ D * print as ',' (clause stops);
#      any other non-digit token ('??' and the like) prints as '?'; an unvalued code prints as '[code]'.
# Use: python -I -B -X utf8 dec.py KEY GROUPS_FILE [first_row last_row]
#      import: from dec import load_key, load_rows, decode_rows, decode_tokens
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
BANDS = ((68, 100), (223, 399), (457, 473), (485, 499), (680, 799), (1000, 1999), (2400, 2499), (2890, 2999), (3140, 3299),
         (3300, 4899), (4900, 4999), (5140, 5999), (6300, 10 ** 9))
SYM = {'x', 'X', '+', '0/', 'D', '*', 'Δ', '∅'}
def isnull(t, K):
    n = int(t)
    if n % 10 == 0: return True
    if t in K: return False
    return any(a <= n <= b for a, b in BANDS)
def load_key(fn):
    K = {}
    for ln in open(fn, encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        p = ln.rstrip('\n').split('\t')
        if len(p) >= 2 and p[0].strip().isdigit() and p[1].strip(): K[p[0].strip()] = p[1].strip()
    return K
def load_rows(fn):
    R = []
    for ln in open(fn, encoding='utf-8'):
        if ln.startswith('#') or '\t' not in ln: continue
        p = ln.rstrip('\n').split('\t'); R.append((p[0], p[1], p[-1].split()))
    return R
def strike(v, d):
    if v.endswith('-') or v.startswith('[') or len(v.replace('_', '')) <= d: return v + '.' + str(d)
    k = len(v); m = 0
    while m < d: k -= 1; m += (v[k] != '_')
    return v[:k].rstrip('_') + '~'
def decode_tokens(toks, K, tags=None):
    """toks: list of groups; tags: parallel list of labels. Returns [(tag, code, shown)] for the entries kept, in order."""
    tags = tags or [None] * len(toks)
    out = []; i = 0; n = len(toks)
    while i < n:
        t = toks[i]; tg = tags[i]
        if not t.isdigit():
            out.append((tg, t, ',' if t in SYM else '?')); i += 1; continue
        if t == '219': out.append((tg, t, '.')); i += 1; continue
        if t == '222': out.append((tg, t, '¶')); i += 1; continue
        c = int(t)
        if len(t) == 1: i += 1; continue                      # stray digit
        if isnull(t, K): i += 1; continue
        v = K.get(t, '[%s]' % t)
        if c >= 500 and i + 1 < n and len(toks[i + 1]) == 1 and toks[i + 1] in '123456789':
            out.append((tg, t + '.' + toks[i + 1], strike(v, int(toks[i + 1])))); i += 2; continue
        out.append((tg, t, v)); i += 1
    return out
def decode_rows(rows, K):
    toks = []; tags = []
    for s, l, g in rows:
        toks += g; tags += [(s, l)] * len(g)
    return decode_tokens(toks, K, tags)
if __name__ == '__main__':
    K = load_key(sys.argv[1]); R = load_rows(sys.argv[2])
    a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else len(R)
    cur = None; buf = []
    for tg, code, shown in decode_rows(R[a:b], K):
        if tg != cur:
            if buf: print(cur[0], cur[1], ' '.join(buf))
            cur, buf = tg, []
        buf.append(shown)
    if buf: print(cur[0], cur[1], ' '.join(buf))
