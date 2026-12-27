"""count_strict.py [doc ...]: check reading/<doc>.md against decryption_v3/<doc>.txt (key v3; decryption/ keeps the frozen key v1 output) and count cipher words and holes.

Same rules as targets/flemming1716/scripts/check_reading.py and count.py: inside the cipher marks, unmarked letters must
equal the unedited decryption letters (accents, case, apostrophes dropped; j=i, v=u); key code names (Ilgen,
confédérés, Pologne) must stand where the decryption has that code; anything in square brackets is a marked departure
and may stand for any stretch. A word is a hole if it carries a square-bracket mark.
"""
import re, sys, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent
CODES = {'les-confédérés': 'les confédérés', 'confédérés': 'les confédérés', 'Pologne': 'Pologne', 'Ilgen': 'Ilgen',
         'le-Roi-de-Prusse': 'le Roi de Prusse', 'la-Reine': 'la Reine',
         # key v2 and v3 codes with a contemporary clear witness
         'le-Czar': 'le Czar', 'Russiens': 'Russiens', 'le-Roi-mon-maître': 'le Roi mon maître', 'la-cour-de-Prusse': 'la cour de Prusse',
         'Kniphausen': 'Kniphausen', 'V.E.': 'V.E.', 'V.E': 'V.E.', 'Courlande': 'Courlande', 'les-confédérés,': 'les confédérés'}
def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s).replace('j', 'i').replace('v', 'u').replace('w', 'u')
def pattern(cipher):
    out = []
    for tok in re.findall(r'\[[^\]]*\]|[^\s\[\]]+', cipher):
        if tok.startswith('['): out.append('.*?'); continue
        w = tok.strip('.,;:!?()«»"\'')
        if w in CODES: out.append(re.escape('<%s>' % CODES[w])); continue
        out.append(re.escape(norm(tok)))
    return ''.join(out)
def dnorm(text):
    parts = re.findall(r'\[[^\]]*\]|[^\[]+', text)
    o = []
    for p in parts:
        if p.startswith('['):
            n = p[1:-1]; o.append('<%s>' % n if n in CODES.values() else p)
        else: o.append(p.replace('v', 'u').replace('w', 'u'))
    return ''.join(o)
tot_w = tot_h = 0; ok = True
DOCS = sys.argv[1:] or ['03-0321', '03-0356', '03-0363', '03-0368', '03-0377']
for u in DOCS:
    dec = {}
    for l in (H / 'decryption_v3' / f'{u}.txt').read_text(encoding='utf-8').splitlines():
        rn, _, t = l.split(' | ', 2); dec[rn] = dec.get(rn, '') + t.strip()
    body = (H / 'reading' / f'{u}.md').read_text(encoding='utf-8').split('## Reading', 1)[1]
    W = Hh = 0
    for line in body.splitlines():
        m = re.match(r'(\d+)\.\s.*?⟦(.*)⟧', line)
        if not m: continue
        rn, ciph = m.groups()
        good = re.fullmatch(pattern(ciph), dnorm(dec[rn])) is not None
        if not good: ok = False; print(u, 'run', rn, 'FAILS: reading', pattern(ciph), '| decode', dnorm(dec[rn]))
        seg = re.sub(r'\[([^\]]*)\]', lambda mm: '[' + mm.group(1).replace(' ', '_') + ']', ciph)
        for w in seg.split():
            if not re.search(r'[^\W_]|\[', w): continue
            W += 1; Hh += '[' in w
    print(f'{u}\tcipher_words {W}\tholes {Hh}\tread {W-Hh}\tshare {(W-Hh)/W:.3f}')
    tot_w += W; tot_h += Hh
print(f'ALL\tcipher_words {tot_w}\tholes {tot_h}\tread {tot_w-tot_h}\tshare {(tot_w-tot_h)/tot_w:.3f}\tchecks {"ok" if ok else "FAIL"}')
