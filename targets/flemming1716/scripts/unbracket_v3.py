"""unbracket_v3.py doc [...]: remove the square brackets of reading/<doc>.md that key v3 now explains.

A bracket is removed only when the stretch of decryption/<doc>.txt (key v3) that it covers is plain letters equal to its
content (accents, case, j/i, u/v/w aside), or is empty and the bracket is [.] (a group that is now a null).
Run from targets/flemming1716/; then run scripts/check_reading.py. Prints each change."""
import re, sys
from pathlib import Path
sys.path.insert(0, 'scripts'); import check_reading as C
for doc in sys.argv[1:]:
    p = Path('reading') / (doc + '.md'); dec = C.decryption(doc); out = []
    for line in p.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\d+(?:\+\d+)*)\.\s', line)
        if not m or '⟦' not in line:
            out.append(line); continue
        target = C.dnorm(''.join(dec[r] for r in m.group(1).split('+')))
        segs = re.findall(r'⟦([^⟧]*)⟧', line)
        cipher = ' '.join(segs)
        pat, labels = [], []
        for x in re.findall(r'\[[^\]]*\]|[^\[\]]+', cipher):
            if x.startswith('['):
                pat.append('(.*?)'); labels.append(x)
            else:
                pat.append(C.pattern(x))
        mm = re.fullmatch(''.join(pat), target, flags=re.S)
        if not mm:
            out.append(line); print('#nomatch', doc, m.group(1)); continue
        new = cipher; fixes = []
        for i, lab in enumerate(labels, 1):
            span = mm.group(i); content = lab[1:-1]
            plain = span and not re.search(r'[\[<]', span)
            if (content == '.' and span == '') or (plain and C.norm(content) == span.replace('w', 'u')):
                fixes.append((lab, '' if content == '.' else content))
        # apply fixes left to right on the cipher text
        pos = 0; res = ''
        for lab, rep in fixes:
            k = new.index(lab, pos); res += new[pos:k] + rep; pos = k + len(lab)
            print(doc, m.group(1), lab, '->', repr(rep))
        res += new[pos:]
        if fixes:
            parts = res.split(' ') if len(segs) == 1 else None
            if len(segs) == 1:
                line = line.replace('⟦' + segs[0] + '⟧', '⟦' + res + '⟧')
            else:
                print('#multi-segment line left as is', doc, m.group(1))
        out.append(line)
    p.write_text('\n'.join(out) + '\n', encoding='utf-8')
