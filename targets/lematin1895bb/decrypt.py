"""Le Matin, March-August 1895, ten personal notices in the B. B. Caesar-15 cipher (catalogues 9648-9657).
Applies key.tsv (Caesar shift -15, same key as targets/lematin1895auffay) mechanically to the
cipher words marked **...** in transcription.txt, writing decryption.txt and validation.tsv.
Run: python targets/lematin1895bb/decrypt.py
"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent

key = {}
for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    if line.strip() and not line.startswith('#'):
        c, p = line.split('\t')
        key[c.strip().lower()] = p.strip().lower()

def dec_word(w):
    out = []
    for ch in w:
        lo = ch.lower()
        p = key.get(lo, '?')
        out.append(p.upper() if ch.isupper() else p)
    return ''.join(out)

dec_lines = [
    '# Mechanical decryption of transcription.txt under key.tsv (Caesar shift -15, unedited).',
    '# Clear text is passed through unchanged; decoded cipher words are in **bold**.',
]
val_rows = ['# model: fr-modern']

cur = None
for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    s = line.strip()
    if not s or s.startswith('#'):
        continue
    m = re.match(r'^\[(\d{4}-\d{2}-\d{2})\]', s)
    if m:
        cur = m.group(1)
        dec_lines.append('')
        dec_lines.append(s)
        continue
    def repl(match):
        cw = match.group(1)
        dw = dec_word(cw)
        for c, p in zip(cw.lower(), dw.lower()):
            val_rows.append(f'{c}\t{p}')
        return f'**{dw}**'
    dec_line = re.sub(r'\*\*([A-Za-z]+)\*\*', repl, s)
    dec_lines.append(dec_line)
    print(f'{cur}: {dec_line}')

(HERE / 'decryption.txt').write_text('\n'.join(dec_lines) + '\n', encoding='utf-8')
(HERE / 'validation.tsv').write_text('\n'.join(val_rows) + '\n', encoding='utf-8')
print(f'Wrote decryption.txt and validation.tsv ({len(val_rows)-1} letter tokens).')
