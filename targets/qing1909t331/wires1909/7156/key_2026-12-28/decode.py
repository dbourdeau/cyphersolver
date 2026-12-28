"""Decodes transcription.txt with key.tsv: python decode.py (prints decryption.txt); python decode.py --check compares.
The figures are cut into codes of four; the first code, 3163, is the book marker."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
s = ''.join(''.join(l.split()) for l in open(H / 'transcription.txt', encoding='utf-8') if not l.startswith('#'))
key = dict(l.split('\t')[:2] for l in open(H / 'key.tsv', encoding='utf-8') if l[0].isdigit())
codes = [s[i:i + 4] for i in range(0, len(s), 4)][1:]
out = ''.join(key.get(c, f'[{c}]') for c in codes) + '\n'
out += f'{sum(c in key for c in codes)} of {len(codes)} codes have a value\n'
if '--check' in sys.argv:
    ok = (H / 'decryption.txt').read_text(encoding='utf-8') == out
    print('same' if ok else 'DIFFERENT'); sys.exit(not ok)
sys.stdout.reconfigure(encoding='utf-8'); print(out, end='')
