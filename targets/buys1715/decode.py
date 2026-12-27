"""Decode the nine letters with key.tsv, nothing edited.

A number above 200, or with a mark before it (/ | \\ : -), is a word of the code book. Numbers inside ( ) are letters of the table named by the
last underlined number [n]. Output, line for line as in the transcription: number=value, letter runs as (value); [?] = no value in the key; clear text is left out.
A number that runs into the binding [g] or cannot be divided gets no value. The two letters to Heinsius are decoded exactly as printed.

  python targets/buys1715/decode.py            writes the *_decryption.txt files
  python targets/buys1715/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ['1714-08-15', '1714-08-24', '1715-05-10-fagel', '1715-05-10-heinsius', '1715-08-19-heinsius', '1715-08-26', '1715-08-29', '1715-09-06', '1717-05-28']


def key():
    words, tables, source = {}, {}, {}
    with open(HERE / 'key.tsv', encoding='utf-8') as f:
        for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['section'] == 'word':
                words[r['number']] = r['value']
            else:
                t = r['section'].split()[1]
                tables[t, r['number']] = r['value']
                source[t, r['number']] = r['source']
    return words, tables, source


def bare(t):
    """first choice, without [g] and ?"""
    return t.split('=')[0].replace('[g]', '').replace('?', '')


def tokens(doc):
    """yield (line, kind, sheet, value, table): kind clear, table, letter, word; the table goes on from line to line"""
    words, tables, _ = key()
    cur, run = None, False
    text = (HERE / (doc + '_transcription.txt')).read_text(encoding='utf-8')
    for n, line in enumerate((l for l in text.splitlines() if l and not l.startswith('#')), 1):
        for t in re.findall(r'\{.*?\}|[()]|\[\d+\]|[^\s()]+', line):
            if t[0] == '{':
                yield n, 'clear', t[1:-1], None, None
            elif t in '()':
                run = t == '('
                yield n, t, t, None, None
            elif re.fullmatch(r'\[\d+\]', t):
                cur = t[1:-1]
                yield n, 'table', cur, None, None
            else:
                cut = '[g]' in t
                if run:
                    yield n, 'letter', t, None if cut else tables.get((cur, bare(t))), cur
                else:
                    yield n, 'word', t, None if cut else words.get(bare(t)), None


def decode(doc):
    out, row, last = ['# number=value, unedited; output of decode.py with key.tsv.'], [], 1
    runs = ''
    for n, kind, t, v, _ in tokens(doc):
        if n != last:
            out.append('%d:  %s' % (last, '  '.join(row)))
            row, last = [], n
        if kind == 'table':
            row.append('[table %s]' % t)
        elif kind == '(':
            runs = []
        elif kind == ')':
            row.append('(%s)=%s' % (' '.join(a for a, _ in runs), ''.join(b or '[?]' for _, b in runs)))
        elif kind == 'letter':
            runs.append((t, v))
        elif kind == 'word':
            row.append('%s=%s' % (t, v or '[?]'))
    out.append('%d:  %s' % (last, '  '.join(row)))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for d in DOCS:
        f, text = HERE / (d + '_decryption.txt'), decode(d)
        if '--check' in sys.argv:
            ok = f.exists() and f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
            print('wrote', f.name)
    sys.exit(1 if bad else 0)
