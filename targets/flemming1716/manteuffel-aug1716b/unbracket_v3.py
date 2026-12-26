"""unbracket_v3.py doc [...]: remove the square brackets of reading/<doc>.md that key v3 (decryption_v3/) now explains:
a stretch of plain letters equal to the bracket's content, an empty stretch for [.], or a code that key v3 names
(written then as its hyphenated name). Run from this folder, then python3 count_strict.py. Prints each change."""
import re, sys
from pathlib import Path
import count_strict as C
NAMES = {v: k for k, v in C.CODES.items() if k not in ('confédérés', 'V.E', 'les-confédérés,')}
for doc in sys.argv[1:]:
    dec = {}
    for l in (C.H / 'decryption_v3' / f'{doc}.txt').read_text(encoding='utf-8').splitlines():
        rn, _, t = l.split(' | ', 2); dec[rn] = dec.get(rn, '') + t.strip()
    p = C.H / 'reading' / f'{doc}.md'; out = []
    for line in p.read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d+)\.\s.*?⟦(.*)⟧', line)
        if not m:
            out.append(line); continue
        rn, ciph = m.groups(); target = C.dnorm(dec[rn])
        pat, labels = [], []
        for tok in re.findall(r'\[[^\]]*\]|[^\[\]]+', ciph):
            if tok.startswith('['): pat.append('(.*?)'); labels.append(tok)
            else: pat.append(C.pattern(tok))
        mm = re.fullmatch(''.join(pat), target, flags=re.S)
        if not mm:
            out.append(line); print('#nomatch', doc, rn); continue
        res, pos = '', 0
        for i, lab in enumerate(labels, 1):
            span, content = mm.group(i), lab[1:-1]
            rep = None
            if content == '.' and span == '': rep = ''
            elif span and not re.search(r'[\[<]', span) and C.norm(content.lstrip('?')) == span: rep = content.lstrip('?')
            elif re.fullmatch(r'<[^>]*>', span or '') and span[1:-1] in NAMES and re.fullmatch(r'\d+', content): rep = NAMES[span[1:-1]]
            k = ciph.index(lab, pos); res += ciph[pos:k] + (lab if rep is None else rep); pos = k + len(lab)
            if rep is not None: print(doc, rn, lab, '->', repr(rep))
        res += ciph[pos:]
        out.append(line.replace('⟦' + ciph + '⟧', '⟦' + res + '⟧'))
    p.write_text('\n'.join(out) + '\n', encoding='utf-8')
