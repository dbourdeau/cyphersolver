"""Decode the notices, compare each word with reading.txt, and count. Run from anywhere."""
import re, unicodedata, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
R = pathlib.Path(__file__).resolve().parent.parent
P = 'abcdefghijklmnopqrstuvxyz'                       # 25 letters, no w
DEC = {P[(i+6) % 25]: P[i] for i in range(25)}
def plain(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
def dec(w): return ''.join(DEC.get(c, c) for c in plain(w))
rows = [l.split('\t') for l in (R/'cipher.txt').read_text(encoding='utf-8').splitlines()]
read = dict(l.split('\t') for l in (R/'reading.txt').read_text(encoding='utf-8').splitlines())
tot = dict(firm=0, slip=0, proposed=0, number=0)
for date, ark, view, head, text in rows:
    c = re.findall(r'\w+', text); r = [w.strip('.') for w in read[date].split()]
    assert len(c) == len(r), (date, len(c), len(r))
    print(f'\n{date} {ark} {view} "{head}"')
    for a, b in zip(c, r):
        k = 'number' if a.isdigit() else 'slip' if b[0] == '[' else 'proposed' if b[0] == '{' else 'firm'
        d = dec(a); w = plain(b.strip('[]{}'))
        if k == 'firm': assert d == w, (a, d, w)
        tot[k] += 1
        print(f'  {a:14}{d:14}{b if k != "firm" else w:14}{"" if k == "firm" else k}')
print('\n', tot, 'words', sum(tot.values())-tot['number'])
