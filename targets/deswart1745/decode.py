"""Decode each letter with the values that the OTHER letters give, nothing edited.

key.tsv says for every value in which letters it was found, by setting the cipher against the clear copy of the time. A value found only in the
letter that is being decoded is not used. Where the other letters give two values the more frequent one is used, then the first in the file.
Rows with a note were inferred without a clear copy and are never used.

Numbers 1-200 without a mark are letters, in two tables; {A} and {B} in the transcriptions say which. All other numbers are words and phrases.
Output: number=value; [?] = no value; "..." = written in clear.

  python targets/deswart1745/decode.py            writes the *_decryption.txt files
  python targets/deswart1745/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = ['1745sep', '1745oct', '1746jan', '1746apr', '1747apr', '1747aug', '1747nov', '1747dec', '1748apr', '1749jan', '1750feb', '1750mar', '1750apr', '1751jan']
GROUP = re.compile(r'(\d+[-^ov/]?)(?:\+([a-z]+))?')


def rows():
    with open(HERE / 'key.tsv', newline='', encoding='utf-8') as f:
        return [dict(r, letters={a.split(':')[0]: int(a.split(':')[1]) for a in r['letters'].split()})
                for r in csv.DictReader(f, delimiter='\t') if not r['note']]


def key(letter, own=False):
    """(table, number with its mark) -> value; table '*' for words. own=True: with the letter's own values, which go first"""
    best = {}
    for r in rows():
        n = sum(c for a, c in r['letters'].items() if a != letter)
        if own:
            n += 1000 * r['letters'].get(letter, 0)
        if n > best.get((r['table'], r['number']), (0,))[0]:
            best[r['table'], r['number']] = (n, r['value'])
    return {k: v for k, (_, v) in best.items()}


def lines(letter):
    """yield (label, items); an item is (kind, table, number, clear letters) with kind group, switch or clear"""
    table = None
    for l in (HERE / (letter + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if not l or l.startswith('#'):
            continue
        label, body = l.split(':', 1)
        row = []
        for t in re.findall(r'"[^"]*"|[^\s"]+', body):
            if t.startswith('"'):
                row.append(('clear', None, t, ''))
            elif t in ('{A}', '{B}'):
                table = t[1]
                row.append(('switch', table, t, ''))
            else:
                n, extra = GROUP.fullmatch(t).groups()
                row.append(('group', table if n.isdigit() and int(n) <= 200 else '*', n, extra or ''))
        yield label, row


def groups(letter):
    return [(t, n, e) for _, row in lines(letter) for kind, t, n, e in row if kind == 'group']


def decode(letter):
    k = key(letter)
    out = ['# number=value, unedited; output of decode.py with the values that the other letters give (key.tsv).']
    for label, row in lines(letter):
        s = [n if kind != 'group' else '%s=%s' % (n, k.get((t, n), '[?]')) + ('+' + e if e else '') for kind, t, n, e in row]
        out.append(label + ':  ' + '  '.join(s))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for x in LETTERS:
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
    sys.exit(bool(bad))
