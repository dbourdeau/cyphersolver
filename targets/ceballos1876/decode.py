"""Apply key.tsv to transcription.txt and count the words. Python standard library only.

    python decode.py           writes decryption.txt, the unedited output of the key
    python decode.py --check   makes it again, compares, checks words.tsv against it and prints the counts

{ } = in clear on the sheet, not counted. ? = a sign without a value.
words.tsv divides the cipher into words. status: read = the key gives every letter; mended = the key gives something else (a hole);
clear copy = the clear copy of the time gives the word although a sign departs from the key."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t'))
KEY = {r['sign']: r['letter'] for r in rows('key.tsv')}
def docs():
    p = re.split(r'^@(.+)$', text('transcription.txt'), flags=re.M)[1:]
    return {p[i]: p[i + 1].strip() for i in range(0, len(p), 2)}
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum() or c == '?')
def output():
    o = ['# Output of the key, not corrected. Words in { } stand in clear on the sheet. ? = no value.']
    for d, b in docs().items():
        o.append('@' + d)
        parts = re.split(r'([{][^}]*[}])', ' '.join(b.split()))
        o.append(' '.join(x if x[:1] == '{' else ''.join(KEY.get(u, '?') for u in x.split()) for x in parts if x.strip()))
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    if '--check' not in sys.argv:
        open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(output()); sys.exit()
    assert text('decryption.txt') == output(), 'decryption.txt differs'
    for d, b in docs().items():
        W = [r for r in rows('words.tsv') if r['document'] == d]
        assert [u for r in W for u in r['cipher'].split()] == re.sub(r'[{][^}]*[}]', ' ', b).split(), 'words.tsv does not cover ' + d
        for r in W:
            got = ''.join(KEY.get(u, '?') for u in r['cipher'].split())
            assert got == r['key output'], (d, r, got)
            assert (fold(got) == fold(r['word'])) == (r['status'] == 'read'), (d, r, got)
        n = sum(len(r['cipher'].split()) for r in W); s = [r['status'] for r in W]
        print(f"{d}: {n} signs; {len(W)} cipher words: {s.count('read')} from the key, {s.count('clear copy')} from the clear copy only, {s.count('mended')} holes")
