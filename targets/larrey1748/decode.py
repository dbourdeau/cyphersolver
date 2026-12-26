"""Decode each letter with the code book of the time, nothing edited.

key.tsv holds the values of the code book (Nationaal Archief 1.10.29 inv. 1241) for the numbers that occur here.

How a number is written in the transcriptions:
  422        no mark                    series "plain" (250 and up: words); 1-240 are letters and small syllables
  '422       one short stroke above     series "stroke"
  ^422       a small roof above         series "roof"
  =422       a bar above                series "bar"
  =662 =673 =705 =716    signs, not words: they say which of the four letter tables the numbers 1-240 follow from there on
  +n         a letter written in clear inside the cipher
  {^422|422} the image allows both shapes; the first is used here, the others are decoded beside it. "4 ^36" as a shape would be two numbers and is written 4+^36
  -          as a shape: nothing (the number may be struck out)
  <...>      a number struck out by the writer, or the remains of numbers on a torn edge; not decoded
  "..."      written in clear
Two numbers stand for two words each in the book (239 in letter table 705: h or v; 934: Fransche or Fregat); both are printed.
Output: number=value; [?] = no value; {673} = table sign.

  python targets/larrey1748/decode.py            writes the *_decryption.txt files
  python targets/larrey1748/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = ['1748dec26', '1749feb25', '1749mar13', '1749mar27', '1749jul18', '1749aug10', '1749oct01', '1749nov09', '1749nov13', '1749dec11',
           '1749dec19', '1750jan02', '1750mar04', '1750mar09', '1750mar19', '1750mar20', '1750apr10', '1750apr13', '1750apr27', '1750apr30',
           '1750may03', '1750may04', '1750may11', '1750may14', '1750jun05', '1750jun07', '1750jun25', '1750jun28']
SERIES = {'': 'plain', "'": 'stroke', '^': 'roof', '=': 'bar'}
TABLES = ('=662', '=673', '=705', '=716')


def key():
    """(series or letter table, number) -> [value, ...]"""
    k = {}
    with open(HERE / 'key.tsv', newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            k.setdefault((r['series'], r['number']), []).append(r['value'])
    return k


def parse(shape, table):
    """(series, number) of one shape; ('clear', letter) for a letter in clear; None for a shape that is not one number"""
    if re.fullmatch(r'\+[a-z]', shape):
        return 'clear', shape[1:]
    m = re.fullmatch(r"(['^=]?)(\d+)", shape)
    if not m:
        return None
    return ('table ' + table if not m[1] and int(m[2]) <= 240 else SERIES[m[1]]), m[2]


def lines(letter):
    """yield (label, items); an item is (kind, text, [parsed shapes]) with kind group, switch or clear"""
    table = None
    for l in (HERE / (letter + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l:
            continue
        label, body = l.split(': ', 1)
        row = []
        for t in re.findall(r'"[^"]*"|<[^>]*>|[^\s"<]+', body):
            if t[0] in '"<':
                row.append(('clear', t, []))
            elif t in TABLES:
                table = t[1:]
                row.append(('switch', t, []))
            else:
                row.append(('group', t, [parse(x, table) for x in t.strip('{}').split('|')]))
        yield label, row


def groups(letter):
    """for each group of cipher: the list of the shapes that the image allows, the one used first"""
    return [g for _, row in lines(letter) for kind, _, g in row if kind == 'group']


def values(k, g):
    return [] if g is None else [g[1]] if g[0] == 'clear' else k.get(g, [])


def value(k, g):
    return '/'.join(v.replace(' ', '_') for v in values(k, g)) or '[?]'


def decode(letter):
    k = key()
    out = ['# number=value, unedited; output of decode.py with key.tsv (values of the code book, inv. 1241). (or ...) = value of the other shapes the image allows.']
    for label, row in lines(letter):
        s = []
        for kind, t, g in row:
            s.append(t if kind == 'clear' else '%s={%s}' % (t, t[1:]) if kind == 'switch' else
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
