"""MQS-CMP-02: single held-out decode of TRANSCRIPTION_MQSCMP02 with frozen KEY_MORGAN v1.0 (adapted from MQS-CMP-01b decode_once_b.py, logic unchanged; Eng/duchess special cases removed).
python3 -I decode_once_b.py <key.tsv> <transcription.txt> [<ref.txt>]
Tokens: PUNCT dropped. A token of digits only, length > 1, is split greedily (3 digits, then 2) against key labels that are digit codes; else single digits.
Per unit: S = all its letters fall in matching blocks of the alignment with the reference; E = not; N = no value (UNK, UNK:*, UNR, label not in key, '?').
Nulls are listed and left out of the S/E/N base. Normalisation: lower case, letters only, j->i, v->u, y->i. Alignment: difflib.SequenceMatcher(autojunk=False),
run ONCE over the whole held-out block (H1-H5 joined in order) against the whole reference passage (ref label H), so no line cut is chosen by the grader.
Without a ref file it prints the decoded strings only.
"""
import sys, re, difflib
def norm(s): return re.sub('[^a-z]', '', s.lower()).replace('j','i').replace('v','u').replace('y','i')
key = {}
for row in open(sys.argv[1], encoding='utf-8'):
    if row.startswith('#') or row.startswith('label\t'): continue
    f = row.rstrip('\n').split('\t')
    if len(f) >= 2: key[f[0]] = f[1]
codes = sorted([k for k in key if k.isdigit()], key=len, reverse=True)
def split_digits(t):
    out = []; i = 0
    while i < len(t):
        for L in (3, 2):
            if t[i:i+L] in key and len(t[i:i+L]) == L and t[i:i+L].isdigit():
                out.append(t[i:i+L]); i += L; break
        else:
            out.append(t[i]); i += 1
    return out
def tokens(line):
    out = []
    for t in line.split():
        if t == 'PUNCT': continue
        if t.isdigit() and len(t) > 1: out += split_digits(t)
        else: out.append(t)
    return out
segs = {}
for row in open(sys.argv[2], encoding='utf-8'):
    m = re.match(r'(\w+): (.*)', row)
    if m and not row.startswith('#'): segs[m[1]] = tokens(m[2])
lines = list(segs)
segs['H'] = sum((segs[n] for n in lines), [])
refs = {}
if len(sys.argv) > 3:
    for row in open(sys.argv[3], encoding='utf-8'):
        m = re.match(r'(\w+): (.*)', row)
        if m and not row.startswith('#'): refs[m[1]] = m[2]
def value(t, ref_has_M=False):
    if t == 'UNR' or t.startswith('UNK'): return None
    v = key.get(t)
    if v is None or v == '?': return None
    if v == 'null': return ''


    return v
def decode(name):
    toks = segs[name]; vals = [value(t, ' M ' in f' {refs.get(name,"")} ') for t in toks]
    dec = ''; spans = []
    for v in vals:
        a = len(dec)
        if v: dec += norm(v)
        spans.append((a, len(dec)))
    return toks, vals, dec, spans
def grade(name):
    toks, vals, dec, spans = decode(name); refn = norm(refs[name])
    sm = difflib.SequenceMatcher(None, dec, refn, autojunk=False)
    ok = [False]*len(dec)
    for b in sm.get_matching_blocks():
        for i in range(b.a, b.a+b.size): ok[i] = True
    out = []; S=E=N=Z=0
    for t, v, (a, b) in zip(toks, vals, spans):
        if v is None: g='N'; N+=1
        elif v == '': g='-'; Z+=1
        elif all(ok[a:b]): g='S'; S+=1
        else: g='E'; E+=1
        out.append((t, v, g))
    return out, dec, refn, S, E, N, Z, sm.ratio()
if __name__ == '__main__':
    if not refs:
        for name in lines:
            toks, vals, dec, spans = decode(name)
            print(f'== {name}: {dec}')
        sys.exit()
    T = [0,0,0,0]
    for name in ['H']:
        out, dec, refn, S, E, N, Z, r = grade(name)
        base = S+E+N
        print(f'== {name}: units {len(out)}; S {S} E {E} N {N} (base {base}; S share {S/base:.1%}); nulls {Z}; ratio {r:.3f}')
        print('   decode : ' + ' '.join(f'{t}={"?" if v is None else (v or ".")}' for t, v, g in out))
        print('   string : ' + dec)
        print('   ref    : ' + refn)
        print('   grades : ' + ' '.join(g for t, v, g in out))
        for i, x in enumerate((S, E, N, Z)): T[i] += x
    S, E, N, Z = T
    print(f'## HELD-OUT H1-H5: S {S} E {E} N {N} = {S}/{S+E+N} = {S/(S+E+N):.1%} S; nulls {Z}')
    print(f'## of which valued units (S+E): {S}/{S+E} = {S/(S+E):.1%} S')
# AI-checked; no person has checked this by hand.
