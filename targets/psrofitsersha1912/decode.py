"""Look up every fraction (line/letter) of transcription.txt on the key page of its letter (key_pages.txt). Standard library only.
    python decode.py            write decryption.txt, and decryption_shown.txt with the letters of names as ■
    python decode.py --check    compare with both files, with the recipient's letters and with the words of words.tsv"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
rows = lambda n: [l.split('\t') for l in rd(n).splitlines() if l and not l.startswith('#')]
LETTERS = {r[0]: r for r in rows('letters.tsv')}
# the letters of names of persons: passage -> (first letter, last letter + 1)
NAMES = {'a': [(17, 24)], 'c': [(19, 30)], 'd': [(22, 29)]}


def key_pages(name='key_pages.txt'):
    """page -> lines, each line as its letters only (hard signs count; spaces, points and figures do not)"""
    out = {}
    for l in rd(name).splitlines():
        if l.startswith('@'):
            page = out.setdefault(int(l[1:]), [])
        elif l and not l.startswith('#'):
            page.append(''.join(c for c in l.lower() if c.isalpha()))
    return out


def decode(signs, lines):
    def one(m):
        a, b = int(m[1]), int(m[2])
        return lines[a - 1][b - 1] if 0 < a <= len(lines) and b <= len(lines[a - 1]) else '·'
    return re.sub(r'(\d+)/(\d+)\??', one, signs).replace(' ', '')


plain = lambda s: re.sub('[^а-я]', '', s.lower().translate(str.maketrans('ѣіѳй', 'еифи')))


def mask(n, s):
    i, out = 0, ''
    for c in s:
        if c.isalpha() or c == '·':
            out += '■' if any(a <= i < b for a, b in NAMES.get(n, [])) else c
            i += 1
        else:
            out += c
    return out


if __name__ == '__main__':
    K = key_pages()
    OUT = {n: decode(s, K[int(LETTERS[n][3])]) for n, s in rows('transcription.txt')}
    texts = {
        'decryption.txt': '# Output of key_pages.txt on transcription.txt, unedited (decode.py). | = a break in the line of numbers.\n'
                          + ''.join(f'{n}\t{s}\n' for n, s in OUT.items()),
        'decryption_shown.txt': '# decryption.txt (the output of the key, unedited) with the letters of the names of persons shown as ■.\n'
                                + ''.join(f'{n}\t{mask(n, s)}\n' for n, s in OUT.items())}
    if '--check' in sys.argv:
        bad = [n for n, t in texts.items() if rd(n) != t]
        print('decryption', 'DIFFERS: ' + ', '.join(bad) if bad else 'the same')
        for n, s in OUT.items():
            key, gloss = plain(s), plain(LETTERS[n][4])
            if gloss:
                hit = sum(a == b for a, b in zip(key, gloss))
                print(f"   passage {n}: {hit} of {len(gloss)} of the recipient's letters on page {LETTERS[n][3]}")
                bad += [n] * (hit != len(gloss) or len(key) != len(gloss))
            joined = ''.join(plain(r[1]) for r in rows('words.tsv') if r[0] == n)
            diff = [(i, a, b) for i, (a, b) in enumerate(zip(joined, key)) if a != b]
            if diff or len(joined) != len(key):
                print(f'   passage {n}: reading / key differ at', diff or 'length')
        ws = rows('words.tsv')
        sure = sum(r[2] == 'sure' for r in ws)
        print(sure, 'of', len(ws), f'words read {sure / len(ws):.3f}')
        sys.exit(bool(bad))
    for n, t in texts.items():
        (H / n).write_text(t, encoding='utf-8', newline='\n')
