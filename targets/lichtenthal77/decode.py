"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again and compares; then compares reading.md with it word by word

transcription.txt: "@ name" starts a text; {word} stands in clear; other text is cipher.
reading.md: "## name" starts a text; a word with [ ] departs from the key or is open and counts as a hole."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
MODE = 'letters'          # letters | signs (signs separated by spaces, / between words)
SAME = [('b', 'a'), ('f', 'e'), ('k', 'i'), ('p', 'o'), ('x', 'u')]          # letters the key cannot tell apart, e.g. b is both a and b
DIVIDED = True    # False: the word breaks of the page are not those of the text
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
SIGNS = sorted(KEY, key=len, reverse=True)


def one(s):
    if MODE == 'signs':
        return ' '.join(''.join(KEY.get(x, '(' + x + ')') for x in w.split()) for w in s.split(' / '))
    out, i = '', 0
    while i < len(s):
        if s[i] == '{':
            j = s.index('}', i); out += s[i + 1:j]; i = j + 1; continue
        for c in SIGNS:
            if s[i:i + len(c)].lower() == c:
                out += KEY[c].upper() if s[i:i + len(c)][0].isupper() else KEY[c]; i += len(c); break
        else:
            out += s[i]; i += 1
    return out


def texts(name, mark):
    d, k = {}, None
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith(mark): k = l[len(mark):].strip(); d[k] = []
        elif k and l.strip(): d[k].append(l.strip())
    return d


def norm(w):
    w = re.sub(r"[^\w()?]", '', w.lower())
    for a, b in SAME: w = w.replace(a, b)
    return w


if __name__ == '__main__':
    T = texts('transcription.txt', '@ ')
    out = '# Output of the key, not corrected.\n' + ''.join(f'\n@ {k}\n' + '\n'.join(one(l) for l in v) + '\n' for k, v in T.items())
    f = H / 'decryption.txt'
    if '--check' not in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
    bad = f.read_text(encoding='utf-8') != out
    print('decryption.txt', 'DIFFERS' if bad else 'same')
    R = texts('reading.md', '## '); N = M = 0
    for k, v in T.items():
        a = [w for w in ' '.join(one(l) for l in v).split() if norm(w)]
        r = [w for w in ' '.join(R[k]).split() if norm(w)]
        h = sum('?' in w for w in r) if k == 'line 1' else sum('[' in w for w in r); N += len(r); M += h   # line 1: all words in [ ], its holes have a ?
        if DIVIDED:
            if len(a) != len(r): bad = True; print(k, 'word counts differ', len(a), len(r))
            for x, y in zip(a, r):
                if '[' not in y and norm(x) != norm(y): bad = True; print(k, 'not marked:', x, y)
        elif not h and norm(''.join(a)) != norm(''.join(r)): bad = True; print(k, 'reading differs')
        print(f'{k}: {len(r)} words, {h} holes, {(len(r) - h) / len(r):.3f}')
    print(f'all: {N} words, {M} holes, {(N - M) / N:.3f}')
    sys.exit(bad)
