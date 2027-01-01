"""Decode blind_transcription.txt with the code book NA 1.10.29 inv. 1209. Usage: python decode.py [--check]
Words: key.tsv. Letters 2-98 and the letters used as vowels: the table on scan 5 of the book ("dit diend om te ontcijfferen")."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
NUM = dict(zip(range(2, 99), (
    "a u o i e i e u o a d f m s y b i e a u o e i h "
    "q x r l g t n w k e z p u a i o m t d z u a h r "
    "q w c o s n a u y f e o i g l p x k b s x b h q "
    "u a y n o k z i l r e f w t m c d p g a o u i e c").split()))
VOW = dict(zip("abcdefghiklmnopqrstvwxyz", "e i u i o i i u u e u a i e u a e o a o e a o a".split()))
LIST = {'': 1, 'T': 2, 'G': 3, 'V': 4, 'A': 5, 'E': 6, 'L': 7, 'R': 8, 'B': 9, 'D': 10, '1/': 11, '2/': 12, '3/': 13, 'C': 14, 'Q': 15}

def key():
    k = {}
    for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines():
        p = l.split('\t')
        if p[0].isdigit(): k[int(p[0]), int(p[1])] = p[2]
    return k

def tokens():
    for l in (H / 'blind_transcription.txt').read_text(encoding='utf8').splitlines():
        if re.match(r'L\d\d ', l):
            l = l.replace('742|?', '741')   # L02: 741, not 742. The last figure is the clerk's L-shaped 1, as in 21 (L05), 112 (L03) and 291 (L10). The blind file is kept as it was.
            yield l[:3], [t.rstrip('?') for t in re.sub(r'\[[^\]]*\]\??', '', l[4:]).split()]

def value(t, k):
    n, _, m = t.partition('|')
    if n.isalpha(): return VOW[n]
    if n == '0': return VOW['o']          # a round sign: the letter o of the table, not a number of the book
    n = int(n)
    if not m and n < 99: return NUM[n]
    return '<' + k.get((LIST[m], n), '?%d:%d' % (LIST[m], n)) + '>'

def decode():
    k = key(); out = []
    for line, toks in tokens():
        s = ' '.join(value(t, k) for t in toks)
        out.append(line + ' ' + re.sub(r'(?<=\b\w) (?=\w\b)', '', s))
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    s = decode(); f = H / 'decryption.txt'
    if '--check' in sys.argv: print('same' if f.read_text(encoding='utf8') == s else 'DIFFERENT'); sys.exit()
    f.write_text(s, encoding='utf8', newline='\n'); print(s)
