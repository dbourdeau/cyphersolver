"""Apply key.tsv to the seven transcriptions, count what is read, and check the files against each other. Standard library only.

    python decode.py            writes decryption_<date>.txt (the unedited output of the key) and validation.tsv
    python decode.py --check    makes them again and compares, compares reading_<date>.md word by word, prints the counts

Lines starting with # are comments. A name cut short with stars or dots is not a word.
In a reading, a word with [ ] departs from the key and is a hole."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1878-02-05', '1878-02-10', '1878-02-17', '1878-02-22', '1878-03-15', '1878-03-22', '1878-03-23')
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
CUT = re.compile(r'(\[?[A-Za-z]\]?)?(\*{2,}|\.{4,})[a-z]*')          # O******, ......., J.......dk, [E]........ch


def apply(s):
    """The key letter by letter. A sign without a value (capital J) stays as printed."""
    return ''.join((KEY.get(c.lower(), c.lower()).upper() if c.isupper() else KEY.get(c, c)) for c in s)


def texts(kind, ext):
    """{date: [lines]} of the files <kind>_<date>.<ext>, comments left out."""
    return {d: [l.strip() for l in (H / f'{kind}_{d}.{ext}').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#')] for d in DATES}


def words(lines):
    """Words of a notice, line-end division joined, stops dropped, cut names left out."""
    s = '\n'.join(lines).replace('-\n', '').replace('\n', ' ')
    s = CUT.sub(' ', s)
    return re.findall(r'[A-Za-z\[\]]*[A-Za-z][A-Za-z\[\]]*', s)


def build():
    t, files = texts('transcription', 'txt'), {}
    pairs = '# model: de-modern\n# source: transcription_<date>.txt and key.tsv, whole words only, capital J left out (decode.py)\n'
    for k, v in t.items():
        files[f'decryption_{k}.txt'] = '# Output of key.tsv, not corrected.\n\n' + '\n'.join(apply(l) for l in v) + '\n'
        pairs += f'# {k}\n' + ''.join(f'{c}\t{KEY[c]}\n' for w in words(v) for c in w.lower() if c in KEY)
    files['validation.tsv'] = pairs
    return t, files


if __name__ == '__main__':
    T, files = build()
    if '--check' not in sys.argv:
        for name, text in files.items():
            with open(H / name, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
        sys.exit()
    bad = False
    for name, want in files.items():
        same = (H / name).read_text(encoding='utf-8') == want
        bad |= not same
        print(name, 'same' if same else 'DIFFERS')
    slips = [l.split('\t') for l in (H / 'slips.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    R = texts('reading', 'md')
    N = M = L = 0
    seen = set()
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, 'word counts differ', len(a), len(r))
        fixed = []
        for x, y in zip(a, r):
            seen |= set(x.lower()) if '[' not in y else set()
            if '[' in y:
                fixed.append((x, apply(x), re.sub(r'[\[\]]', '', y)))
            elif apply(x) != y:
                bad = True
                print(k, 'not marked:', x, apply(x), y)
        listed = [(s[1], s[2]) for s in slips if s[0] == k]
        if [(x, d) for x, d, _ in fixed] != listed:
            bad = True
            print(k, 'slips.tsv does not match the reading', listed, fixed)
        n, h = len(r), len(fixed)
        N, M, L = N + n, M + h, L + sum(map(len, a))
        print(f'{k}: {n} words, {sum(map(len, a))} letters; {n - h} as the key gives them ({(n - h) / n:.3f}), {h} after a correction')
    print(f'all: {N} words, {L} letters; {N - M} as the key gives them ({(N - M) / N:.3f}), {M} after a correction, 0 unread')
    print('cipher letters in the words that need no correction:', len(seen), ''.join(sorted(seen)))
    print('cipher letters that never occur:', ' '.join(c for c in KEY if c not in ''.join(''.join(words(v)).lower() for v in T.values())))
    sys.exit(bad)
