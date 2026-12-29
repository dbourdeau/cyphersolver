"""Decode each letter with the code book of the time, nothing edited.

key_book.tsv is the code book itself: Nationaal Archief 1.10.29 inv. 1267, scans 2-15 (words), 20-22 and 38 (letter tables C, A, B and D).
For the few numbers that the book no longer shows (paper worn away) the value comes from key.tsv, and then only from the OTHER
letters: key.tsv has one row for each value of each number, with the number of places in each letter where the clear copy of the time gives it; the
places in the letter that is being decoded are ignored. Rows with a note that begins "slip" (a clerk's slip) are never used.

Numbers 1-200 without a mark are letters and small syllables, and have four tables. The signs 125 (A), 154 (B), 25 (C) and 54 (D)
say which table follows. Output: number=value; [?] = no value; {A} = switch sign; "..." = written in clear.

  python targets/deswart1748/decode.py            writes the *_decryption.txt files
  python targets/deswart1748/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = ['1747dec', '1748', '1748jun', '1748oct', '1749mar', '1749jul', '1750feb', '1750apr', '1750apr18', '1750', '1751feb']  # in order of date; 1748 = 24 May, 1750 = 6 July
SWITCH = {'125': 'A', '154': 'B', '25': 'C', '54': 'D'}
GROUP = re.compile(r'(\d+[-^o]?)(?:\+([a-z]))?')


def rows():
    with open(HERE / 'key.tsv', newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def book():
    """(table, number with its mark) -> value, from key_book.tsv; table '*' for everything but the letters"""
    with open(HERE / 'key_book.tsv', newline='', encoding='utf-8') as f:
        return {(r['alphabet'], r['number']): r['value'] for r in csv.DictReader(f, delimiter='\t')}


def from_letters(letter, own=False):
    """the values that the other letters give (key.tsv). own=True: with the letter's own values too"""
    best = {}
    for r in rows():
        if r['note'].startswith('slip'):
            continue
        n = [int(r.get(x) or 0) for x in LETTERS if own or x != letter]
        if sum(n):
            rank = (sum(n), -next(i for i, v in enumerate(n) if v))
            k = r['alphabet'], r['number']
            if k not in best or rank > best[k][0]:
                best[k] = rank, r['value']
    return {k: v for k, (_, v) in best.items()}


def key(letter):
    return {**from_letters(letter), **book()}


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
    out = ['# number=value, unedited; output of decode.py: the code book (key_book.tsv), and for what it no longer shows the other five letters (key.tsv).']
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
