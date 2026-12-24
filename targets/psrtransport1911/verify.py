"""Look every number up in key.tsv, write/compare decryption.txt, and compare it with the bold words of reading.md.
Standard library only.   python verify.py [--write]"""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
key = {}
for r in csv.DictReader((H/'key.tsv').open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    key[int(r['page']), int(r['line'])] = [c for c in r['text'].lower() if c.isalpha()]
out = []; letters = []
def look(p, n):
    a, b = map(int, n.split('/')); l = key.get((p, a), [])
    return l[b-1] if b <= len(l) else '?'
for part in re.split(r'(?m)^## ', (H/'transcription.txt').read_text(encoding='utf-8'))[1:]:
    p = int(re.search(r'page (\d+)', part.splitlines()[0])[1]); words = re.findall(r'\{([^}]*)\}', part)
    dec = [''.join(look(p, n) for n in w.split()) for w in words]
    out.append(f'# {part.splitlines()[0]}'); out += [f'{w}\t{d}' for w, d in zip(words, dec)]
    letters.append((p, words, dec))
text = '\n'.join(out)+'\n'
if '--write' in sys.argv: (H/'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
assert (H/'decryption.txt').read_text(encoding='utf-8') == text
read = re.split(r'(?m)^## .*$', (H/'reading.md').read_text(encoding='utf-8'))[1:]
norm = lambda s: ''.join(c for c in s.lower() if c.isalpha())
for (p, words, dec), r in zip(letters, read):
    r = re.sub(r'\*\*Х\*\* \(pardon\) \*\*инляндіей\*\*', '**Хинляндіей**', re.sub(r' \[[^\]]*\]', '', r))
    bold = norm(''.join(re.findall(r'\*\*(.+?)\*\*', r))); d = ''.join(dec)
    print(f'page {p}: {len(words)} words, {len(d)} numbers, no letter for {d.count("?")}; key output = bold text: {bold == d}')
    if bold != d:
        import difflib
        for g, a, b, c, e in difflib.SequenceMatcher(None, bold, d, autojunk=False).get_opcodes():
            if g != 'equal': print('   reading', repr(bold[a:b]), 'key', repr(d[c:e]), 'in', d[max(0, c-6):e+6])
    o = 25 if p == 10 else 10; wrong = ''.join(look(o, n) for w in words for n in w.split())
    print(f'   control, looked up on page {o} instead: {sum(a == b for a, b in zip(d, wrong))} of {len(d)} letters agree')
