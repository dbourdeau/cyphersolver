"""Compare the two copies of the sixteen sheets: transcription.txt (issue #4752) and second_copy_sheets.txt.
g and q are counted as one letter, because the clerk draws them alike.   python compare_copies.py"""
import difflib, pathlib, re
D = pathlib.Path(__file__).resolve().parent
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (D / 'key.tsv').read_text(encoding='utf8').splitlines()[1:]}
a, sheet = '', []
for l in (D / 'transcription.txt').read_text(encoding='utf8').splitlines():
    m = re.match(r'(S\d\d)\t(.*)', l)
    if m:
        t = ''.join(c for g in re.findall(r'\{([^}]*)\}', m[2]) for c in g if c.isalpha())
        a += t
        sheet += [m[1]] * len(t)
b = ''.join(c for l in (D / 'second_copy_sheets.txt').read_text(encoding='utf8').splitlines() if l[:1] != '#' for c in l if c.isalpha())
a, b = a.replace('g', 'q'), b.replace('g', 'q')
dec = lambda s: ''.join(KEY[c] for c in s)
ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
same = sum(i2 - i1 for o, i1, i2, j1, j2 in ops if o == 'equal')
print(f'first copy {len(a)} letters, second copy {len(b)}; {same} the same ({same / len(a):.1%} of the first)')
for o, i1, i2, j1, j2 in ops:
    if o != 'equal':
        print(f'{sheet[min(i1, len(sheet) - 1)]}  first {a[i1:i2] or "-":6} = {dec(a[i1:i2]) or "-":6}  second {b[j1:j2] or "-":10} = {dec(b[j1:j2]) or "-":10}  after ...{dec(a[max(0, i1 - 10):i1])}')
