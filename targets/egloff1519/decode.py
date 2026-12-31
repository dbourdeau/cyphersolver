"""Apply key.tsv to transcription.txt and count what is decoded. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again and compares; then compares reading.md with it
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
MODE = 'signs'
SAME = [('j', 'i')]
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)


def one(s):
    return ' '.join(''.join(KEY.get(x, '?') for x in w.split()) for w in s.split(' / '))


def texts(name, mark):
    d, k = {}, None
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith(mark):
            k = l[len(mark):].strip()
            d[k] = []
        elif k and l.strip() and not l.strip().startswith(('#', '>')):
            d[k].append(l.strip())
    return d


def norm(w):
    w = re.sub(r"[^\w()?]", '', w.lower())
    for a, b in SAME:
        w = w.replace(a, b)
    return w


if __name__ == '__main__':
    T = texts('transcription.txt', '@ ')
    out = '# Output of the key, not corrected.\n' + ''.join(
        f'\n@ {k}\n' + '\n'.join(one(l) for l in v) + '\n' for k, v in T.items()
    )
    f = H / 'decryption.txt'
    if '--check' not in sys.argv:
        with open(f, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(out)
        sys.exit()
    bad = f.read_text(encoding='utf-8') != out
    print('decryption.txt', 'DIFFERS' if bad else 'same')
    R = texts('reading.md', '## ')
    N = M = 0
    for k, v in T.items():
        a = [w for w in ' '.join(one(l) for l in v).split() if norm(w)]
        r = [w for w in ' '.join(R[k]).split() if norm(w)]
        h = sum('[' in w for w in r)
        N += len(r)
        M += h
        if len(a) != len(r):
            bad = True
            print(k, 'word counts differ', len(a), len(r))
        for x, y in zip(a, r):
            if '[' not in y and norm(x) != norm(y):
                bad = True
                print(k, 'not marked:', x, y)
        print(f'{k}: {len(r)} words, {h} holes, {(len(r) - h) / len(r):.3f}')
    print(f'all: {N} words, {M} holes, {(N - M) / N:.3f}')
    sys.exit(bad)
