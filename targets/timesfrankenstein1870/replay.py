"""Key replay for docs/_replay.py, and the count. Each letter goes back 3, 2, 1, 3, 2, 1 ... places; spaces do not count.
In No. 1734 the count starts again at two words (RESTART).

    python targets/timesfrankenstein1870/replay.py            check decryption.txt, count, frequency control
    python targets/timesfrankenstein1870/replay.py --write    write decryption.txt and validation.tsv
"""
import math, pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
SHIFT = [int(l.split('\t')[1]) for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
RESTART = {'1734': (29, 45)}   # words counted from 1: "any" and "put"
TEXT = dict(l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#')


def words(no):
    """[(word number, [(cipher letter with its place in the key, plain letter), ...])]"""
    out, i = [], 0
    for n, w in enumerate(re.findall(r'[a-z]+', TEXT[no].lower().replace('-', '')), 1):
        if n in RESTART.get(no, ()):
            i = 0
        u = []
        for c in w:
            k = i % 3
            u.append((f'{c}{k + 1}', chr((ord(c) - 97 - SHIFT[k]) % 26 + 97)))
            i += 1
        out.append((n, u))
    return out


def decryption():
    s = '# Output of the key, nothing corrected except the count restarted at two words of No. 1734 (//).\n'
    for no in TEXT:
        s += no + '\t' + ' '.join(('// ' if n in RESTART.get(no, ()) else '') + ''.join(p for _, p in u) for n, u in words(no)) + '\n'
    return s


def mechanical():
    return [(no, [u for _, u in words(no)]) for no in TEXT]


def reading():
    t = (H / 'reading.md').read_text(encoding='utf-8')
    return {no: re.sub(r'\{\+(\w+)\+\}', r'[\1]', re.search(rf'^## {no},[^\n]*\n\n(.+)$', t, re.M)[1]).replace('//', ' ') for no in TEXT}


def control():
    """Letter frequency alone: the best shift for each place of the key, and how far the next one is behind."""
    f = dict(zip('abcdefghijklmnopqrstuvwxyz', (8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, .15, .77, 4.0, 2.4, 6.7, 7.5, 1.9,
                                                .095, 6.0, 6.3, 9.1, 2.8, .98, 2.4, .15, 2.0, .074)))
    col = [[], [], []]
    for no in TEXT:
        for _, u in words(no):
            for c, _ in u:
                col[int(c[1]) - 1].append(c[0])
    for k in range(3):
        s = sorted(((sum(math.log(f[chr((ord(c) - 97 - d) % 26 + 97)] / 100) for c in col[k]), d) for d in range(26)), reverse=True)
        print(f'place {k + 1}: best shift {s[0][1]}, next {s[1][1]}, {s[0][0] - s[1][0]:.0f} log units behind')


if __name__ == '__main__':
    files = {'decryption.txt': decryption(),
             'validation.tsv': '# model: en-modern\n# source: transcription.txt with key.tsv; sign = letter and its place in the key\n' + 'break\t?\n'.join(
                 ''.join(f'{c}\t{p}\n' for _, u in words(no) for c, p in u) for no in TEXT)}
    for f, t in files.items():
        if '--write' in sys.argv:
            (H / f).write_text(t, encoding='utf-8', newline='\n')
        assert (H / f).read_text(encoding='utf-8') == t, f
    W = N = L = T = 0
    for no, r in reading().items():
        r = [re.sub(r'[^a-z]', '', w) for w in r.split()]
        d = [''.join(p for _, p in u) for _, u in words(no)]
        assert [len(x) for x in r] == [len(x) for x in d], no
        bad = [a for a, b in zip(r, d) if a != b]
        le, tot = sum(x == y for a, b in zip(r, d) for x, y in zip(a, b)), sum(map(len, r))
        print(f'No. {no}: {len(r) - len(bad)} of {len(r)} words, {le} of {tot} letters; holes: {", ".join(bad) or "none"}')
        W += len(r) - len(bad); N += len(r); L += le; T += tot
    print(f'all: {W} of {N} words ({100 * W / N:.1f}%), {L} of {T} letters')
    control()
