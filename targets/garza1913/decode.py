"""One number, one letter (key.tsv). Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
rows = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
text, f = ''.join(r[0] + '\t' + ''.join(K[c] for c in r[2].split('-')) + '\n' for r in rows), H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text
    print('same' if ok else 'DIFFERS', sum(len(r[2].split('-')) for r in rows), 'numbers'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
