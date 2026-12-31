"""The turning grille over the two grids. Passes in the order 3, 0, 2, 1. Writes decryption_4680.txt."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = (3, 0, 2, 1)


def lines(name):
    return (HERE / name).read_text(encoding='utf8').splitlines()


KEY = [list(map(int, l.split('\t')[1:])) for l in lines('key.tsv') if re.match(r'R\d', l)]


def grid(page):
    return [l.split('\t')[1].split() for l in lines('transcription_4680.txt') if l.startswith(page + '_R')]


def groups(page):
    g = grid(page)
    return [(p, f'r{r + 1}c{c + 1}', g[r][c]) for p in ORDER for r in range(20) for c in range(20) if KEY[r][c] == p]


def mechanical():
    return [(f'4680_{p}', [[(cell, cell.replace('\u0142', 'l').replace('\u0141', 'L')) for _, _, cell in groups(p)]]) for p in ('18', '19')]


def reading():
    t = (HERE / 'reading.md').read_text(encoding='utf8')
    out = {}
    for p in ('18', '19'):
        s = t.split(f'## Scan {p}')[1].split('\n## ')[0].split('In clear below')[0]
        s = s.replace('{', '[').replace('}', ']').replace('\u0142', 'l').replace('\u0141', 'L')
        s = ' '.join(s.split())
        out[f'4680_{p}'] = s.replace('zaraz [z', 'zara[z z')  # one z in the groups serves both words
    return out


if __name__ == '__main__':
    o = ['# Straight output of key.tsv over transcription_4680.txt: the groups in the order of the four passes, 3, 0, 2, 1.']
    for p in ('18', '19'):
        for q in ORDER:
            o.append(f'scan {p}, pass {q}\t' + ' '.join(c for a, _, c in groups(p) if a == q))
    (HERE / 'decryption_4680.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
