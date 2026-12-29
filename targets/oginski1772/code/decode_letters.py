"""Decode the two whole letters (No 5 and No 6 of 1772) with key/key_v5.tsv.

python code/decode_letters.py   writes reading/decode_no5.tsv and reading/decode_no6.tsv
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
LETTERS = {'no5': 'TX_no5_s164R-s167L.txt', 'no6': 'TX_no6_s167R-s168R.txt'}
NULLS = ((1, 43), (130, 199), (506, 539), (577, 899), (2045, 2399), (2472, 2510), (2538, 2623), (2632, 4124), (4256, 5111))


def load_key():
    with (HERE / 'key/key_v5.tsv').open(encoding='utf-8') as f:
        return {r['code']: r['value'] for r in csv.DictReader(f, delimiter='\t')}


def is_null(code, key):
    if code in key:
        return False
    n = int(code.split('.')[0])
    return '8' in str(n) or any(a <= n <= b for a, b in NULLS)


def cut(value, n):
    """Leave out the last n letters."""
    while n and value:
        if value[-1].isalpha():
            n -= 1
        value = value[:-1]
    return value


def lines(letter):
    """-> [(sheet, line, [token])]; the text between the two marks {#} of No 6 stands where the first mark is."""
    out, sheet = [], ''
    for l in (HERE / 'transcription' / LETTERS[letter]).read_text(encoding='utf-8').splitlines():
        m = re.match(r'# No \d, sheet (\d)', l)
        if m:
            sheet = m[1]
        elif l.strip() and not l.startswith('#'):
            out.append((sheet, l[:2], re.findall(r'\{[^}]*\}|\S+', l[3:])))
    marks = [i for i, x in enumerate(out) if '{#}' in x[2]]
    if len(marks) == 2:
        ins = out.pop(marks[1])
        s, n, toks = out[marks[0]]
        i = toks.index('{#}')
        out[marks[0]:marks[0] + 1] = [(s, n, toks[:i]), (ins[0], ins[1], ins[2][1:]), (s, n, toks[i + 1:])]
    return out


def decode(letter):
    """-> [(sheet, line, [(group, value)])]; value None = no value, '' = null, group None = clear text."""
    key = load_key()
    out = []
    for sheet, line, toks in lines(letter):
        row = []
        for t in toks:
            if t[0] == '{':
                row.append((None, t[1:-1]))
                continue
            m = re.match(r'^(\d+(?:\.5)?)(?:/(\d+))?$', t)
            if is_null(m[1], key):
                row.append((t, ''))
            elif m[1] not in key:
                row.append((t, None))
            else:
                row.append((t, cut(re.split(r'[,/;(]| or ', key[m[1]])[0].strip() or key[m[1]], int(m[2] or 0))))
        out.append((sheet, line, row))
    return out


if __name__ == '__main__':
    for letter in LETTERS:
        L, groups, nulls, none = ['sheet\tline\tgroups\tdecode'], 0, 0, 0
        for sheet, line, row in decode(letter):
            groups += sum(g is not None for g, _ in row)
            nulls += sum(g is not None and is_null(g.split('/')[0], load_key()) for g, v in row)
            none += sum(v is None for _, v in row)
            L.append(f"{sheet}\t{line}\t" + ' '.join(g or '{' + v + '}' for g, v in row) + '\t'
                     + ' '.join('_' if v == '' else '?' if v is None else '{' + v + '}' if g is None else v for g, v in row))
        (HERE / f'reading/decode_{letter}.tsv').write_text('\n'.join(L) + '\n', encoding='utf-8', newline='\n')
        print(letter, 'groups', groups, 'nulls', nulls, 'without a value', none)
