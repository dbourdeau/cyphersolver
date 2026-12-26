"""Turning grille: read the holes row by row, turn a quarter, four times. Standard library only.
    python decode.py            write texts/*_decryption.txt
    python decode.py --check    compare with them"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {}
for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    k, n, turn, centre, holes = r.split('\t')
    KEY[k] = int(n), turn, centre, [tuple(map(int, x.split(','))) for x in holes.split()]
def read(k, g):
    n, turn, centre, h = KEY[k]
    out = []
    for _ in range(4):
        out.append(''.join(g[a][b] for a, b in sorted(h)))
        h = [(b, n - 1 - a) if turn == 'cw' else (n - 1 - b, a) for a, b in h]
    m = g[n // 2][n // 2] if centre in ('first', 'last') else ''
    return ([m] if centre == 'first' else []) + out + ([m] if centre == 'last' else [])
bad = 0
for p in sorted((H / 'texts').glob('*_transcription.txt')):
    s, cur = {}, None
    for l in p.read_text(encoding='utf-8').splitlines():
        if l.startswith('square '): cur = s.setdefault(l[7:], [])
        elif l and l[0] != '#': cur.append(l)
    text = '# Output of the grille, one line for each position, not corrected\n' + ''.join(f'square {k}\n' + '\n'.join(read(k, g)) + '\n' for k, g in s.items())
    f = H / 'texts' / p.name.replace('transcription', 'decryption')
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text; bad += not ok; print(p.name[:3], 'same' if ok else 'DIFFERS')
    else: f.write_text(text, encoding='utf-8', newline='\n')
sys.exit(bad)
