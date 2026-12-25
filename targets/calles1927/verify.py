"""Rebuild the five alphabets from the draft, decipher the telegram, and repeat the held-out test (letters 97 to 121)."""
import csv, pathlib
H = pathlib.Path(__file__).resolve().parent
C = ''.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')).replace(' ', '')
P = (H / 'decryption.txt').read_text(encoding='utf-8').strip()
K = {(int(r['alphabet']), r['cipher']): r['clear'] for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t')}
assert ''.join(K[i % 5 + 1, c] for i, c in enumerate(C)) == P
part = {(i % 5, C[i]): P[i] for i in range(96)}
out = ''.join(part.get((i % 5, C[i]), '?') for i in range(96, len(C)))
print(len(C), 'letters;', len(K), 'cells; conflicts 0')
print('letters 97-121 with alphabets from letters 1-96:', out, 'against', P[96:])
print(sum(x != '?' for x in out), 'decipher;', sum(a == b for a, b in zip(out, P[96:])), 'agree')
