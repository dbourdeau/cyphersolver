"""Key v5 alignment input for monterrey1675 = key_build/pairs_v4.json (copied to v5/) + the two cipher stretches of
Monterrey's letter of 10 Apr 1675 (Mss/2414 f. 171r l.12-25 and f. 171v l.1-20; settled file 0410_cipher_settled.tsv)
against the translation of the time (f. 168r l.12-21 from "lo auenturados", f. 168v l.3 from "mas para" to l.17;
reader Z's transcription helper/Z_0410_translation.tsv, checked by the lead reader on the image). Normalisation as
build_pairs_v4.py. Naming: reader Z writes the p-shaped letter as p (pem, por, po, pim); the series' transcriptions
write the same shape as g (gem, go, ...), so p -> g in cipher syllables. Struck groups (#struck, ~) are dropped; groups
lost at the gutter become unique tokens LOST_n. Usage: python3 -I build_pairs_v5.py OUTDIR"""
import json, os, re, sys, unicodedata
def norm(s):
    s = re.sub(r'\[struck through:[^\]]*\]', '', s); s = re.sub(r'\[Ministros circled\]', '', s)
    s = re.sub(r'\[\.\.+\]', '', s)
    s = re.sub(r'V\[uestra\]\s*E\[xcelencia\]', ' ue ', s)
    s = s.replace('[', '').replace(']', '').replace('?', '').lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
nlost = 0
def prep(t):
    global nlost
    if t in ('.', ',', '=', '-', '.?', ',?') or t.startswith('#struck') or t.startswith('~') and t != '~z': return None
    t = t.replace('?', '') if t != '??' else t
    if t in ('[lost]', '??', ''): nlost += 1; return f'LOST_10{nlost}'
    if t == '0': t = 'o'
    if re.fullmatch(r'p[a-z]+', t): t = 'g' + t[1:]
    return t.replace('#', 'sg_')
def toks(img, a, b):
    out = []
    for l in open('0410_cipher_settled.tsv', encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or f[0] != img or not f[2].isdigit() or not a <= int(f[2]) <= b: continue
        for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
            if t.startswith('{'): continue
            p = prep(t)
            if p: out.append(p)
    return out
TR = {}
for l in open('../helper/Z_0410_translation.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 4 and f[2].isdigit() and f[1] in ('R' if f[0] == '171' else 'L'): TR[(f[0], int(f[2]))] = f[3]
def text(img, a, b, start=None):
    s = ' '.join(TR[(img, i)] for i in range(a, b + 1))
    s = s.replace('= ', '').replace('=', '')
    if start: s = s[s.index(start):]
    return norm(s)
pairs = json.load(open('v5/pairs_v4.json'))
p1 = {'tokens': toks('174', 12, 25), 'plain': text('171', 12, 21, 'lo auenturados'), 'src': '0410 f.171r l.12-25 / f.168r'}
p2 = {'tokens': toks('175', 1, 20), 'plain': text('172', 3, 17, 'mas para'), 'src': '0410 f.171v l.1-20 / f.168v'}
pairs += [p1, p2]
os.makedirs(sys.argv[1], exist_ok=True)
json.dump(pairs, open(os.path.join(sys.argv[1], 'pairs_v5.json'), 'w'))
for p in (p1, p2): print(p['src'], len(p['tokens']), len(p['plain']), p['plain'][:80], ' '.join(p['tokens'][:12]))
