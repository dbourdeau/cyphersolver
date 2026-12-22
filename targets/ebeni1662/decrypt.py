"""python decrypt.py [--check]: key.tsv applied to the transcriptions sign by sign, nothing corrected -> decryption_R*.txt"""
import sys
import replay
k = replay.key(); bad = 0
for r in replay.RECS:
    out = [f'# {r}: key.tsv applied sign by sign, nothing corrected (decrypt.py). Marks as in the transcription.']; clear = False
    for ln in (replay.HERE / f'transcription_{r}.txt').read_text(encoding='utf-8').splitlines():
        if ln.startswith('#') or not ln: continue
        lid, t = ln.split(' ', 1); o = ''; i = 0
        while i < len(t):
            if not clear and t[i:i+3] in ('[x]', '[_]'): o += t[i:i+3]; i += 3; continue
            if t[i] == '{': clear = True
            o += t[i] if clear else k.get(t[i], t[i])
            if t[i] == '}': clear = False
            i += 1
        out.append(f'{lid} {o}')
    s = '\n'.join(out) + '\n'; f = replay.HERE / f'decryption_{r}.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == s; bad += not ok; print(r, 'same' if ok else 'DIFFERS')
    else: f.write_text(s, encoding='utf-8')
sys.exit(bool(bad))
