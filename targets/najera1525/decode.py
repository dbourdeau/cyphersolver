"""Apply key.tsv to transcription.txt and count the words. Python standard library only.

    python decode.py           writes decryption.txt, the unedited output of the key
    python decode.py --check   makes it again, compares, checks words.tsv against it and prints the counts

words.tsv divides the cipher into words; one letter group can stand for several (column words). status: read = every sign has a value
seen with a decipherment of the time or given by Gayangos; other copy = a slip, the original of the same letter gives the word;
mended = a hole: a letter group known by the sense only, or a slip. i = i, j, y; u = u, v."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
def text(n): return (H / n).read_text(encoding='utf-8')
def rows(n): return list(csv.DictReader([l for l in text(n).splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
T = {r['sign']: r for r in rows('key.tsv')}; KEY = {k: '' if r['letter'] == '-' else r['letter'] for k, r in T.items()}
KEY['+ao'] = KEY['AO'] = 'r'
def val(t):
    t = t.rstrip('?')
    return val(t[:-3]) + 'r' if t.endswith('+ao') and t != '+ao' else KEY[t]
def docs():
    p = re.split(r'^@(.+)$', text('transcription.txt'), flags=re.M)[1:]
    return {p[i]: p[i + 1].split('\n') for i in range(0, len(p), 2)}
def output():
    o = ['# Output of the key, not corrected, line by line. A letter group stands between spaces.']
    for d, ls in docs().items():
        o.append('@' + d)
        o += [re.sub(' +', ' ', ''.join(' ' + val(t) + ' ' if t.isalpha() and t.islower() else val(t) for t in l.split())).strip() for l in ls if l.strip()]
    return '\n'.join(o) + '\n'
if __name__ == '__main__':
    if '--check' not in sys.argv:
        open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(output()); sys.exit()
    assert text('decryption.txt') == output(), 'decryption.txt differs'
    W = rows('words.tsv')
    for d, ls in docs().items():
        w = [r for r in W if r['document'] == d]
        assert [t for r in w for t in r['cipher'].split()] == ' '.join(ls).split(), 'words.tsv does not cover ' + d
        for r in w:
            assert re.sub('[ .]', '', ''.join(val(t) for t in r['cipher'].split())) == r['key output'] == re.sub('[ .]', '', r['word']), r
            assert (any(T.get(t, {}).get('grade') == 'context' for t in r['cipher'].split())) <= (r['status'] == 'mended'), r
        n = sum(int(r['words']) for r in w); h = sum(int(r['words']) for r in w if r['status'] == 'mended')
        print(f"{d}: {sum(len(l.split()) for l in ls)} signs; {n} words, {h} holes, {100 * (n - h) / n:.1f}% read")
