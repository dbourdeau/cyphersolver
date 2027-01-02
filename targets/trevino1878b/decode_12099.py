"""Apply the key to transcription_12099.txt and count the words. Python standard library only.

    python decode_12099.py           writes decryption_12099.txt, the unedited output of the key
    python decode_12099.py --check   makes it again, compares, checks words_12099.tsv against it and prints the counts

{ } = in clear on the sheet, not counted. ? = a number without a value.
words_12099.tsv divides the cipher into words. status: read = the key gives the word; mended = a hole, as many words as the note says, else one (the numbers do not give it and no clear copy settles it);
clear copy = the clear copy of the time gives the word although the numbers depart from the key.
For a code number the key gives a word or its stem; the reading has the form that the ending mark asks for."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
KEYS = ['key_additions_12099.tsv', 'key_additions_12358-12749.tsv', 'key_additions_11891-92.tsv', 'key.tsv']
ENDINGS = r'\d{0,2}(?:cs|qsqs|qs)'      # marks after a code number (plural, person and tense), shown with +
SEP = ' '
def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
KEY = {}
for n in KEYS:
    for l in text(n).splitlines():
        c = l.split('\t')
        if l[:1] != '#' and len(c) > 1 and c[1] not in ('', '-', '?'): KEY.setdefault(c[0], c[1])
def docs():
    p = re.split(r'^@(.+)$', re.sub(r'^#.*$', '', text('transcription_12099.txt'), flags=re.M), flags=re.M)[1:]
    return {p[i]: p[i + 1].strip() for i in range(0, len(p), 2)}
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '#')) if c.isalnum() or c == '#')
def value(units):
    if units in KEY: return KEY[units]
    return SEP.join('+' + u if ENDINGS and re.fullmatch(ENDINGS, u) else KEY.get(u, '?') for u in units.split())
def output(R):
    o = ['# Output of the key, not corrected. Words in { } stand in clear on the sheet. ? = no value.']
    for d, b in docs().items():
        W = iter([r for r in R if r['document'] == d]); o.append('@' + d); line = []; left = 0
        for x in re.findall(r'[{][^}]*[}]|\S+', b):
            if x[0] == '{': line.append(x); continue
            if not left: r = next(W); left = len(r['cipher'].split()); line.append(value(r['cipher']))
            left -= 1
        o.append(' '.join(line))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    R = rows('words_12099.tsv')
    if '--check' not in sys.argv:
        open(H / 'decryption_12099.txt', 'w', encoding='utf-8', newline='\n').write(output(R)); sys.exit()
    assert text('decryption_12099.txt') == output(R), 'decryption_12099.txt differs'
    T = [0] * 5
    for d, b in docs().items():
        W = [r for r in R if r['document'] == d]
        assert [u for r in W for u in r['cipher'].split()] == re.sub(r'[{][^}]*[}]', ' ', b).split(), 'words_12099.tsv does not cover ' + d
        for r in W:
            got = value(r['cipher']); assert got == r['key output'], (d, r, got)
            if r['status'] == 'read': assert '?' not in got, (d, r, got)
        n = sum(1 for r in W for u in r['cipher'].split() if re.search(r'\d', u) and not re.fullmatch(ENDINGS, u)); s = [r['status'] for r in W for _ in range(int((re.match(r'(\d+) words', r['note']) or [0, 1])[1]))]
        c = [n, len(s), s.count('read'), s.count('clear copy'), s.count('mended')]; T = [x + y for x, y in zip(T, c)]
        print(f"{d}: {c[0]} numbers; {c[1]} cipher words: {c[2]} from the key, {c[3]} from the clear copy only, {c[4]} holes")
    print(f"all: {T[0]} numbers; {T[1]} cipher words: {T[2]} from the key, {T[3]} from the clear copy only, {T[4]} holes")
