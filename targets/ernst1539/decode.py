"""Settle the copies of the signs (copies.tsv, single_figures.tsv), and apply key.tsv to them, nothing edited.

  python targets/ernst1539/decode.py            writes transcription.txt and decryption.txt
  python targets/ernst1539/decode.py --check    exits 1 if one of them is not this output

Copies 1 and 2 were made by two readers with the notes of the time in sight. Each figure that copy 2 calls doubtful was cut out alone and shown,
among clear figures, to a third reader who saw no note, no key and no German (single_figures.tsv).
A figure is settled when two readers give one shape and no reader who saw it leaves that shape out. Otherwise it is doubtful, and all shapes
that a reader lists are kept: {a|b}, first the one of copy 1. A shape that is not in the key has the value ?.
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


K = {r['sign']: r['value'] for r in table('key.tsv')}
BLIND = {(r['place'], int(r['sign'])): r['shapes seen without the note'].split('|') for r in table('single_figures.tsv')}


def value(s):
    return K.get(s, '?')


def settle(row):
    """-> [(settled, [shape, ...], blind shapes or None)]"""
    a, b = row['copy 1'].split(), [x.split('|') for x in row['copy 2'].split()]
    assert len(a) == len(b), row
    out = []
    for i, (x, y) in enumerate(zip(a, b), 1):
        z = BLIND.get((row['place'], i))
        seen = [[x], y] + ([z] if z else [])
        alone = [s[0] for s in seen if len(s) == 1]
        ok = alone.count(x) >= 2 and all(x in s for s in seen)
        out.append((ok, [x] if ok else list(dict.fromkeys(s for t in seen for s in t)), z))
    return out


def show(row):
    return ' '.join(x[0] if ok else '{%s}' % '|'.join(x) for ok, x, _ in settle(row))


def decode(row):
    return ''.join(value(x[0]) if ok else '{%s}' % '|'.join(map(value, x)) for ok, x, _ in settle(row))


def texts():
    lines = {}
    for r in table('copies.tsv'):
        lines.setdefault(r['place'].rsplit('.', 1)[0], []).append(r)
    a = ['# Dukes Ernst and Franz of Brunswick-Lüneburg to the Elector of Saxony and the Landgrave of Hesse, 14 and 16 April 1539. Hessisches Staatsarchiv Marburg, Best. 3 Nr. 1495.',
         '# Only the words in cipher; label = image, side (L, R) and line. Words are separated by /; one that runs over two lines stands in the first. Signs are named as in key.tsv.',
         '# Settled from the copies by decode.py. {a|b} = the image allows these shapes, first the one of copy 1.']
    b = ['# The signs of transcription.txt with the values of key.tsv, unedited (decode.py). {a|b} = values of the shapes the image allows. ? = no value.']
    for l, rs in lines.items():
        a.append('%s: %s' % (l, ' / '.join(map(show, rs))))
        b.append('%s: %s' % (l, ' / '.join(map(decode, rs))))
    return {'transcription.txt': '\n'.join(a) + '\n', 'decryption.txt': '\n'.join(b) + '\n'}


if __name__ == '__main__':
    bad = 0
    for name, t in texts().items():
        if '--check' in sys.argv:
            ok = (HERE / name).read_text(encoding='utf-8') == t
            print(name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            (HERE / name).write_text(t, encoding='utf-8')
    sys.exit(bool(bad))
