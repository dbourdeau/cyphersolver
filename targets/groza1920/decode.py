"""Apply key.json to transcription.tsv and write decryption.txt (unedited key output).

Each group is five figures: two pairs with a dummy figure between them; no additive.
A dot is a pair the table does not have, ··· a group that is not five figures as written.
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
    """Figures 1-2 and 4-5 are two letters; the third figure is a dummy (? where pencil hides it); 00 is padding."""
    g = r['group']
    return [p for p in (g[:2], g[3:]) if p != '00']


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
