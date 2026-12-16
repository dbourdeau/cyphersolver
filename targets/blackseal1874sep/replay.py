"""Replay of the RICE key on the 15 September 1874 notice (issue #2414).
Run from the repository root: python targets/blackseal1874sep/replay.py"""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
body = re.sub('[^A-Za-z]', '', ''.join(l for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))).upper()
segs = [tuple(l.split()) for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0].isdigit()]
segs = [(int(a), b) for a, b in segs]
out = []
for i, ch in enumerate(body, start=1):
    s = [x for x in segs if x[0] <= i][-1]
    out.append(chr((ord(ch) - 65 - (ord(s[1][(i - s[0]) % 4]) - 65)) % 26 + 65))
got = ''.join(out)
want = ''.join(''.join(l.split()) for l in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
print(len(body), 'letters; matches decryption.txt:', got == want)
print(got)
