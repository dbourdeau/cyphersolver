"""Settled transcription of R7523 = blind reader B (transcription/transcription_R7523_B.txt) with the blind shape classes
applied ([n2] -> [n2C]/[n2O]/[n2L], Q -> Q (digit-9) / [QV] (centred stem)) and the main agent's settlement changes
listed in SETTLE (by line and token index, counting every token of B's line)."""
import re, os, csv, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.join(B, 'transcription')
src = os.path.join(H, 'transcription_R7523_B.txt')
def cls(fn):
    d = {}
    for r in csv.reader(open(os.path.join(H, fn)), delimiter='\t'):
        if not r or r[0].startswith(('#', 'line')): continue
        d[(r[0], int(r[1]))] = r[3]
    return d
N2 = cls('n2_classes_B.tsv'); QC = cls('q_classes_B.tsv')
SETTLE = {('I33987 C09', 7): '{3/[n3]}'}   # main agent's reading on the image (see SETTLEMENT_R7523.md)
out = ['# R7523 settled transcription v1 (scripts/make_settled.py); one line per cipher line of img33987; tokens as in',
       '# transcription_R7523_B.txt with blind shape classes applied and the settlement changes in SETTLEMENT_R7523.md']
for l in open(src, encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    lid, body = l.split(':', 1); body, com = (body.split('#', 1) + [''])[:2]
    toks = re.findall(r'\{[^}]*\}|\[[^\]]*\]|[^.\s]', body)
    new = []
    for i, t in enumerate(toks, 1):
        k = (lid.strip(), i)
        if k in SETTLE: t = SETTLE[k]
        c = N2.get(k)
        if c in ('C', 'O', 'L'): t = t.replace('[n2]', '[n2%s]' % c, 1) if t.startswith('{') else ('[n2%s]' % c if t == '[n2]' else t)
        q = QC.get(k)
        if q == 'V': t = t.replace('Q', '[QV]')
        new.append(t)
    s = '.'.join(new).replace('.[^]', '[^]')
    out.append('%s: %s' % (lid.strip(), s))
open(os.path.join(H, 'R7523_settled_v1.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
