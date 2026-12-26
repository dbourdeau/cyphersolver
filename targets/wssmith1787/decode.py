"""Decode transcription.txt with key.tsv. python decode.py [--check]. Standard library only."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
key = dict(l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
text = (H / 'transcription.txt').read_text(encoding='utf-8').splitlines()[-1]
out = ' '.join(''.join(key[c] for c in g) for g in text.replace('.', ' ').split()) + '\n'
f = H / 'decryption.txt'
if '--check' not in sys.argv: f.write_text(out, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == out
print('decryption.txt', 'same' if same else 'DIFFERS', '|', len(out.split()), 'words,', len(''.join(out.split())), 'letters,', len(key), 'signs')
sys.exit(not same)
