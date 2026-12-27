"""R731: the signs of R731_signs.txt against Thaly's table T.Rak.100. Standard library only.
alignment.tsv sets a letter under each sign: ? = not read, _ = second loop of u or a pen link.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, count, and test the table against shuffled tables"""
import pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent
tsv = lambda n: [l.split('\t') for l in (H / n).read_text(encoding='utf-8').splitlines()[1:]]
K = {r[0]: set(r[1].split()) for r in tsv('key_match.tsv')}
rows = tsv('alignment.tsv')
signs = [l.strip() for l in (H / 'R731_signs.txt').read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']
signs = [l.split(' ')[0] for l in signs if '[' not in l and not l.startswith('P1') and not l.startswith('P2') and not l.startswith('P3')]
assert signs == [r[1] for r in rows], 'alignment.tsv does not follow R731_signs.txt'
def count(K):
    n = dict(agree=0, deviate=0, link=0, open=0)
    for _, s, p in rows:
        assert len(s) == len(p)
        for i, (a, b) in enumerate(zip(s, p)):
            if b == '?': n['open'] += 1
            elif b == '_': n['link'] += 1
            elif b in K.get(a, ()) or (a == 'a' and b == 'u' and s[i + 1:i + 2] == 'a'): n['agree'] += 1
            else: n['deviate'] += 1
    return n
text = '# A letter under each sign, chosen among those that the table allows for the code (key_match.tsv). ? = not read.\n' + ''.join(f'{n}\t{p}\n' for n, _, p in rows)
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
n = count(K); T = sum(n.values())
print(T, 'signs:', n, f'| agree {n["agree"] / T:.0%}')
rng = random.Random(1); v = list(K.values()); r = []
for _ in range(5000): rng.shuffle(v); r.append(count(dict(zip(K, v)))['agree'])
print(f'5,000 shuffled tables: mean {sum(r) / len(r):.0f}, best {max(r)}')
sys.exit(not same)
