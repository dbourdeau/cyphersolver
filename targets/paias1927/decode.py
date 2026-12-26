"""Look up every code group of transcription.txt in key.tsv, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, and test the page rule on every row of key.tsv"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
R = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if not l.startswith('#')][1:]
K = {r[0]: r[3] for r in R}
rule = lambda g: ((lambda n: n - 287 if n <= 405 else 644 - n)(int(g[1:4])), int(g[4] + g[0]))
n = []
def f(m):
    n.append(m[1]); return '<' + K[m[1]] + '>'
lines = [re.sub(r'\b(\d{5})\b', f, l) for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
text = '# Entries of the book for each code group, in < >; the rest is in clear. Nothing corrected.\n' + '\n'.join(lines) + '\n'
o = H / 'decryption.txt'
if '--check' in sys.argv:
    bad = [r[0] for r in R if rule(r[0]) != (int(r[1]), int(r[2]))] if rule else []
    blank = sum(K[g].startswith('blank') for g in n)
    same = o.read_text(encoding='utf-8') == text
    print('same' if same else 'DIFFERS', '|', len(n), 'groups,', len(set(n)), 'different,', blank, 'on blank lines | rows against the rule:', bad); sys.exit(bool(bad) or not same)
o.write_text(text, encoding='utf-8', newline='\n')
