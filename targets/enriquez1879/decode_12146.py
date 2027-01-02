"""Apply the key to transcription_12146.txt and count the words. Python standard library only.

    python decode_12146.py           writes decryption_12146.txt, the unedited output of the key
    python decode_12146.py --check   makes it again, compares, checks words_12146.tsv against it and prints the counts

{ } = in clear on the sheet, not counted. ? = a number without a value.
words_12146.tsv divides the cipher into words. status: read = the key gives every letter; mended = the key gives something else (a hole);
clear copy = the clear copy of the time gives the word although a number departs from the key; mark = 60, 80 or 90, no letter, not counted as a word."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
KEY = {}
for r in rows('key.tsv'): KEY.setdefault(r.get('key') or '', {})[r.get('sign') or r.get('code') or r.get('group')] = r['letter']
def docs():
    p = re.split(r'^@(.+?)(?: = key (\w+))?$', text('transcription_12146.txt'), flags=re.M)[1:]
    return {p[i]: (KEY[p[i + 1] or ''], p[i + 2].strip()) for i in range(0, len(p), 3)}
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '#')) if c.isalnum() or c == '#')
def output():
    o = ['# Output of the key, not corrected. Words in { } stand in clear on the sheet. ? = no value.']
    for d, (key, b) in docs().items():
        o.append('@' + d)
        parts = re.split(r'([{][^}]*[}])', ' '.join(b.split()))
        o.append(' '.join(x if x[:1] == '{' else ''.join(key.get(u, '?') for u in x.split()) for x in parts if x.strip()))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    if '--check' not in sys.argv:
        open(H / 'decryption_12146.txt', 'w', encoding='utf-8', newline='\n').write(output()); sys.exit()
    assert text('decryption_12146.txt') == output(), 'decryption_12146.txt differs'
    T = [0] * 5
    for d, (key, b) in docs().items():
        W = [r for r in rows('words_12146.tsv') if r['document'] == d]
        assert [u for r in W for u in r['cipher'].split()] == re.sub(r'[{][^}]*[}]', ' ', b).split(), 'words_12146.tsv does not cover ' + d
        for r in W:
            got = ''.join(key.get(u, '?') for u in r['cipher'].split())
            assert got == r['key output'], (d, r, got)
            assert ('?' not in got and fold(got) == fold(r['word'])) == (r['status'] == 'read'), (d, r, got)
        n = sum(len(r['cipher'].split()) for r in W); s = [r['status'] for r in W if r['status'] != 'mark']
        c = [n, len(s), s.count('read'), s.count('clear copy'), s.count('mended')]; T = [x + y for x, y in zip(T, c)]
        print(f"{d}: {c[0]} numbers; {c[1]} cipher words: {c[2]} from the key, {c[3]} from the clear copy only, {c[4]} holes")
    print(f"all: {T[0]} numbers; {T[1]} cipher words: {T[2]} from the key, {T[3]} from the clear copy only, {T[4]} holes")
