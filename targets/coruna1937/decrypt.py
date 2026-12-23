"""python decrypt.py [--check]: key.tsv applied to transcription.txt, nothing corrected -> decryption.txt, alignment.tsv, COUNTS.json."""
import json, re, sys
import replay
k = replay.key(); H = replay.HERE
A = ['number\tplace_in_key_word\tkey_letter\treading\tby_key']; D = []; c = dict(numbers=0, numbers_by_key=0, cipher_words=0, by_key=0, holes=0)
R = [w for run in re.findall(r'⟨(.*?)⟩', replay.reading()['text'], re.S) for w in run.split()]
S = []   # reading, letter by letter: (letter or ch, marked)
for w in R:
    c['cipher_words'] += 1; c['holes' if '[' in w else 'by_key'] += 1
    m = False; w = w.lower().replace('á', 'a').replace('é', 'e').replace('í', 'i'); i = 0
    while i < len(w):
        if w[i] in '[]': m = w[i] == '['; i += 1; continue
        n = 2 if w[i:i + 2] in ('ch', 'rr') else 1; S.append((w[i:i + n], m)); i += n
x = iter(S)
for kind, a, p in replay.items():
    if kind == 'clear': D.append(' ' + a + ' '); continue
    v = replay.value(a, p, k); r, m = next(x); ok = v == r; c['numbers'] += 1; c['numbers_by_key'] += ok
    assert ok or m, (a, p, v, r)
    D.append(v if len(v) == 1 else f'({v})'); A.append(f"{a:02d}\t{p + 1}\t{v}\t{r}\t{'yes' if ok else 'no'}")
assert not list(x)
c['by_key_share'] = round(c['by_key'] / c['cipher_words'], 3); c['numbers_share'] = round(c['numbers_by_key'] / c['numbers'], 3)
c['holes_filled_by_office_copy'] = c['holes']; c['by_key_but_office_copy_differs'] = R.count('sesenta')
F = {'decryption.txt': '# key.tsv applied to transcription.txt, nothing corrected (decrypt.py). Capitals = typed in clear; (ch), (rr) = one number.\n' + re.sub(' +', ' ', ''.join(D)).strip() + '\n',
     'alignment.tsv': '\n'.join(A) + '\n', 'COUNTS.json': json.dumps(c, indent=1) + '\n'}
if '--check' in sys.argv:
    bad = [f for f in F if (H / f).read_text(encoding='utf-8') != F[f]]; print('DIFFERS ' + ' '.join(bad) if bad else 'same'); sys.exit(bool(bad))
for f in F: (H / f).write_text(F[f], encoding='utf-8')
print(json.dumps(c))
