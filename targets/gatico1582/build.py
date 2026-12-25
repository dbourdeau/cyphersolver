"""Apply key.tsv to the transcriptions; write decryption_*.txt (unedited key output). Run: python build.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H/'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
for d in ('0130', '0213'):
    out = []
    for l in (H/f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#'):
            out.append(f'# Unedited output of key.tsv on transcription_{d}.txt. {{ }} = clear words; <..> = whole word; [..] = value not known.')
            continue
        r = []; clear = False
        for t in l.split()[1:]:
            if t.startswith('{'): clear = True
            if clear: r.append(' ' + t + ' ')
            else:
                v = K[t]; r.append(f'[{t}]' if v == '?' else f'<{v}>' if len(v) > 1 and v != 'qu' else v)
            if t.endswith('}'): clear = False
        out.append(l.split()[0] + ' ' + ' '.join(''.join(r).split()))
    (H/f'decryption_{d}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
