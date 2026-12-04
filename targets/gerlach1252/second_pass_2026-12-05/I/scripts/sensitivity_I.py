"""sensitivity_I.py: words read in the frozen count (reading_I_pass2_body_corr.md, the corrected count) that rest on a class of image calls. For each class,
the changed rows of IMAGE_CHECK_I.tsv in that class are set back to the first-pass label, the transcription is rebuilt (apply_I.py
logic, in tmp/), decoded with key_v3.1, and every read word of the body is looked for in the decode of its line + next line (+ the
next page's first line at a page end), as in the recount. A read word no longer found rests on that class. Classes: moderate
(every *changed-moderate row), de (ARW -> SIG SEVEN), k (-> OAR), x (-> 4X), z (-> EPS), q (QQ rows), p (-> SEVENX)."""
import re, subprocess, collections, sys
W = '/home/claude/gsp/I'
NL = {',', '=', ';', ':', '.', '#'}
R = [l.rstrip('\n').split('\t') for l in open(f'{W}/IMAGE_CHECK_I.tsv')][1:]
UNK = {(f[0], f[1]): f[3] for f in (l.rstrip('\n').split('\t') for l in open(f'{W}/IMAGE_CHECK_I_unknown.tsv').readlines()[1:] if l.strip())}
rows = [l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv')]
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
def build(skip):
    plan = collections.defaultdict(dict)
    for r in R:
        new = r[3] if skip(r) else r[4]
        plan[(r[0], r[1])][int(r[2])] = new
    out = [rows[0]]
    for r0 in rows[1:]:
        r = r0 + [''] * (5 - len(r0)); ch = plan.get((r[0], r[1]), {}); toks, k = [], 0
        for t in r[2].split():
            if (t.startswith('[...') or t == '#') and (r[0], r[1]) in UNK:
                n = UNK[(r[0], r[1])]
                if n != '-': toks += n.split()
                continue
            if t in NL or t.startswith('{') or t.startswith('['): toks.append(t); continue
            if k in ch:
                if ch[k] != '-': toks += ch[k].split()
            else: toks.append(t)
            k += 1
        out.append(r[:2] + [' '.join(toks)] + r[3:5])
    open(f'{W}/tmp/sens_blind.tsv', 'w').write('\n'.join('\t'.join(x) for x in out) + '\n')
    subprocess.run(['python3', '-I', f'{W}/key_v3_1/decode_v3.py', 'I', f'{W}/tmp/sens_blind.tsv', f'{W}/tmp/sens_dec.tsv'], capture_output=True, check=True)
    dec = {}
    for l in open(f'{W}/tmp/sens_dec.tsv').read().split('\n')[1:]:
        f = l.split('\t')
        if len(f) >= 3: dec[(f[0], int(f[1][1:]))] = f[2]
    return dec
body = open(f'{W}/reading_I_pass2_body_corr.md').read()
last = collections.defaultdict(int)
for p, l in [(m.group(1), int(m.group(2))) for m in re.finditer(r"^`(\d+)\.(\d+)`", body, re.M)]: last[p] = max(last[p], l)
def lost(dec):
    res = []
    for m in re.finditer(r"^`(\d+)\.(\d+)` (.*?)\s*$", body, re.M):
        p, ln, t = m.group(1), int(m.group(2)), m.group(3)
        if t.startswith('(word continued'): continue
        here = norm(dec.get((p, ln), '')) + norm(dec.get((p, ln + 1), ''))
        if ln == last[p]: here += norm(dec.get((str(int(p) + 1), 1), ''))
        for w in re.sub(r"\{[^}]*\}", "", t).split():
            if w.startswith('<') or w.endswith('?') or w == '[?]': continue
            if norm(w) not in here: res.append(f'{p}.{ln:02d} {w}')
    return res
CL = {'baseline': lambda r: False,
      'moderate': lambda r: r[5].endswith('changed-moderate'),
      'de': lambda r: 'changed' in r[5] and r[3].rstrip('?') == 'ARW' and r[4] == 'SIG SEVEN',
      'k': lambda r: 'changed' in r[5] and r[4] == 'OAR',
      'x': lambda r: 'changed' in r[5] and (r[4] == '4X' or (r[3].rstrip('?') == 'SEVEN' and r[4] == '-')),
      'z': lambda r: 'changed' in r[5] and r[4] == 'EPS',
      'p': lambda r: 'changed' in r[5] and r[4] == 'SEVENX'}
for name, f in CL.items():
    n = sum(1 for r in R if f(r)); L = lost(build(f))
    print(f'{name}\trows {n}\twords lost {len(L)}\t' + ', '.join(L))
