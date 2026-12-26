"""Apply key.tsv to transcription.tsv's signs, nothing edited: writes decryption.txt.

  python targets/laski1532/decode.py            writes decryption.txt
  python targets/laski1532/decode.py --check    exits 1 if decryption.txt is not this output

{a|b} in the transcription = two shapes; the first is decoded, the values of the others follow in {..|..}. ? = no value. Raised letters stand in line.
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def key():
    with open(HERE / 'key.tsv', newline='', encoding='utf-8') as f:
        return {r['sign']: r['value'].lstrip('^') for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}


def shapes(token):
    return token[1:-1].split('|') if token[0] == '{' else [token]


def tokens(word):
    return re.findall(r'\{[^}]*\}|\S+', word)


def value(shape, k):
    return ''.join(k.get(s, '?') for s in shape.split())


def decode(word, k):
    """the letters of a word: the first shape of each sign; a sign struck out by the writer gives nothing"""
    return ''.join(value(shapes(t)[0], k) for t in tokens(word) if t != '<x>')


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            yield l.split(': ', 1)


def items():
    """(place, signs) for each cipher word; a word that runs over the line end is joined"""
    out, open_ = [], False
    for label, body in lines():
        n = 0
        for w in body.split(' / '):
            if w[0] in '"/' or re.fullmatch(r'<[^>]*>', w):
                continue
            more = w.endswith(' -')
            w = w[:-2] if more else w
            if open_:
                out[-1][1] += ' ' + w
            else:
                n += 1
                out.append(['%s.%d' % (label, n), w])
            open_ = more
    return out


def text():
    k, out = key(), ['# The signs of transcription.txt with the values of key.tsv, unedited (decode.py). {a|b} = values of the shapes the image allows, the first is used. ? = no value.',
                     '# "..." = figures in clear, and "etc.", a flourish. <...> = struck out by the writer. - = the word goes on in the next line.']
    for label, body in lines():
        s = []
        for w in body.split(' / '):
            if w[0] in '"/' or w[0] == '<' and w[-1] == '>' and w.count('<') == 1:
                s.append(w if w[0] != '<' else '<%s>' % ''.join(value(t, k) for t in w[1:-1].split()))
            else:
                more = ' -' * w.endswith(' -')
                s.append(''.join('' if t == '<x>' else value(t, k) if t[0] != '{' else '{%s}' % '|'.join(value(x, k) for x in shapes(t))
                                 for t in tokens(w[:-2] if more else w)) + more)
        out.append(label + ': ' + ' / '.join(s))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    f = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text()
        print('decryption.txt', 'reproduces' if ok else 'DIFFERS')
        sys.exit(not ok)
    f.write_text(text(), encoding='utf-8')
