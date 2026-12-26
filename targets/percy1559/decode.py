"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, count words and signs against reading.md, shuffle control"""
import pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent
K, order = {'H^': '[Knox]', **{n: '-' for n in 'YXP6'}}, []
for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:10]:
    s, plain, under, dot = r.split('\t')[:4]
    order.append(s)
    for m, v in (('', plain), ('_', under), ('.', dot)): K[s + m] = v or '?'
K['Ii'] = K['F']
norm = lambda s: s.replace(':', '.')
rows = [l.split()[:1] + [l.split()[1:]] for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l.startswith('(')]
text = '# Output of the key, not corrected. - = null. No word breaks: the tracing marks none.\n' + ''.join(
    f"{n}\t{''.join(K[norm(s)] for s in t)}\n" for n, t in rows)
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
read = dict(re.findall(r'^(\(\d\)) (.*)$', (H / 'reading.md').read_text(encoding='utf-8'), re.M))
pairs, sure, slip = [], [], []
for n, t in rows:
    t = [s for s in t if K[norm(s)] != '-']; i = 0
    for word in re.sub(r'[{}+.]', '', read[n]).split():
        if word == '[Knox]': assert t[i] == 'H^'; i += 1; sure.append(word); continue
        p = list(zip(t[i:i + len(word)], word.lower().replace('w', 'u'))); i += len(word); pairs += p
        (sure if all(K[norm(s)] == c for s, c in p) else slip).append(word)
    assert i == len(t)
ok = sum(K[norm(s)] == c for s, c in pairs)
print(f'{len(sure)} of {len(sure) + len(slip)} words by the key alone; with a slip: {", ".join(slip)}')
print(f'{ok} of {len(pairs)} letter signs give the letter of the reading')
rng = random.Random(1); r = []
tab = [[K.get(s + m, '?') for s in order] for m in ('', '_', '.')]
for _ in range(5000):
    o = order[:]; rng.shuffle(o)
    k = {s + m: v for m, row in zip(('', '_', '.'), tab) for s, v in zip(o, row)}; k['Ii'] = k['F']
    r.append(sum(k[norm(s)] == c for s, c in pairs))
print(f'5,000 other orders of the nine shapes: mean {sum(r) / len(r):.1f}, best {max(r)}')
sys.exit(not same)
