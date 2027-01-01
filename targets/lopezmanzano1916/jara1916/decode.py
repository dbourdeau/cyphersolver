"""Writes texts/decryption_a.txt and decryption_b.txt: one value of key.tsv for each number of transcription.tsv, nothing corrected."""
import pathlib
D = pathlib.Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (D/'key.tsv').read_text(encoding='utf-8').splitlines() if l[:2].isdigit())
out = {'a': [], 'b': []}
for l in (D/'transcription.tsv').read_text(encoding='utf-8').splitlines():
    if not l or l[0] == '#': continue
    i, t = l.split('\t')
    s = ''.join(' [clear] ' if x == '=' else K.get(x.rstrip('?'), '[' + x + ']') for x in t.split())
    out['a' if int(i.split('.')[0]) < 17 else 'b'].append(i + '\t' + ' '.join(s.split()))
for k, v in out.items():
    (D/f'texts/decryption_{k}.txt').write_text(f'# Telegram {k.upper()}: output of decode.py, line by line of the images. [clear] = a passage in clear; [NN] = number without a value; [**] = number covered.\n' + '\n'.join(v) + '\n', encoding='utf-8')
