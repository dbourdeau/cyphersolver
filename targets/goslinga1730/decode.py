"""Applies key_book.tsv to the numbers of the five letters and to nothing else.

    python3 decode.py            # writes <letter>_decryption.txt
    python3 decode.py --check    # exit 1 if a published decryption is not this output

In the output LETTERS come from letter numbers, [words] from word and name numbers, «clear» is clear text on the sheet. 156-159 name the
letter table that holds until the next such number. ? = a number that cannot be read."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ('1730-05-04', '1730-05-21', '1730-07-23', '1730-08-17', '1730-09-16')
TABLES = ('156', '157', '158', '159')
BLANK = '(blank in the book)'
LOST = '?'                                  # a number that cannot be read


def key():
    letters, words = {}, {}
    with open(os.path.join(HERE, 'key_book.tsv'), encoding='utf-8') as f:
        for l in f:
            if l[0] == '#':
                continue
            g, v, kind, table = l.rstrip('\n').split('\t')
            if kind == 'letter':
                letters[table, g] = v
            elif kind != 'switch':
                words[g] = v
    return letters, words


def lines(doc):
    with open(os.path.join(HERE, doc + '_transcription.txt'), encoding='utf-8') as f:
        for l in f:
            if l.strip() and l[0] != '#':
                a = l.split()
                yield a[0], a[1:]


def tokens(doc):
    """(line, kind, token, value) with kind clear, table, letter or word."""
    letters, words = key()
    table = None
    for i, toks in lines(doc):
        for t in toks:
            if t[0] == '=':
                yield i, 'clear', t[1:], t[1:]
            elif t in TABLES:
                table = t
                yield i, 'table', t, t
            elif t == LOST:
                yield i, 'letter', t, t
            elif t.isdigit() and int(t) < 156:
                yield i, 'letter', t, letters[table, t]
            else:
                yield i, 'word', t, words[t]


def text(doc):
    out, line, run = [], None, []

    def flush():
        if run:
            out[-1].append(''.join(run).upper())
            run.clear()
    for i, kind, t, v in tokens(doc):
        if i != line:
            flush()
            out.append([i + ':'])
            line = i
        if kind == 'letter':
            run.append(v)
            continue
        flush()
        out[-1].append({'clear': '«%s»', 'table': '(table %s)', 'word': '[%s]'}[kind] % v)
    flush()
    return '\n'.join(' '.join(l) for l in out) + '\n'


if __name__ == '__main__':
    bad = 0
    for d in DOCS:
        p = os.path.join(HERE, d + '_decryption.txt')
        if '--check' in sys.argv:
            ok = open(p, encoding='utf-8').read() == text(d)
            bad += not ok
            print(d, 'same' if ok else 'DIFFERENT')
        else:
            open(p, 'w', encoding='utf-8', newline='\n').write(text(d))
    sys.exit(bad > 0)
