"""Look every number up in key.tsv, write/compare decryption.txt, and compare it with the bold words of reading.md.
Standard library only.   python verify.py [--write]"""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
key = {}
for r in csv.DictReader((H/'key.tsv').open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    key[r['page'], int(r['line'])] = [c for c in r['text'].lower() if c.isalpha()]
out = []; letters = []
def look(p, n):
    if '?' in n: return '?'
    a, b = map(int, n.split('/')); l = key.get((p, a), [])
    return l[b-1] if b <= len(l) else '?'
for part in re.split(r'(?m)^## ', (H/'transcription.txt').read_text(encoding='utf-8'))[1:]:
    p = re.search(r'page (M?\d+)', part.splitlines()[0])[1]; words = re.findall(r'\{([^}]*)\}', part)
    dec = [''.join(look(p, n) for n in w.split()) for w in words]
    out.append(f'# {part.splitlines()[0]}'); out += [f'{w}\t{d}' for w, d in zip(words, dec)]
    letters.append((p, words, dec))
text = '\n'.join(out)+'\n'
if '--write' in sys.argv: (H/'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
assert (H/'decryption.txt').read_text(encoding='utf-8') == text
read = re.split(r'(?m)^## .*$', (H/'reading.md').read_text(encoding='utf-8'))[1:]
norm = lambda s: ''.join(c for c in s.lower() if c.isalpha())
OTHER = {'10': '25', '25': '10', '6': '8', '8': '6', '26': '31', '31': '26', 'M16': 'M21', 'M21': 'M16', 'M10': 'M16'}
for k, ((p, words, dec), r) in enumerate(zip(letters, read)):
    if k < 2: r = re.sub(r'\*\*Х\*\* \(pardon\) \*\*инляндіей\*\*', '**Хинляндіей**', re.sub(r' \[[^\]]*\]', '', r))
    bold = norm(''.join(re.findall(r'\*\*(.+?)\*\*', r))); d = ''.join(dec)
    print(f'page {p}: {len(words)} words, {len(d)} numbers, no letter for {d.count("?")}; key output = bold text: {bold == d}')
    if bold != d:
        import difflib
        for g, a, b, c, e in difflib.SequenceMatcher(None, bold, d, autojunk=False).get_opcodes():
            if g != 'equal': print('   reading', repr(bold[a:b]), 'key', repr(d[c:e]), 'in', d[max(0, c-6):e+6])
    o = OTHER[p]; wrong = ''.join(look(o, n) for w in words for n in w.split())
    print(f'   control, looked up on page {o} instead: {sum(a == b for a, b in zip(d, wrong))} of {len(d)} letters agree')
