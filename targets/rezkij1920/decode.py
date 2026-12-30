"""Apply key.json to transcription.tsv and write decryption.txt (unedited key output).

Each group is six figures. Subtract the additive of its row (whole number, modulo 1,000,000): the result is a letter
pair, a figure of a running count, a letter pair and the next figure of the count. A last group with one letter is
written without the additive, as the pair and 3333. A dot is a pair the table does not have."""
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
    """The two letter pairs of a group. The third and sixth figures are the running count, without meaning."""
    g = r['group']
    if r['filler']:  # the last group of a passage: one pair written without the additive, then 3333
        return [g[:2]]
    s = f"{(int(g) - int(r['additive'])) % 1000000:06d}"
    return [s[:2], s[3:5]]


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
