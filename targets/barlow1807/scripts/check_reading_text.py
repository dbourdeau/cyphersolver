"""Does reading_2026-12-26.md say exactly what the word-by-word reading says? Compares the letters in order (word breaks and the
clerk's stops ignored) and the bold words with the words marked as "letter changed". usage: python scripts/check_reading_text.py"""
import difflib, importlib.util, re, sys
sp = importlib.util.spec_from_file_location('c', 'scripts/check_2026-12-26.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
CODES = {'4990': 'india', '5650': 'british', '4087': 'english', '5089': 'bengal', '4845': 'fortwilliam', '4600': 'european'}
A = []; ch = []
for p in m.PAGES:
    rd = iter(open(f'reading_2026-12-26/r{p}.txt', encoding='utf8').read().split())
    for k, v in m.load(p):
        r = v if k == 'P' else next(rd)
        if r == '-': continue
        if re.fullmatch(r'\[\d{4}\]', r): A.append(CODES[r[1:-1]]); continue
        w = re.sub(r'\{[^>]*>([a-z]*)\}', r'\1', r).replace('[', '').replace(']', '').replace('_', '').lower(); A.append(w)
        if k == 'C' and re.search(r'\{[a-z?]+>[a-z]+\}', r): ch.append(w)
# clear words corrected from the image, 26 Dec 2026 (they are not in the word count of check_2026-12-26.py)
i = A.index('come'); assert A[i - 1] == 'stated'; A[i] = 'some'
i = A.index('d'); assert A[i - 1] == 'spirit'; A[i] = 'of'
i = next(i for i in range(len(A)) if A[i - 1:i + 2] == ['it', 'that', 'main']); A.insert(i, 'and')
A = A[next(i for i, w in enumerate(A) if w == 'having'):]
t = open('reading_2026-12-26.md', encoding='utf8').read(); t = t[t.index('<!-- text -->') + 13:t.index('<!-- end -->')]
bold = [b.lower() for b in re.findall(r'\*\*([^*]+)\*\*', t)]
f = lambda s: s.lower().replace('v', 'u').replace('j', 'i')
a = f(''.join(A)); b = f(''.join(re.findall('[A-Za-z]+', t))); bad = 0
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op != 'equal': bad += 1; print(op, 'reading files:', a[max(0, i1 - 15):i2 + 10], '| text:', b[max(0, j1 - 15):j2 + 10])
if [f(x) for x in ch] != [f(x) for x in bold]: bad += 1; print('changed', ch, '\nbold   ', bold)
print('differences', bad, '; words in the text', len(re.findall('[A-Za-z]+', t))); sys.exit(bool(bad))
