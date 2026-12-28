"""Apply the first number key of key.tsv (rows starting Y, U, A, Q) to the cable of 4 January 1915 from Laredo.

    python decode_laredo.py           writes decryption_laredo_1915-01-04.txt, the unedited output of the key
    python decode_laredo.py --check   makes it again, compares, and counts the cipher words of the reading

Standard library only. { } = in clear on the page."""
import pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
N = 'laredo_1915-01-04'
text = lambda n: (H / n).read_text(encoding='utf-8')
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')
lines = [l for l in text(f'transcription_{N}.txt').splitlines() if l and l[0] != '#']
key = next(l for l in text('key.tsv').splitlines() if '1.17.1' in l)
S = [ord(c) - 65 for c in re.findall(r'starts at ([A-Z])', key)]


def letter(g): n = int(g) - 1; return chr((S[n // 26] + n % 26) % 26 + 97)


def parts(l): return [p.strip() for p in re.split(r'([{][^}]*[}])', l) if p.strip()]


def output():
    f = lambda l: ' '.join(p if p[0] == '{' else ''.join(map(letter, p.split())) for p in parts(l))
    return '# Output of the key, not corrected. Words in { } stand in clear on the page.\n' + '\n'.join(map(f, lines)) + '\n'


if __name__ == '__main__':
    D = H / f'decryption_{N}.txt'
    if '--check' not in sys.argv: D.write_bytes(output().encode('utf-8')); sys.exit()
    assert text(D.name) == output(), 'the decryption differs from the output of the key'
    G = [g for l in lines for p in parts(l) if p[0] != '{' for g in p.split()]
    W = [x for c in re.findall(r'[*][*](.*?)[*][*]', text(f'reading_{N}.md').split('\n## ')[0]) for x in c.split()]
    W = [x for x in W if fold(x)]
    assert ''.join(map(fold, W)) == ''.join(map(letter, G)), 'the reading differs from the output of the key'
    rows = [sum((int(g) - 1) // 26 == r for g in G) for r in range(4)]
    print(f'{len(G)} numbers, {len(W)} cipher words, all straight from the key; numbers in each row: {rows}; 50 comes {G.count("50")} times')
