"""Apply key.tsv to cipher.txt; print, or write decrypt.txt (--write). SELF: places (line, word, letter), from 0, where c g l q stand for themselves."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
key = dict(l.split('\t') for l in rows('key.tsv'))
SELF = {(0, 3, 0), (0, 3, 2),                        # celi
        (0, 4, 0), (0, 4, 3), (0, 4, 5),             # que loquor
        (2, 2, 1), (2, 5, 1),                        # florem, floris
        (3, 3, 0), (3, 3, 5),                        # que recordor
        (4, 1, 4),                                   # monachi
        (4, 2, 2), (4, 6, 3), (4, 7, 2)}             # nigri, pinguia, pigri
lines = [l.split()[1:] for l in rows('cipher.txt')]
out = [' '.join(''.join(c if (i, j, k) in SELF else key[c] for k, c in enumerate(w.replace('~', ''))) for j, w in enumerate(ws)) for i, ws in enumerate(lines)]
L = [c for ws in lines for w in ws for c in w if c != '~']
if __name__ == '__main__':
    s = '# key.tsv applied to cipher.txt, nothing supplied. c, g, l and q are taken as themselves in the 13 places listed in decode.py.\n' + ''.join(f'R{i+1} {t}\n' for i, t in enumerate(out))
    if '--write' in sys.argv: (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
    print(s, len(L), 'letters,', len(set(L)), 'kinds,', sum(map(len, lines)), 'words;', sum(c in 'cglqy' for c in L), 'of the letters are c g l q y,', len(SELF), 'of them themselves')
