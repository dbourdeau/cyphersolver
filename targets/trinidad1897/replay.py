"""Key replay for docs/_replay.py. Run directly it makes decryptions/ again, counts the words and lists the signs seen once.

    python targets/trinidad1897/replay.py            check and count
    python targets/trinidad1897/replay.py --write    write decryptions/, counts.tsv and validation.tsv
"""
import collections, pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
DIVIDED = False                      # several words run together inside one cipher run
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcriptions/', 'reading': 'readings/'}
DOCS = ('5417', '5338', '5339', '5340')
KEY = dict((l.split('\t') + [''])[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip())
PLAIN = str.maketrans('áéíóú', 'aeiou')


def runs(doc):
    """[('clear', text) or ('cipher', [pair, ...])] in order; a pair is two figures, read from the left of each group."""
    t = ' '.join(l for l in (H / 'transcriptions' / f'{doc}.txt').read_text(encoding='utf-8').splitlines() if l[:1] != '#')
    out = []
    for m in re.finditer(r'\{([^}]*)\}|(\d{4})', t):
        if m[1] is not None:
            out.append(('clear', m[1]))
            continue
        if not out or out[-1][0] == 'clear':
            out.append(('cipher', []))
        out[-1][1].extend([m[2][:2], m[2][2:]])
    return out


def decryption(doc):
    s = ' '.join('{' + v + '}' if k == 'clear' else '⟦' + ''.join('|' if p == '00' else KEY[p] for p in v) + '⟧'
                 for k, v in runs(doc))
    return '# Output of the key, nothing corrected; | = 00 (padding).\n' + s + '\n'


def spans(doc):
    t = (H / 'readings' / f'{doc}.md').read_text(encoding='utf-8')
    return [re.findall(r'[a-zñ]+', s.lower().translate(PLAIN)) for s in re.findall(r'⟦(.*?)⟧', t, re.S)]


def mechanical():
    return [(d, [[(p, KEY[p].replace('ñ', 'n')) for p in v if p != '00'] for k, v in runs(d) if k == 'cipher']) for d in DOCS]


def reading():
    return {d: ' '.join(w for s in spans(d) for w in s).replace('ñ', 'n') for d in DOCS}


def count():
    """(doc, words, whole, words with a sign that occurs once in the four texts)"""
    seen = collections.Counter(p for d in DOCS for k, v in runs(d) if k == 'cipher' for p in v if p != '00')
    rows = []
    for d in DOCS:
        n = ok = 0
        once = []
        cipher = [[p for p in v if p != '00'] for k, v in runs(d) if k == 'cipher']
        words = spans(d)
        assert len(cipher) == len(words), d
        for ps, ws in zip(cipher, words):
            assert len(ps) == sum(map(len, ws)), (d, ws)
            i = 0
            for w in ws:
                cut = ps[i:i + len(w)]
                i += len(w)
                n += 1
                ok += ''.join(KEY[p] for p in cut) == w
                if any(seen[p] == 1 for p in cut):
                    once.append(w)
        rows.append((d, n, ok, once))
    return rows, seen


if __name__ == '__main__':
    rows, seen = count()
    total = [sum(r[1] for r in rows), sum(r[2] for r in rows), sum(len(r[3]) for r in rows)]
    table = 'doc\twords\twhole\twords with a sign seen once\n' + ''.join(
        f'{d}\t{n}\t{ok}\t{len(o)}{": " + ", ".join(o) if o else ""}\n' for d, n, ok, o in rows) + 'all\t%d\t%d\t%d\n' % tuple(total)
    pairs = '# model: es-modern\n# source: transcriptions/ with key.tsv, four telegrams\n' + 'break\t?\n'.join(
        ''.join(f'{p}\t{KEY[p] or "-"}\n' for p in v) for d in DOCS for k, v in runs(d) if k == 'cipher')
    files = {f'decryptions/{d}.txt': decryption(d) for d in DOCS}
    files.update({'counts.tsv': table, 'validation.tsv': pairs})
    for f, t in files.items():
        if '--write' in sys.argv:
            (H / f).write_text(t, encoding='utf-8', newline='\n')
        assert (H / f).read_text(encoding='utf-8') == t, f
    for d in DOCS:
        print(d, sum(len(v) for k, v in runs(d) if k == 'cipher') // 2, 'groups of four figures')
    print(table, end='')
    print(f'{sum(seen.values())} letters, {len(seen)} signs, {sum(v == 1 for v in seen.values())} of them seen once')
