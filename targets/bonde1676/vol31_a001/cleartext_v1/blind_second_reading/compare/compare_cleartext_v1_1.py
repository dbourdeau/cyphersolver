# compare_cleartext_v1_1.py: character-by-character agreement of two diplomatic transcriptions of the a001 clear text.
# v1.1 (11 Dec 2026) over v1.0: also strips "PSnn " line numbers and any leading [editorial label] that contains a
#   letter-led editorial label (e.g. "[receipt note, top edge]", "[catchword]"), reads only the text between the
#   first page marker and the doubt list, so the two readers' label wording is not counted; adds a figure for the
#   sentences either side of the cipher (page 1 lines 05-11 and 15-17).
# usage: python3 -I compare_cleartext_v1_1.py FIRST.txt SECOND.txt
# Agreement = matching characters (difflib alignment, autojunk off) over each text's length.
#   "as written": case, punctuation and bracket marks kept, whitespace collapsed.
#   "letters only": a-z plus å ä ö ü é, case folded; brackets, '?', punctuation and spaces dropped.
import sys, re, difflib
def lines(p):
    page, out = 0, []
    for ln in open(p, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('=== DOUBT') or ln.startswith('# Doubts'): break
        if ln.startswith('=='):
            page += 1; continue
        if page == 0 or not ln.strip() or ln.lstrip().startswith('#'): continue
        m = re.match(r'^\s*(?:PS)?(\d{2})\s', ln)
        num = int(m.group(1)) if m and not ln.lstrip().startswith('PS') else None
        ln = re.sub(r'^\s*(?:PS)?\d{2}\s', '', ln)
        while True:
            n = re.sub(r'^\s*\[[A-Za-z][A-Za-z ,./:]*\]\s*', '', ln)
            if n == ln: break
            ln = n
        ln = re.sub(r'\{CIPHER[^}]*\}', '', ln)
        out.append((page, num, ln.strip()))
    return out
def text(ls, letters, sel=None):
    t = ' '.join(l for p, n, l in ls if sel is None or (p == 1 and n is not None and sel(n)))
    t = re.sub(r'\s+', ' ', t).strip()
    if letters: t = re.sub(r'[^a-zåäöüéA-ZÅÄÖÜÉ]', '', t).lower()
    return t
A, B = lines(sys.argv[1]), lines(sys.argv[2])
adj = lambda n: 5 <= n <= 11 or 15 <= n <= 17
for scope, sel in (('whole letter', None), ('sentences either side of the cipher (p.1 ll.05-11, 15-17)', adj)):
    for lab, L in (('as written', False), ('letters only, case folded', True)):
        x, y = text(A, L, sel), text(B, L, sel)
        sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
        m = sum(b.size for b in sm.get_matching_blocks())
        print(f"{scope} | {lab}: matching {m}; first reader {m}/{len(x)} = {100*m/len(x):.2f}%; second reader {m}/{len(y)} = {100*m/len(y):.2f}%")
        if L and sel is None:
            pass
x, y = text(A, False), text(B, False)
sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
print("differences, whole letter, as written (first -> second):")
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != 'equal':
        print(f"  {op:7s} @{i1}: ...{x[max(0,i1-10):i1]}[{x[i1:i2]}|{y[j1:j2]}]{x[i2:i2+10]}...")
