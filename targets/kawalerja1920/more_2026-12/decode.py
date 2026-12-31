"""Apply key.json to transcription.tsv and write decryption.txt (unedited key output).

Each group is six figures. Subtract the additive of its row (whole number, modulo 1,000,000) and read three pairs.
`filler` is the number of closing figures that are padding: they and the same figures of the additive are cut first.
A dot is a pair the table does not have, ··· a group that is not six figures as written.
A ? in a group is a figure cut off at the edge of the scan: a pair is given only where every value of ? gives the same pair."""
import csv
import json
import pathlib

D = pathlib.Path(__file__).resolve().parent
KEY = json.loads((D / 'key.json').read_text(encoding='utf-8'))
K = KEY['pairs']


def rows():
    with (D / 'transcription.tsv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def pairs(r):
    g, size = r['group'], 6 - int(r['filler'] or 0)
    if not (g.replace('?', '0').isdigit() and len(g) == 6 and r['additive']):
        return ['??'] * 3
    by_guess = []  # one entry, or all values of the figures cut off at the edge (?)
    for v in range(10 ** g.count('?')):
        fill = iter(str(v).zfill(g.count('?')))
        h = ''.join(next(fill) if c == '?' else c for c in g)
        s = '%0*d' % (size, (int(h[:size]) - int(r['additive'][:size])) % 10 ** size)
        by_guess.append([s[i:i + 2] for i in range(0, size, 2)])
    out = [p[0] if len(set(p)) == 1 else '??' for p in zip(*by_guess)]
    filler = None if r['doc'].startswith('665/1 p.72') else KEY.get('filler_pair')  # no padding in that message
    return [p for p in out if p != filler]


def segments():
    """[(name, [(unit, letter or None), ...])] in the order of the sheet."""
    out = []
    for r in rows():
        name = r['doc'] + ' ' + r['segment'] if r['segment'] else r['doc']
        if not out or out[-1][0] != name:
            out.append((name, []))
        out[-1][1].extend((f"{r['n']}.{i + 1}", K.get(p)) for i, p in enumerate(pairs(r)))
    return out


if __name__ == '__main__':
    text = ''.join(f"# {n}\n{''.join(v or '·' for _, v in u)}\n" for n, u in segments())
    (D / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
    print(text)
