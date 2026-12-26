"""Decode the four texts with key.tsv, nothing edited.

A number with a sign, and every number from 180 on, is a word (from the period code book, see key.tsv). Numbers 1-150 without a sign are letters, except
25 switch numbers. A switch number is written small above the first letter number of a run (1729, 1734: [n] in the transcription) or in the row before it (1725, 1726) and sets the shift that is added to the base letter of every
following letter number (25-letter alphabet, i = j). Output: number=value; [?] = no value; {+n} = switch, shift n; words in clear are left out.

  python targets/vandermeer1729/decode.py            writes A_ to D_decryption.txt
  python targets/vandermeer1729/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
AL = 'abcdefghiklmnopqrstuvwxyz'


def key(fn='key.tsv'):
    sw, let, words = {}, {}, {}
    with open(HERE / fn, encoding='utf-8') as f:
        for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['kind'] == 'switch':
                sw[r['number']] = int(r['value'].split()[1])
            elif r['kind'] == 'letter':
                let[r['number']] = r['value']
            else:
                words[r['number']] = r['value']
    return sw, let, words


def lines(text):
    for l in (HERE / (text + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            label, body = l.split(':', 1)
            yield label, re.sub(r'\{.*?\}', ' ', body).replace('?', '').split()


def decode_groups(text):
    """yield (label, number, kind, value) for every group; kind word, switch or letter"""
    sw, let, words = key()
    shift = None
    for label, groups in lines(text):
        for t in groups:
            if t[0] == '[':
                shift = sw[t[1:-1]]
                yield label, t, 'switch', shift
            elif t in sw:
                shift = sw[t]
                yield label, t, 'switch', shift
            elif t.isdigit() and int(t) < 180:
                b = let.get(t)
                yield label, t, 'letter', AL[(AL.index(b) + shift) % 25] if b and shift is not None else None
            else:
                yield label, t, 'word', words.get(t)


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
    for x in 'ABCD':
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.exists() and f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
            print('wrote', f.name)
    sys.exit(1 if bad else 0)
