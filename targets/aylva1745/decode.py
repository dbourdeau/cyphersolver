"""Decode each text with the code book of the time, nothing edited.

key.tsv holds the values of the code book (Nationaal Archief 1.10.29 inv. 1236) for the numbers that occur here.

How a number is written in the transcriptions:
  264        no mark                series p (201-999), or a letter (1-200)
  /264       first figure struck    series a
  2/64       second figure struck   series b
  26/4       third figure struck    series c
  ~264       bar above the number   series d (~/547, once: bar and stroke together; taken as series d)
  1/43+de    a small clear ending after the number; d+854 a clear letter before it
  {2/60|2/80} the image allows both shapes; the first one is used here, the second is decoded beside it
Numbers 1-200 without a mark are letters and small syllables, in four tables; the signs 25, 50, 75 and 100 (written 25) 50) and so on where the letter has a curve after the figure) say which table follows.
One text, 1745fagel, has letters without a sign before them; its table is given in the header of the transcription ("table at start").
Output: number=value; [?] = no value; {50} = switch sign; "..." = written in clear.

  python targets/aylva1745/decode.py            writes the *_decryption.txt files
  python targets/aylva1745/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = ['1745feb05', '1745feb26', '1745mar01', '1745jul02', '1745jul21', '1745fagel',
           '1747jan26', '1747feb02', '1747feb09', '1747feb23', '1747mar20', '1747jun11']      # 1745fagel is undated: autumn 1745
GROUP = re.compile(r'(?:([a-z])\+)?(~?)([\d/]*)(?:\+(\w+))?')


def key():
    """(series or letter table, number) -> value"""
    with open(HERE / 'key.tsv', newline='', encoding='utf-8') as f:
        return {(r['series'], r['number']): r['value'] for r in csv.DictReader(f, delimiter='\t')}


def parse(shape, table):
    """(series, number, clear ending, clear letter before) of one shape"""
    if shape == '<x>':  # the second copy took the sign for a cancelled one
        return '', '', '', ''
    pre, bar, n, end = GROUP.fullmatch(shape).groups()
    i, d = n.find('/'), n.replace('/', '')
    if not d:           # {/8|+s}: the second shape is not a number but an ending of the number before
        return '', '', end, ''
    s = 'd' if bar else 'p' if i < 0 else 'abc'[i]
    return ('t' + table if s == 'p' and int(d) <= 200 else s), d, end or '', pre or ''


def lines(letter):
    """yield (label, items); an item is (kind, text, [parsed shapes]) with kind group, switch or clear"""
    table = None
    for l in (HERE / (letter + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l.startswith('#'):
            m = re.search(r'table at start: (\d+)', l)
            table = m[1] if m else table
            continue
        if not l:
            continue
        label, body = l.split(':', 1)
        row = []
        for t in re.findall(r'"[^"]*"|[^\s"]+', body):
            if t[0] in '"<':
                row.append(('clear', t, []))
            elif t.strip('{)').split('|')[0] in ('25', '50', '75', '100'):
                table = t.strip('{)').split('|')[0]
                row.append(('switch', table, []))
            else:
                row.append(('group', t, [parse(x, table) for x in t.strip('{}').split('|')]))
        yield label, row


def groups(letter):
    """for each group of cipher: the list of the shapes that the image allows, the one used first"""
    return [g for _, row in lines(letter) for kind, _, g in row if kind == 'group']


def value(k, g):
    v = k.get(g[:2])
    return '[?]' if v is None else (g[3] + '+' if g[3] else '') + v.replace(' ', '_') + ('+' + g[2] if g[2] else '')


def decode(letter):
    k = key()
    out = ['# number=value, unedited; output of decode.py with key.tsv (values of the code book, inv. 1236). (or ...) = value of the other shape the image allows.']
    for label, row in lines(letter):
        s = []
        for kind, t, g in row:
            s.append(t if kind == 'clear' else '%s={%s}' % (t, t) if kind == 'switch' else
                     '%s=%s' % (t, value(k, g[0])) + (' (or %s)' % '; '.join(value(k, x) for x in g[1:]) if g[1:] else ''))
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
