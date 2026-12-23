"""Key v9 alignment input (PROTOCOL_C12.md). Usage: python3 -I build_pairs_v9.py OUT.json
Training = key v8 pairs (pairs_v8.json) + the former held-out C11 (holdout_v11.txt / reference_v11.txt) + two letters transcribed
in round 8 for key v9: 26 Feb 1676 (Mss/2411 no. 2) and 29 Jul 1676 (Mss/2412 no. 88), each cipher file hashed before its
translation was opened. Passages are split at the clear stretches ({braces}) of both files; passage k of the cipher is paired with
passage k of the translation. Token and text rules as build_pairs_v8.py."""
import json, re, sys, unicodedata
L = '../../lead/'
def norm(s):
    s = re.sub(r'\[\.\.+\]', '', s)
    s = re.sub(r'V\[uestra\]\s*E\[xcelencia\]', ' ue ', s)
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
def prep(t):
    if t in ('.', ',', ':', '=', '-', "'") or (t.startswith('~') and t[1:].isdigit()): return None
    if t in ('[lost]', '??', '?'): return None
    t = t.rstrip('?')
    if not t: return None
    t = {'j': 'f', 'to': '10', 'b': '6', '#paren': 'l', '(': 'l'}.get(t, t)
    return t.replace('#', 'sg_')
def cipher_passages(fn):
    out, cur = [], []
    for l in open(L + fn, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4: continue
        txt = re.sub(r'\\[^/]*/', ' ', f[3])     # marks above a group (thousands marks over figures) dropped
        for t in re.findall(r'\{[^}]*\}|\S+', txt):
            if t.startswith('{'):
                if cur: out.append(cur); cur = []
                continue
            p = prep(t)
            if p: cur.append(p)
    if cur: out.append(cur)
    return out
def translation(fn):
    return ' '.join(l.rstrip('\n').split('\t')[3] for l in open(L + fn, encoding='utf-8') if l.count('\t') >= 3)
P = json.load(open('pairs_v8.json'))
P.append({'tokens': [x for x in open('holdout_v11.txt').read().split() if x not in ('|', '?')],
          'plain': open('reference_v11.txt').read().strip(), 'src': 'C0310 Mss/2414 no. 160 (former held-out C11)'})
for key, src in [('T0226', 'C0226 Mss/2411 no. 2, 26 Feb 1676'), ('T0729', 'C0729 Mss/2412 no. 88, 29 Jul 1676')]:
    cps = cipher_passages(key + '_cipher.tsv')
    tps = [x for x in re.split(r'\{[^}]*\}', translation(key + '_translation.tsv')) if norm(x)]
    assert len(cps) == len(tps), (key, len(cps), len(tps))
    for k, (c, t) in enumerate(zip(cps, tps)):
        P.append({'tokens': c, 'plain': norm(t), 'src': f'{src} passage {k + 1}'})
        print(key, k + 1, len(c), len(norm(t)), t[:40].strip(), '|', t[-40:].strip())
json.dump(P, open(sys.argv[1], 'w'))
print('pairs', len(P), 'tokens', sum(len(p['tokens']) for p in P), 'letters', sum(len(p['plain']) for p in P))
