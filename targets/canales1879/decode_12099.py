"""Apply the key to transcription_12099.txt and count the words. Python standard library only.

    python decode_12099.py           writes decryption_12099.txt, the unedited output of the key
    python decode_12099.py --check   makes it again, compares, checks words_12099.tsv against it and prints the counts

{ } = in clear on the sheet, not counted. ? = a sign without a value.
words_12099.tsv divides the cipher into words; a number that stands for a word or a name counts as one word. status: read = the key gives the word; clear copy = a clear copy or decipherment of the
time gives the word although the signs depart from the key; mended = a hole, as many words as the note says, else one (the signs do not give it and no clear copy settles it);
stray = signs left over, that belong to no word; repeat = the sender or the clerk wrote the word twice. The last two are not counted."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
KEYS = [('key_12099.tsv', None), ('key.tsv', None), ('key_additions_11891-92.tsv', None)]      # (file, which alphabet of the file, or None)
S = '_12099'
def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
KEY = {}
for n, part in KEYS:
    for l in text(n).splitlines():
        c = l.split('\t')
        if l[:1] == '#' or part and c[0] != part: continue
        if part: c = c[1:]
        if len(c) > 1 and c[1] not in ('', '-', '?'): KEY.setdefault(c[0], c[1])
def docs():
    p = re.split(r'^@(.+)$', re.sub(r'^#.*$', '', text(f'transcription{S}.txt'), flags=re.M), flags=re.M)[1:]
    return {p[i]: p[i + 1].strip() for i in range(0, len(p), 2)}
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '#').replace('h/n', '%')) if c.isalnum() or c in '#%')
def same(a, b): return len(a) == len(b) and all(x == y or x == '%' and y in 'hn' for x, y in zip(a, b))
def value(units): return ''.join(KEY.get(u, '?') for u in units.split()).replace('<space>', '')
def output(R):
    o = ['# Output of the key, not corrected. Words in { } stand in clear on the sheet. ? = no value.']
    for d, b in docs().items():
        W = iter([r for r in R if r['document'] == d and r['cipher']]); o.append('@' + d); line = []; left = 0
        for x in re.findall(r'[{][^}]*[}]|\S+', b):
            if x[0] == '{': line.append(x); continue
            if not left: r = next(W); left = len(r['cipher'].split()); line.append(value(r['cipher']))
            left -= 1
        o.append(' '.join(line))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    R = rows(f'words{S}.tsv')
    if '--check' not in sys.argv:
        open(H / f'decryption{S}.txt', 'w', encoding='utf-8', newline='\n').write(output(R)); sys.exit()
    assert text(f'decryption{S}.txt') == output(R), 'the decryption differs'
    T = [0] * 5
    for d, b in docs().items():
        W = [r for r in R if r['document'] == d]
        assert [u for r in W for u in r['cipher'].split()] == re.sub(r'[{][^}]*[}]', ' ', b).split(), 'the word list does not cover ' + d
        for r in W:
            got = value(r['cipher']); assert got == r['key output'], (d, r, got)
            if r['status'] == 'read': assert '?' not in got and same(fold(got), fold(r['word'])), (d, r, got)
        n = sum(len(r['cipher'].split()) for r in W); s = [r['status'] for r in W for _ in range(int((re.match(r'(\d+) words', r['note']) or [0, 1])[1]))]
        c = [n, len(s) - s.count('stray') - s.count('repeat'), s.count('read'), s.count('clear copy'), s.count('mended')]; T = [x + y for x, y in zip(T, c)]
        print(f"{d}: {c[0]} signs; {c[1]} cipher words: {c[2]} from the key, {c[3]} from the clear copy only, {c[4]} holes")
    print(f"all: {T[0]} signs; {T[1]} cipher words: {T[2]} from the key, {T[3]} from the clear copy only, {T[4]} holes")
