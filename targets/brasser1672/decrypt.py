"""python decrypt.py [--check]: key.tsv applied to each transcription letter by letter, nothing corrected -> decryption_<letter>.txt"""
import re, sys
import replay
k = replay.key(); bad = 0
for d in replay.DOCS:
    out = [f'# transcription_{d}.txt with key.tsv applied, nothing corrected (decrypt.py). Marks as in the transcription; [ ] = clear words, unchanged; v = u or v, i = i or j.']
    for ln in (replay.HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
        if ln and not ln.startswith('#'):
            lid, t = (ln.split(' ', 1) if d == 'dewitt' else (' '.join(ln.split(' ', 2)[:2]), ln.split(' ', 2)[2]))
            parts = re.split(r'(\[[^\]]*\])', t)
            out.append(lid + ' ' + ''.join(p if p.startswith('[') else re.sub(r'rr|[a-z]', lambda m: k[m[0]], p.lower()) for p in parts))
    s = '\n'.join(out) + '\n'; f = replay.HERE / f'decryption_{d}.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == s; print(d, 'same' if ok else 'DIFFERS'); bad += not ok
    else:
        with open(f, 'w', encoding='utf-8', newline='\n') as h: h.write(s)
sys.exit(bad)
