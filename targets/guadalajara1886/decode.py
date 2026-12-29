"""Apply the key to transcription.txt and count the words. Python standard library only.

    python decode.py           writes decryption.txt, the unedited output of the key
    python decode.py --check   makes it again, compares, checks words.tsv against it and prints the counts

{ } = in clear on the sheet, not counted. ? = a number without a value. +43cs, +qsqs = the mark that stands after the number.
words.tsv divides the cipher into words. status: read = the key gives the word; form = the key gives the dictionary form and a mark
(or the masculine or singular), the clear text gives the exact form; clear copy = the numbers depart from the word that the
clear text of the time gives; open = not settled."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
KEY = {}
for r in rows('key.tsv'): KEY.setdefault(r['key'], {})[r['sign']] = r['letter'].split(' (')[0]
MARK = re.compile(r'\d+cs|qsqs|esqe')
def docs():
    p = re.split(r'^@(.+?) = key (\w+)$', text('transcription.txt'), flags=re.M)[1:]
    return {p[i]: (p[i + 1], p[i + 2].strip()) for i in range(0, len(p), 3)}
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '#')) if c.isalnum() or c == '#')
def apply(k, units):
    o = []
    for u in units:
        if k == 'P' and MARK.fullmatch(u): o[-1] += '+' + u
        else: o.append(KEY[k].get(u, '?'))
    return (' ' if k == 'P' else '').join(o)
def output():
    o = ['# Output of the key, not corrected. Words in { } stand in clear on the sheet. ? = no value.']
    for d, (k, b) in docs().items():
        o.append('@' + d)
        o.append(' '.join(x if x[:1] == '{' else apply(k, x.split()) for x in re.split(r'([{][^}]*[}])', ' '.join(b.split())) if x.strip()))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    if '--check' not in sys.argv:
        open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(output()); sys.exit()
    assert text('decryption.txt') == output(), 'decryption.txt differs'
    S = ['read', 'form', 'clear copy', 'open']; T = [0] * 6
    for d, (k, b) in docs().items():
        W = [r for r in rows('words.tsv') if r['document'] == d]
        assert [u for r in W for u in r['cipher'].split()] == re.sub(r'[{][^}]*[}]', ' ', b).split(), 'words.tsv does not cover ' + d
        for r in W:
            got = apply(k, r['cipher'].split()); plain = re.sub(r'\+\w+', '', got)
            assert got == r['key output'], (d, r, got)
            if r['status'] == 'read': assert fold(plain) == fold(r['word']), (d, r)
            if r['status'] == 'form': assert ' ' not in got and fold(plain)[0] == fold(r['word'])[0], (d, r)
        c = [sum(not MARK.fullmatch(u) for r in W for u in r['cipher'].split()), len(W)] + [sum(r['status'] == s for r in W) for s in S]
        T = [x + y for x, y in zip(T, c)]
        print(f"{d}: {c[0]} numbers; {c[1]} cipher words: {c[2]} from the key, {c[3]} from the key with the form from the clear text, {c[4]} from the clear text only, {c[5]} open")
    print(f"all: {T[0]} numbers; {T[1]} cipher words: {T[2]}, {T[3]}, {T[4]}, {T[5]}")
