"""Decode the three texts with key.tsv, nothing edited.

A number with a mark, and every number above 168, is a word (from the period code book, see key.tsv). Numbers 1-168 without a mark are letters,
except the 24 switch numbers: a switch number sets the shift that is added to the base letter of every following letter number (24-letter
alphabet, i = j, u = v), until the next switch number. Output: number=value; [?] = no value; {+n} = switch, shift n. "/" = a wide gap on the page.

  python targets/fagel1724/decode.py            writes A_, B_ and C_decryption.txt
  python targets/fagel1724/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
AL = 'abcdefghiklmnopqrstuwxyz'


def key(fn='key.tsv'):
    sw, let, words = {}, {}, {}
    with open(HERE / fn, encoding='utf-8') as f:
        for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['section'] == 'switch':
                sw[r['number']] = int(r['value'].split()[1])
            elif r['section'] == 'letter':
                let[r['number']] = r['value']
            else:
                words[r['number']] = r['value']
    return sw, let, words


def lines(text):
    for l in (HERE / (text + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            label, body = l.split(':', 1)
            yield label, [t.strip('[]').rstrip('_') for t in body.split() if t != '/']


def decode_groups(text):
    """yield (label, number, kind, value) for every group; kind word, switch or letter"""
    sw, let, words = key()
    shift = None
    for label, groups in lines(text):
        for t in groups:
            if not t.isdigit() or t in words:
                yield label, t, 'word', words.get(t)
            elif t in sw:
                shift = sw[t]
                yield label, t, 'switch', shift
            else:
                b = let.get(t)
                yield label, t, 'letter', AL[(AL.index(b) + shift) % 24] if b is not None and shift is not None else None


def decode(text):
    out = ['# number=value, unedited; output of decode.py with key.tsv.']
    row, cur = [], None
    for label, t, kind, v in decode_groups(text):
        if label != cur:
            if row:
                out.append(cur + ':  ' + '  '.join(row))
            row, cur = [], label
        row.append('%s={+%d}' % (t, v) if kind == 'switch' else '%s=%s' % (t, v if v is not None else '[?]'))
    out.append(cur + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for x in 'ABC':
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.exists() and f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
            print('wrote', f.name)
    sys.exit(1 if bad else 0)
