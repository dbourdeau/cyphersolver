"""Vigenere: plain = cipher - key. Key from key.tsv (first letter and step). Standard library only.
    python decode.py            write texts/*_decryption.txt
    python decode.py --check    compare with them"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
bad = 0
for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    n, start, step, key = r.split('\t')[:4]
    k = ''.join(chr((ord(start) - 65 + int(step) * i) % 26 + 65) for i in range(13))
    assert k == key
    rows = [l for l in (H / f'texts/{n}_transcription.txt').read_text(encoding='utf-8').split('\n') if l and l[0] != '#']
    o, i = [], 0
    for l in rows:
        o.append(''.join(chr((ord(c) - ord(k[(i + j) % 13])) % 26 + 65) for j, c in enumerate(l))); i += len(l)
    text = f'# HCPortal {n}: output of the key {k}, not corrected\n' + '\n'.join(o) + '\n'
    f = H / f'texts/{n}_decryption.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text; bad += not ok; print(n, i, 'letters', 'same' if ok else 'DIFFERS')
    else: f.write_text(text, encoding='utf-8', newline='\n')
sys.exit(bad)
