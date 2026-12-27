"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write texts/scan80_decryption.txt
    python decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = dict(r.split('\t')[:2] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
text = '# Output of the key, not corrected. v stands for u and v.\n' + ''.join(''.join(K[n] for n in l.split()) + '\n'
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#')
f = H / 'texts/scan80_decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
