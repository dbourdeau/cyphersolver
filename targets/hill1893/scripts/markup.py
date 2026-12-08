"""markup.py lecture.txt align.tsv -> lecture balisée : mots issus du code entre ⟦⟧, {probable} -> [?mot], ‹irrésolu› -> [...]"""
import sys, re
lec = open(sys.argv[1]).read().strip()
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[2]) if l.strip()]
cls = [r[4] for r in rows if r[4] != 'del']      # une classe par mot de lecture, dans l'ordre
pat = re.compile(r"\{[^}]*\}|‹[^›]*›|[A-Za-z][A-Za-z'\-]*")
out = []; pos = 0; k = 0
for m in pat.finditer(lec):
    out.append(('sep', lec[pos:m.start()])); pos = m.end()
    tok = m.group(0)
    inner = tok[1:-1] if tok[0] in '{‹' else tok
    n = len(re.findall(r"[A-Za-z][A-Za-z'\-]*", inner)) or 1
    c = cls[k:k+n]; k += n
    code = any(x in ('code', '?') for x in c)
    if tok[0] == '{': w = '[?' + inner + ']'
    elif tok[0] == '‹': w = '[...]'; code = True
    else: w = tok
    out.append(('code' if code else 'clear', w))
out.append(('sep', lec[pos:]))
# fusion des séquences codées adjacentes (séparées par un simple espace)
s = ''; open_ = False
for i, (t, w) in enumerate(out):
    if t == 'code':
        if not open_: s += '⟦'; open_ = True
        s += w
    elif t == 'clear':
        if open_: s += '⟧'; open_ = False
        s += w
    else:
        nxt = next((x for x in out[i+1:] if x[0] != 'sep'), None)
        if open_ and not (w == ' ' and nxt and nxt[0] == 'code'): s += '⟧'; open_ = False
        s += w
if open_: s += '⟧'
print(s)
