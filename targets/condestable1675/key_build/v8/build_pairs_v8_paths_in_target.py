"""Key v8 alignment input (PROTOCOL_C11.md). Usage: python3 -I build_pairs_v8.py OUT.json
Training = key v7 pairs (pairs_v7.json) + the former held-out C9 (holdout_v9.txt / reference_v9.txt)
+ four letters transcribed in round 8 (lead/T*_cipher.tsv against lead/T*_translation.tsv).
Each new letter is split into passages at its clear stretches: cipher text in {braces} and the clear stretches of the
translation (in {braces} in T0130; given below by cut strings for the other three, because their translation files were
hashed before braces were added). Passage k of the cipher is paired with passage k of the translation.
Token rules as C9: '?'/'??'/'[lost]' dropped, doubt marks dropped, struck numerals dropped, j -> f, to -> 10, b -> 6,
'(' -> l, '#' -> sg_; marks written above a group (\\X/) dropped, except the caret insertion of 2411 p143 L1, kept in place.
Reference: lower case, accents and non-letters removed, v -> u, j -> i, V[uestra] E[xcelencia] -> ue, brackets kept as letters."""
import json, re, sys, unicodedata
L = 'training/'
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
    for l in open(fn if fn.startswith('/') else L + fn, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4: continue
        txt = f[3]
        if f[0] == '2411_p143' and f[1] == 'L' and f[2] == '1':
            txt = txt.replace('\\', '').replace('/', '')          # caret insertion kept in place
        txt = re.sub(r'\\[^/]*/', ' ', txt)                       # marks above a group dropped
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
def passages_from_cuts(text, cuts):
    """cuts: list of (start_after, end_before) strings, one per cipher passage, in order."""
    out = []
    for a, b in cuts:
        i = text.index(a) + len(a) if a else 0
        j = text.index(b, i) if b else len(text)
        out.append(text[i:j])
    return out
LETTERS = {
    'T0311': ('C0311 Mss/2411 no. 53, 11 Mar 1676, ff. 218r-220r / ff. 221r-222r', [
        ('unicam[en]te a V[uestra] E[xcelencia]', 'En quanto a negocios'),
        ('en lo tocante a', None)]),
    'T0715': ('C0715 Mss/2412 no. 24, 15 Jul 1676, ff. 158r-159r / ff. 156r-157r', [
        ('En quanto', 'P.D.'),
        ('P.D.', None)]),
    'T0701': ('C0701 Mss/2413 no. 18, 1 Jul 1676, ff. 59r-60r / ff. 57r-58r', [
        ('como devo.', 'He visto lo que'),
        ('me dize', 'Tambien partiran'),
        ('Tambien', None)]),
}
P = json.load(open('../v7/pairs_v7.json'))
P.append({'tokens': [x for x in open('../../verification/holdout_v9.txt').read().split() if x not in ('|', '?')],
          'plain': open('../../verification/reference_v9.txt').read().strip(), 'src': 'C0617 Mss/2411 no. 21 f. 83r-v / f. 81r (former held-out C9)'})
report = []
def t0311_cipher():
    # page order on the leaves: 220R (passage 1), 221L + 222R (passage 2); 221R is a separate leaf, the postscript
    # (its period translation is the P.D. on 224R, T0311_translation_pd.tsv)
    rows = [l for l in open(L + 'T0311_cipher.tsv', encoding='utf-8')]
    pd = [l for l in rows if l.startswith('2411_p221\tR')]
    rest = [l for l in rows if not l.startswith('2411_p221\tR')]
    import os; RO = os.path.abspath('t0311_reordered.tsv'); open(RO, 'w').write(''.join(rest + ['x\tx\t0\t{P.D.}\n'] + pd))
    return cipher_passages(RO)
for key, (src, cuts) in LETTERS.items():
    if key == 'T0311':
        cps = t0311_cipher()
        tps = passages_from_cuts(translation(key + '_translation.tsv'), cuts) + [translation('T0311_translation_pd.tsv').replace('P.D.', '', 1)]
    else:
        cps = cipher_passages(key + '_cipher.tsv')
        tps = passages_from_cuts(translation(key + '_translation.tsv'), cuts)
    assert len(cps) == len(tps), (key, len(cps), len(tps))
    for k, (c, t) in enumerate(zip(cps, tps)):
        P.append({'tokens': c, 'plain': norm(t), 'src': f'{src} passage {k + 1}'})
        report.append((key, k + 1, len(c), len(norm(t)), t[:40].strip(), t[-40:].strip()))
cps = cipher_passages('T0130_cipher.tsv')
tps = [x for x in re.split(r'\{[^}]*\}', translation('T0130_translation.tsv')) if norm(x)]
assert len(cps) == len(tps), ('T0130', len(cps), len(tps))
for k, (c, t) in enumerate(zip(cps, tps)):
    P.append({'tokens': c, 'plain': norm(t), 'src': f'C0130 Mss/2411 no. 36, 30 Jan 1676, ff. 139r-143v / ff. 135r-138r passage {k + 1}'})
    report.append(('T0130', k + 1, len(c), len(norm(t)), t[:40].strip(), t[-40:].strip()))
json.dump(P, open(sys.argv[1], 'w'))
for r in report: print(*r, sep=' | ')
print('pairs', len(P), 'tokens', sum(len(p['tokens']) for p in P), 'letters', sum(len(p['plain']) for p in P))
