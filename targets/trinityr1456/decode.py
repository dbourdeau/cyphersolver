"""Apply key.tsv to signs.tsv, nothing corrected. Standard library only.
    python decode.py                      write decryption.txt
    python decode.py --check [la.json.gz] compare with it and count; with the lexicon also 2,000 shuffled keys
(the lexicon is lang/lexicons/la.json.gz of the repository)"""
import gzip, json, pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent
K = {n: r.split('\t')[0] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] for n in r.split('\t')[1].split()}
rows = [l.split('\t') for l in (H / 'signs.tsv').read_text(encoding='utf-8').splitlines() if l[0] != '#'][1:]
dec = lambda s, K=K: ''.join('.' if x == '.' else K.get(x, '?') for x in s.split())
text = '# Output of the key, not corrected. ? = lost or unread sign. { } = struck out. The row numbers are those of signs.tsv.\n'
for f in dict.fromkeys(r[1] for r in rows):
    text += f'\nf. {f}\n' + ''.join(f"{r[0]}\t{'{' + dec(r[5]) + '}' if r[3] == 'yes' else dec(r[5])}\n" for r in rows if r[1] == f)
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
norm = lambda s: re.sub(r'[\[\].]', '', s.lower()).replace('v', 'u')
core = [r for r in rows if r[4] == 'yes']
bad = [f'{r[6]} (f. {r[1]}, key: {dec(r[5])})' for r in core if norm(dec(r[5])) != norm(r[6])]
print(len(core), 'cipher words,', sum(x != '.' for r in core for x in r[5].split()), 'signs;', len(core) - len(bad), 'words whole; not:', '; '.join(bad))
if len(sys.argv) > 2:
    lex = json.load(gzip.open(sys.argv[2], 'rt', encoding='utf-8'))
    lex = {w.lower().replace('v', 'u').replace('j', 'i') for w in lex}
    test = sorted({r[5].replace('qTail', 'qStroke') for r in core if '?' not in r[5] and len(r[5].replace(' .', '').split()) >= 4})
    hits = lambda K: sum(dec(s, K) in lex for s in test)
    names = [n for n in K if n != 'qTail']; val = [K[n] for n in names]; rng = random.Random(1); s = []
    for _ in range(2000): rng.shuffle(val); s.append(hits(dict(zip(names, val))))
    print(f'{hits(K)} of {len(test)} different longer words in the Latin list; 2,000 shuffled keys: mean {sum(s) / len(s):.1f}, best {max(s)}')
sys.exit(not same)
