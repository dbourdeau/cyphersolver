"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again and compares; then compares words.tsv with it and with reading.md

transcription.txt: signs separated by spaces, ( ) signs joined on one stem, / line end, · a dot on the page.
Signs that are not in key.tsv (the numerals 3 4 6 7, ✳ for sal ammoniac, and ᛅ) are left as they are; ᛅ is printed ?."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l.split('\t') for l in (H / f).read_text(encoding='utf-8').splitlines()[1:] if l]
KEY = {r[0]: r[1] for r in rows('key.tsv')}
NUM = {'4': 'l', '7': 'u', '3': 'e'}      # f. 11v only: "lune" is confirmed by the clear text at the foot of the page


def one(s):
    out = ''.join(KEY[c].upper() if c in KEY else '?' if c == 'ᛅ' else c for c in s if c not in ' ()')
    return out.replace('/', ' / ')


norm = lambda w: re.sub(r'[^a-z✳?]', '', w.lower())

if __name__ == '__main__':
    T, k = [], None
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('@ '): k = l[5:]
        elif k and l.strip(): T.append((k, l))
    out, k = '# Output of the key, not corrected.\n', None
    for leaf, l in T:
        if leaf != k: out += f'\n@ f. {leaf}\n'; k = leaf
        out += one(l) + '\n'
    f = H / 'decryption.txt'
    if '--check' not in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
    bad = f.read_text(encoding='utf-8') != out
    print('decryption.txt', 'DIFFERS' if bad else 'same')
    R = rows('words.tsv'); n = holes = notes = 0
    read = re.sub(r'[^a-z✳?]', '', (H / 'reading.md').read_text(encoding='utf-8').lower().replace('v', 'u'))
    if len(R) != len(T): bad = True; print('entry counts differ')
    for (leaf, l), r in zip(T, R):
        n += int(r[3]); holes += int(r[4]); notes += int(r[3]) - ('"a f' in r[5]) if len(r) > 5 and r[5] and 'foot' not in r[5] else 0
        x = one(l)
        if (leaf, x) != (r[0], r[1]): bad = True; print('table differs:', leaf, x, r[1])
        if leaf == '11v': x = ''.join(NUM.get(c, c) for c in x)
        w = norm(r[2]).replace('v', 'u')
        if r[4] == '0' and norm(x).replace('v', 'u') != w: bad = True; print('not marked:', leaf, x, r[2])
        if w not in read: bad = True; print('not in reading.md:', leaf, r[2])
    s = sum(c in KEY for _, l in T for c in l)
    print(f'all: {n} words, {s} letter signs, {holes} holes, {(n - holes) / n:.3f}; {notes} words with an early note')
    sys.exit(bad)
