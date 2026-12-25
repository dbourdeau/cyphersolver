"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again and compares; then checks reading.md against it

transcription.txt: "@ name" starts a text; {word} stands in clear; <x> is a note of the typed copy, left out; the rest is cipher.
decryption.txt: a cipher letter that is not in key.tsv is shown as "?".
reading.md: "## name" starts a text; {word} stands in clear and is not counted; a word with [ ] departs from the key or is
open, and counts as a hole. Every other word must stand in the output of the key, in order
(one stray letter after a word is allowed)."""
import re, sys, pathlib
H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
PLAIN = str.maketrans('áéíóúüñ', 'aeiouun')


def one(s):
    out = ''
    for p in re.split(r'(\{[^}]*\}|<[^>]*>)', s):
        if p[:1] == '{': out += p
        elif p[:1] == '<': continue
        else: out += ''.join(KEY.get(c, '?') if c.isalpha() else c for c in p.lower())
    return out


def texts(name, mark):
    d, k = {}, None
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if l.startswith(mark): k = l[len(mark):].strip(); d[k] = []
        elif k and l.strip(): d[k].append(l.strip())
    return {k: ' '.join(v) for k, v in d.items()}


def norm(w): return re.sub(r'[^a-z]', '', w.lower().translate(PLAIN))


if __name__ == '__main__':
    T = texts('transcription.txt', '@ ')
    out = '# Output of the key, not corrected. Words in { } stand in clear on the page.\n' + ''.join(f'\n@ {k}\n{one(v)}\n' for k, v in T.items())
    f = H / 'decryption.txt'
    if '--check' not in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
    bad = f.read_text(encoding='utf-8') != out
    print('decryption.txt', 'DIFFERS' if bad else 'same')
    R = texts('reading.md', '## '); N = M = 0
    for k, v in T.items():
        a = re.sub(r'[^a-z?]', '', re.sub(r'\{[^}]*\}', '', one(v)))
        r = [w for w in re.sub(r'\{[^}]*\}', ' ', R[k]).split() if norm(w)]
        h = sum('[' in w for w in r); N += len(r); M += h
        rx = [f'.{{0,{len(norm(w)) + 5}}}?' if '[' in w else re.escape(norm(w)) + '.?' for w in r]
        if not re.fullmatch(''.join(rx), a):
            bad = True; n = next(i for i in range(1, len(rx) + 1) if not re.match(''.join(rx[:i]), a))
            print(k, 'not in the output at this place:', r[n - 1])
        print(f'{k}: {len(r)} cipher words, {h} holes, {(len(r) - h) / len(r):.3f}')
    print(f'all: {N} cipher words, {M} holes, {(N - M) / N:.3f}')
    sys.exit(bad)
