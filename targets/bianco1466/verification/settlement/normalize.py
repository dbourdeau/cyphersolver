"""normalize.py B1 B2 outdir : bring both blind transcriptions to one token convention (rules fixed before comparison):
- drop clear text: B2 <clear>..</clear>; B1 plain-script stretches listed in CLEAR_B1 (from B1's own notes);
- B2 'X+' (crossing tail after a body) -> 'X 4'; B2 'X {eq}' -> 'X=' ; B2 '{double-slash}' -> '{double-stroke}';
- '?|alt' kept as first choice, alternatives recorded separately."""
import sys, re, json
b1, b2, out = sys.argv[1:4]
CLEAR_B1 = {'R01_1': 'all', 'R01_2': 'upto:e', 'V06_3': 'after:.', 'V07_1': 'all', 'V07_2': 'all', 'V07_3': 'all'}
def load(p):
    d = {}
    for line in open(p, encoding='utf-8'):
        if ':' in line:
            k, v = line.split(':', 1); d[k.strip()] = v.strip()
    return d
def toks(s):
    return [t for t in s.split() if t]
def norm2(s):
    s = re.sub(r'<clear>.*?</clear>', ' ', s)
    out = []
    for t in toks(s):
        alt = ''
        if '|' in t: t, alt = t.split('|', 1)
        q = t.endswith('?'); t = t.rstrip('?')
        if t == '{eq}' and out: out[-1] = (out[-1][0] + '=', out[-1][1], out[-1][2]); continue
        if t == '{double-slash}': t = '{double-stroke}'
        m = re.match(r"^([a-z0-9#]+[\^=_'\",~o°]*)\+$", t)
        if m and t not in ('+',):
            out.append((m.group(1), q, alt)); out.append(('4', False, '')); continue
        out.append((t, q, alt))
    return out
def norm1(k, s):
    tl = toks(s); rule = CLEAR_B1.get(k)
    if rule == 'all': tl = []
    elif rule == 'upto:e': tl = tl[tl.index('e', tl.index('p_')) + 1:]
    elif rule == 'after:.': tl = tl[:tl.index('.') + 1]
    out = []
    for t in tl:
        alt = ''
        if '|' in t: t, alt = t.split('|', 1)
        q = t.endswith('?'); t = t.rstrip('?')
        out.append((t, q, alt))
    return out
A, B = load(b1), load(b2)
res = {k: {'B1': norm1(k, A[k]), 'B2': norm2(B[k])} for k in A}
json.dump(res, open(out + '/normalized.json', 'w'), ensure_ascii=False, indent=0)
print(sum(len(v['B1']) for v in res.values()), sum(len(v['B2']) for v in res.values()))
