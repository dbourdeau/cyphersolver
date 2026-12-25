"""Decode each letter with the table taken from the OTHER letter and its clear text, nothing edited.

  letter A: key_B.tsv (the numbers that letter B shows)
  letter B: key_A.tsv (the numbers that letter A shows)

So no value is used on the letter it was learned from. key.tsv, the combined table, is given for reference and is not used here.
Numbers 1-172 without a caret are letters, except the switch numbers: a switch number sets the shift that is added to the base
letter of every following letter number (24-letter alphabet, i = j, u = v), until the next switch number. Numbers above 172, and
every number with a caret, are words or phrases. Output: number=value; [?] = no value in the other letter's table; {+n} = switch, shift n.

  python targets/keppel1728/decode.py            writes A_decryption.txt and B_decryption.txt
  python targets/keppel1728/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
AL = 'abcdefghiklmnopqrstuwxyz'
KEY = {'A': 'key_B.tsv', 'B': 'key_A.tsv'}


def key(fn):
    sw, let, words = {}, {}, {}
    with open(HERE / fn, encoding='utf-8') as f:
        for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'):
            if r['section'] == 'switch':
                sw[r['number']] = int(r['value'].split()[1])
            elif r['section'] == 'letter':
                let[r['number']] = r['value']
            else:
                words[r['number']] = r['value']
    return sw, let, words


def lines(letter):
    for l in (HERE / (letter + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            label, body = l.split(':', 1)
            yield label, [t.replace('[g]', '') for t in body.split()]


def is_word(t):
    return t.endswith('^') or int(t) > 172


def decode_groups(letter, fn=None):
    """yield (label, number, kind, value) for every group; kind word, switch or letter"""
    sw, let, words = key(fn or KEY[letter])
    allsw = {'19', '21', '49', '50', '51', '70', '72', '73', '100', '101', '102', '117', '143', '168'}
    shift = None
    for label, groups in lines(letter):
        for t in groups:
            if is_word(t):
                yield label, t, 'word', words.get(t)
            elif t in allsw:
                shift = sw.get(t)
                yield label, t, 'switch', shift
            else:
                b = let.get(t)
                yield label, t, 'letter', (AL[(AL.index(b) + shift) % 24] if b is not None and shift is not None else None)


def decode(letter):
    out = ['# number=value, unedited; output of decode.py with %s, the table from the other letter.' % KEY[letter]]
    row, cur = [], None
    for label, t, kind, v in decode_groups(letter):
        if label != cur:
            if row:
                out.append(cur + ':  ' + '  '.join(row))
            row, cur = [], label
        row.append('%s={%s}' % (t, '+%d' % v if v is not None else '?') if kind == 'switch' else '%s=%s' % (t, v if v is not None else '[?]'))
    out.append(cur + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for x in KEY:
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.exists() and f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
            print('wrote', f.name)
    sys.exit(1 if bad else 0)
