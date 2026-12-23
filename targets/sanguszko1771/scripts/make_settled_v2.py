"""Settled transcription v2 of R7523 (19 Dec 2026): v1 (scripts/make_settled.py) plus the image re-check of the hole
words, listed in transcription/SETTLEMENT_R7523_v2.md. Same token indexing as v1 (every token of transcriber B's line,
carets and '?' included). New sign classes: [n2P] printed-4 form (B's own blind note "printed-4 form", n2_classes_B.tsv),
[n2K] long diagonal with a hooked cross-stroke (B's notes on C01 43 and C03 37), [n26] wide box with an inner stroke
(B's second choice in C11). A value of '' deletes the token. Writes transcription/R7523_settled_v2.txt."""
import re, os, csv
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
SETTLE = {('I33987 C09', 7): '{3/[n3]}',        # v1
          ('I33987 C01', 2): '[n20]',           # h-shape, as C08 token 2 (y)
          ('I33987 C01', 43): '[n2K]',          # long diagonal with hooked cross-stroke
          ('I33987 C02', 29): '[n8]',           # zeta: faint upper stroke under the gloss's y, dark descender below the line
          ('I33987 C03', 7): '[n26]',           # wide box with inner hooked stroke, not the square divided box
          ('I33987 C03', 16): '',               # right half (hook with end dot) of the delta-loop h at token 15
          ('I33987 C03', 32): '{[n1]/Q}',       # tall closed loop with a small head, no curled tail
          ('I33987 C03', 37): '[n2K]',          # as C01 43
          ('I33987 C07', 1): '[n2P]', ('I33987 C07', 19): '[n2P]',
          ('I33987 C10', 30): '[n2P]', ('I33987 C11', 23): '[n2P]',
          ('I33987 C07', 8): '{[n8]/3}',     # zeta: diagonal upstroke, one hump, long descender (not a two-bowl 3)
          ('I33987 C08', 23): '{[n2P]/[n19]}',  # open angle with a long stem below the line
          ('I33987 C09', 26): '{[n6]/O}',       # oval divided by a dark retouched vertical: the infinity sign's outline
          ('I33987 C11', 36): '{[n26]/[n13]}',  # wide box with a diagonal inside (B's second choice first)
          ('I33987 C12', 29): '[n20]',          # h-shape (y)
          ('I33987 C13', 8): '[n2C]'}           # closed 4 under the grey smear
out = ['# R7523 settled transcription v2 (scripts/make_settled_v2.py, 19 Dec 2026); v1 with the image re-check of',
       '# transcription/SETTLEMENT_R7523_v2.md; one line per cipher line of img33987']
for l in open(src, encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    lid, body = l.split(':', 1); body, com = (body.split('#', 1) + [''])[:2]
    toks = re.findall(r'\{[^}]*\}|\[[^\]]*\]|[^.\s]', body)
    new = []
    for i, t in enumerate(toks, 1):
        k = (lid.strip(), i)
        if k in SETTLE:
            t = SETTLE[k]
            if t == '': continue
        else:
            c = N2.get(k)
            if c in ('C', 'O', 'L'): t = t.replace('[n2]', '[n2%s]' % c, 1) if t.startswith('{') else ('[n2%s]' % c if t == '[n2]' else t)
            q = QC.get(k)
            if q == 'V': t = t.replace('Q', '[QV]')
        new.append(t)
    s = '.'.join(new).replace('.[^]', '[^]')
    out.append('%s: %s' % (lid.strip(), s))
open(os.path.join(H, 'R7523_settled_v2.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
