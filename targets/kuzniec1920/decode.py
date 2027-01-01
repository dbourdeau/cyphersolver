"""Apply key.json to transcription.tsv and write decryption.txt (unedited key output).

Each group is six figures. Subtract the additive of its row (whole number, modulo 1,000,000) and read three pairs.
`filler` is the number of closing figures that are padding: they and the same figures of the additive are cut first.
A dot is a pair the table does not have, ··· a group that is not six figures as written.
Rows with `use` = no (false starts and groups sent twice) stay in the transcription and are not decoded."""
import csv
import json
import pathlib

D = pathlib.Path(__file__).resolve().parent
K = json.loads((D / 'key.json').read_text(encoding='utf-8'))['pairs']


def rows():
    with (D / 'transcription.tsv').open(encoding='utf-8') as f:
        return [r for r in csv.DictReader(f, delimiter='\t') if r['use'] != 'no']


def pairs(r):
    g, size = r['group'], 6 - int(r['filler'] or 0)
    if not (g.isdigit() and len(g) == 6 and r['additive']):
        return ['??'] * 3
    s = '%0*d' % (size, (int(g[:size]) - int(r['additive'][:size])) % 10 ** size)
    return [s[i:i + 2] for i in range(0, size, 2)]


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
