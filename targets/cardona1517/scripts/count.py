"""Count words.txt: a word in brackets is a hole, also when only one of its two halves is.  python scripts/count.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent.parent


def words():
    """-> [(block, word, hole)]; halves joined over the line end."""
    out, join = [], False
    for l in (H / 'words.txt').read_text(encoding='utf-8').splitlines():
        if not l or l[0] == '#': continue
        line, *ws = l.split()
        for w in ws:
            hole = '[' in w
            if join: b, a, h = out[-1]; out[-1] = (b, a + w, h or hole)
            else: out.append((line[0], w, hole))
            join = w.endswith('+')
    return out


if __name__ == '__main__':
    W = words()
    for b in 'ABCD*':
        x = [h for c, _, h in W if b in (c, '*')]
        print(('all' if b == '*' else b), len(x) - sum(x), 'of', len(x), f'{1 - sum(x) / len(x):.3f}')
