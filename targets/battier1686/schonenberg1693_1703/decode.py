"""Decode the three transcriptions with the code book NA 1.10.29 inv. 1209. Usage: python decode.py [--check]
Words: key.tsv. Letters 2-98 and the letters used as vowels: the table on scan 5 of the book ("dit diend om te ontcijfferen")."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
YEARS = ('1693', '1700', '1703')
NUM = dict(zip(range(2, 99), (
    "a u o i e i e u o a d f m s y b i e a u o e i h "
    "q x r l g t n w k e z p u a i o m t d z u a h r "
    "q w c o s n a u y f e o i g l p x k b s x b h q "
    "u a y n o k z i l r e f w t m c d p g a o u i e c").split()))
VOW = dict(zip("abcdefghiklmnopqrstvwxyz", "e i u i o i i u u e u a i e u a e o a o e a o a".split()))
LIST = {'': 1, 'T': 2, 'G': 3, 'V': 4, 'A': 5, 'E': 6, 'L': 7, 'R': 8, 'B': 9, 'D': 10, '1/': 11, '2/': 12, '3/': 13, 'C': 14, 'Q': 15, '12/': 16}
SETTLED = {('1693', 'L09', '450|1/'): '450|12/'}   # both the first and the second figure are struck; seen on the enlarged image after the blind copy

def key():
    k = {}
    for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines():
        p = l.split('\t')
        if p[0].isdigit(): k[int(p[0]), int(p[1])] = p[2]
    return k

def tokens(year):
    for l in (H / f'transcription_{year}.txt').read_text(encoding='utf8').splitlines():
        m = re.match(r'([LMI]\d\d[ab]?) (.*)', l)
        if m:
            t = [x.rstrip('?') for x in re.sub(r'\[[^\]]*\]\??', '', m[2]).split()]
            yield m[1], [SETTLED.get((year, m[1], x), x) for x in t]

def value(t, k):
    n, _, m = t.partition('|')
    if n.isalpha(): return VOW[n]
    if n == '0': return VOW['o']          # a round sign: the letter o of the table, not a number of the book
    n = int(n)
    if not m and n < 99: return NUM[n]
    return '<' + k.get((LIST[m], n), '?%d:%d' % (LIST[m], n)) + '>'

def decode():
    k = key(); out = []
    for y in YEARS:
        out.append('# ' + y)
        for line, toks in tokens(y):
            s = ' '.join(value(t, k) for t in toks)
            out.append(line + ' ' + re.sub(r'(?<=\b\w) (?=\w\b)', '', s))
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    s = decode(); f = H / 'decryption.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf8') == s; print('same' if ok else 'DIFFERENT'); sys.exit(not ok)
    with open(f, 'w', encoding='utf8', newline='\n') as h: h.write(s)
    print(s)
