"""Decode both letters with key.tsv, nothing edited.

Numbers above 168 and every number with a caret are words or phrases (from the period code book, see key.tsv). Numbers 1-168 are letters,
except the 24 switch numbers: a switch number sets the shift that is added to the base letter of every following letter number (24-letter
alphabet, i = j, u = v), until the next switch number. Output: number=value; [?] = no value; {+n} = switch, shift n.
How far each letter is independent of its own clear text: see NOTES.md and derive_letters.py.

  python targets/keppel1728/decode.py            writes A_decryption.txt and B_decryption.txt
  python targets/keppel1728/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
AL = 'abcdefghiklmnopqrstuwxyz'


def key(fn='key.tsv'):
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


def decode_groups(letter):
    """yield (label, number, kind, value) for every group; kind word, switch or letter"""
    sw, let, words = key()
    shift = None
    for label, groups in lines(letter):
        for t in groups:
            if t in words or t.endswith('^') or int(t) > 200:
                yield label, t, 'word', words.get(t)
            elif t in sw:
                shift = sw[t]
                yield label, t, 'switch', shift
            else:
                b = let.get(t)
                yield label, t, 'letter', AL[(AL.index(b) + shift) % 24] if b is not None and shift is not None else None


def decode(letter):
    out = ['# number=value, unedited; output of decode.py with key.tsv.']
    row, cur = [], None
    for label, t, kind, v in decode_groups(letter):
        if label != cur:
            if row:
                out.append(cur + ':  ' + '  '.join(row))
            row, cur = [], label
        row.append('%s={+%d}' % (t, v) if kind == 'switch' else '%s=%s' % (t, v if v is not None else '[?]'))
    out.append(cur + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for x in 'AB':
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.exists() and f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
            print('wrote', f.name)
    sys.exit(1 if bad else 0)
