"""Apply the key to transcription.txt, check it against witnesses.tsv and count the words. Python standard library only.

    python decode.py           writes decryption.txt (the unedited output of the key)
    python decode.py --check   makes it again, compares it, checks every letter against the witnesses, counts the words

transcription.txt: [x] = a letter that the key needs but no reading of the print shows. It is not decoded (? in the output),
and its word is a hole. Every other letter stands in at least one reading of the print (witnesses.tsv)."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' and '\t' in l)


def plain(c, i): return KEY[c]


lines = [l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
i, dec = 0, []
for l in lines:
    s = ''
    for t in re.findall(r'\[.\]|.', l):
        if len(t) == 3: s += '?'; i += 1
        elif t.isalnum(): p = plain(t.lower(), i); s += p.upper() if t.isupper() else p; i += 1
        else: s += t
    dec.append(s)
out = '# Output of the key, not corrected. ? = a letter not seen in any reading of the print.\n' + '\n'.join(dec) + '\n'
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
bad = f.read_text(encoding='utf-8') != out
print('decryption.txt', 'DIFFERS' if bad else 'same')
W = list(csv.DictReader(open(H / 'witnesses.tsv', encoding='utf-8'), delimiter='\t'))
T = [re.findall(r'\[.\]|[A-Za-z0-9]', w) for w in re.split(r'[\s\-]+', ' '.join(lines)) if re.search(r'\w', w)]
if len(T) != len(W): bad = True; print('word counts differ', len(T), len(W))
for t, r in zip(T, W):
    for k, c in enumerate(t):
        seen = any(len(v) == len(t) and v[k].lower() == c.strip('[]').lower() for n, v in r.items() if n not in ('no', 'word') and v)
        if seen == (len(c) == 3): bad = True; print('mark is wrong:', r['no'], ''.join(t))
R = ' '.join(l for l in (H / 'reading.md').read_text(encoding='utf-8').splitlines() if l.startswith('>')).replace('>', '')
flat = lambda s: re.sub(r'[^a-z?]', '', s.lower())
a, b = flat(' '.join(dec)), flat(R)
if len(a) != len(b) or any(x != y and x != '?' for x, y in zip(a, b)): bad = True; print('reading DIFFERS')
ws = [w for w in re.split(r'[\s\-]+', R) if re.search(r'\w', w)]; h = sum('[' in w for w in ws)
print(f'{len(ws)} words, {h} holes, {(len(ws) - h) / len(ws):.3f}')
sys.exit(bad)
