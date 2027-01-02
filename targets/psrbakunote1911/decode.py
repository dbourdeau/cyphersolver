"""Look up every fraction (row/place) of transcription.txt in the table key.tsv. Standard library only.
    python decode.py            write decryption.txt, and decryption_shown.txt with the letters of names as ■
    python decode.py --check    compare with both files, and compare the words of words.tsv with the key output"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
rows = lambda n: [l.split('\t') for l in rd(n).splitlines() if l and not l.startswith('#')]
KEY = {int(r[0]): r[2] for r in rows('key.tsv') if r[0].isdigit()}
# the letters of names of persons: stretch -> (first letter, last letter + 1)
NAMES = {'5': [(0, 12)], '6': [(34, 43)], '7': [(0, 5)], '8': [(0, 9), (12, 20)], '10': [(5, 10)]}


def look(a, b):
    return KEY[int(a)][int(b) - 1] if b != '#' else '?'


OUT = {n: re.sub(r'(\d+)/(\d+|#)\??', lambda m: look(m[1], m[2]), s).replace(' ', '') for n, s in
       ((n, re.sub(r'\[.*?\]', '[…]', s)) for n, s in rows('transcription.txt'))}


def mask(n, s):
    for a, b in NAMES.get(n, []):
        s = s[:a] + ''.join('■' if c.isalpha() else c for c in s[a:b]) + s[b:]
    return s


texts = {
    'decryption.txt': '# Output of key.tsv on transcription.txt, unedited (decode.py). ? = a blotted number. No word division: the sheet has none.\n'
                      + ''.join(f'{n}\t{s}\n' for n, s in OUT.items()),
    'decryption_shown.txt': '# decryption.txt (the output of the key, unedited) with the letters of the names of persons shown as ■.\n'
                            + ''.join(f'{n}\t{mask(n, s)}\n' for n, s in OUT.items())}

if '--check' in sys.argv:
    bad = [n for n, t in texts.items() if rd(n) != t]
    print('decryption', 'DIFFERS: ' + ', '.join(bad) if bad else 'the same')
    plain = lambda s: re.sub('[^а-я]', '', s.lower().replace('й', 'и'))
    for n, s in OUT.items():
        ws = [r for r in rows('words.tsv') if r[0] == n]
        joined = ''.join(plain(r[1]) for r in ws)
        key = re.sub(r'[^а-я?]', '', s)
        diff = [(i, a, b) for i, (a, b) in enumerate(zip(joined, key)) if a != b]
        if len(joined) != len(key) or diff:
            print(f'   stretch {n}: reading / key differ at', diff or 'length')
    ws = rows('words.tsv')
    print(sum(r[2] == 'sure' for r in ws), 'of', len(ws), f'words read {sum(r[2] == "sure" for r in ws) / len(ws):.3f}')
    sys.exit(bool(bad))
for n, t in texts.items():
    (H / n).write_text(t, encoding='utf-8', newline='\n')
