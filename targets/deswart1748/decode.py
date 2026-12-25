"""Decode each letter with the table taken from the OTHER letter's clear copy, nothing edited.

  1750 letter: key_1748.tsv, frozen before the 1750 letter was decoded and before its clear copy was opened
  1748 letter: key_1750.tsv, the values that the 1750 letter and its clear copy give

So no value is ever used on the letter it was learned from. Where key_1748.tsv has two values the first is used. Rows marked
MARK LEFT OFF (a clerk's slip in 1748) and the slip row of key_1750.tsv are not used.

Numbers 1-200 without a mark are letters and small syllables, and have three tables, A, B and C. The signs 125 (A), 154 (B)
and 25 (C) say which table follows. Output: number=value; [?] = no value; {A} = switch sign; "..." = written in clear.

  python targets/deswart1748/decode.py            writes the *_decryption.txt files
  python targets/deswart1748/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = {'1748': 'key_1750.tsv', '1750': 'key_1748.tsv'}
LETTERS = list(KEY)
SWITCH = {'125': 'A', '154': 'B', '25': 'C'}
GROUP = re.compile(r'(\d+[-^o]?)(?:\+([a-z]))?')


def key(letter):
    """(table, number with its mark) -> value; table '*' for everything but the letters"""
    out = {}
    with open(HERE / KEY[letter], newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['value'] == '_' or r['note'].startswith('MARK LEFT OFF') or r.get('in_key_1748') == 'slip':
                continue
            out[r['alphabet'], r['number']] = r['value'].split('/')[0]
    return out


def lines(letter):
    """yield (label, items); an item is (kind, table, number, clear letter) with kind group, switch or clear"""
    table = None
    for l in (HERE / (letter + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if not l or l.startswith('#'):
            continue
        label, body = l.split(':', 1)
        row = []
        for t in re.findall(r'"[^"]*"|[^\s"]+', body):
            if t.startswith('"'):
                row.append(('clear', None, t, ''))
                continue
            n, extra = GROUP.fullmatch(t).groups()
            if n in SWITCH:
                table = SWITCH[n]
                row.append(('switch', table, n, ''))
            else:
                row.append(('group', table if n.isdigit() and int(n) <= 200 else '*', n, extra or ''))
        yield label, row


def groups(letter):
    return [(t, n, e) for _, row in lines(letter) for kind, t, n, e in row if kind == 'group']


def decode(letter):
    k = key(letter)
    out = ['# number=value, unedited; output of decode.py with %s, the table from the other letter.' % KEY[letter]]
    for label, row in lines(letter):
        s = []
        for kind, t, n, e in row:
            s.append(n if kind == 'clear' else '%s={%s}' % (n, t) if kind == 'switch' else
                     '%s=%s' % (n, k.get((t, n), '[?]')) + ('+' + e if e else ''))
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
