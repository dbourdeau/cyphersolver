"""python decode.py          write decryption.txt: every line of transcription.txt with the values of key.tsv
python decode.py --check  exit 1 if decryption.txt is out of date; count the words of period_text.txt that the key gives exactly"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    return [l.split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


KEY = {r[0]: r[1] for r in rows('key.tsv')[1:]}


def values(line):
    return [(g, KEY[g.rstrip('?') or '?']) for g in line.split() if g not in ('!', '§')]


def text():
    s = '# key output; · = a group without a value\n'
    for f, l in rows('transcription.txt'):
        s += f + '\t' + l + '\n\t' + ' '.join(v or '·' for _, v in values(l)) + '\n'
    return s


def norm(w):
    """u = v, i = j = y, z = ç; h and doubled letters dropped (the cipher writes *auia, passada* as *auia, pasada*)."""
    w = w.lower().replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('ç', 'z').replace('ñ', 'n').replace('h', '')
    return re.sub(r'(ss|ff|ll|tt|cc|pp)', lambda m: m[0][0], w)


def count():
    words = [w for _, l in rows('period_text.txt') for w in l.replace('[acerca tachado]', '').split()]
    plain = [norm({'q': 'que'}.get(w.strip('[]?'), w.strip('[]?'))) for w in words]
    a = norm(''.join(v for _, l in rows('transcription.txt') for _, v in values(l)))
    b = ''.join(plain)
    d = [list(range(len(b) + 1))]
    for i, x in enumerate(a, 1):
        p, r = d[-1], [i]
        for j, y in enumerate(b, 1):
            r.append(min(p[j - 1] + (x != y), p[j] + 1, r[-1] + 1))
        d.append(r)
    i, j = len(a), len(b)
    ok, extra = [False] * (j + 1), [0] * (j + 1)
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            ok[j - 1] = a[i - 1] == b[j - 1]
            i, j = i - 1, j - 1
        elif i and d[i][j] == d[i - 1][j] + 1:
            extra[j] += 1
            i -= 1
        else:
            j -= 1
    pos = exact = 0
    for w, x in zip(words, plain):
        e = pos + len(x)
        exact += bool(x) and '[' not in w and all(ok[pos:e]) and not any(extra[pos + 1:e])
        pos = e
    holes = sum('[' in w for w in words)
    print(f'decipherment of the time: {len(words)} words, {holes} not legible or doubtful, {len(words) - holes} sure ({100 * (len(words) - holes) / len(words):.1f}%)')
    print(f'the key gives {exact} of {len(words)} words exactly ({100 * exact / len(words):.1f}%), {sum(ok)} of {len(b)} letters ({100 * sum(ok) / len(b):.1f}%)')


if __name__ == '__main__':
    p = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        count()
        same = p.read_text(encoding='utf-8') == text()
        print('decryption.txt', 'up to date' if same else 'OUT OF DATE')
        sys.exit(not same)
    p.write_text(text(), encoding='utf-8', newline='\n')
