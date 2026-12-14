"""Le Matin, 13 & 19 Jan 1895, 'M. M.' / 'M.' notices (catalogues 9646 & 9647).
Applies key.tsv mechanically to transcription.txt and writes decryption.txt and validation.tsv.
Run: python targets/lematin1895mm/decrypt.py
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
        if 'a' <= lo <= 'z':
            p = key.get(lo, '?')
            out.append(p.upper() if ch.isupper() and p != '?' else p)
        else:
            out.append(ch)
    return ''.join(out)

docs = {}
cur = None
for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    s = line.strip()
    if not s or s.startswith('#'):
        continue
    m = re.match(r'^\[(\d{4}-\d{2}-\d{2})\]$', s)
    if m:
        cur = m.group(1)
        docs[cur] = []
    elif cur:
        docs[cur].append(s)

dec_lines = [
    '# Mechanical decryption of transcription.txt under key.tsv (unedited).',
    '# Clear headings (M. M., M.) and numerals (2, 3, 13) are passed through unchanged.',
    '# ? marks an unassigned cipher letter (typesetting slips u in sufjee and q in pfqj).',
]
val_rows = []

for doc_id, lines in docs.items():
    dec_lines.append('')
    dec_lines.append(f'[{doc_id}]')
    text = ' '.join(lines)
    # Strip clear heading M. M. or M.
    if text.startswith('M. M. '):
        head, body = 'M. M. ', text[6:]
    elif text.startswith('M. '):
        head, body = 'M. ', text[3:]
    else:
        head, body = '', text
    tokens = re.findall(r"[A-Za-z]+|\d+|[^A-Za-z\d]+", body)
    dec_tokens = []
    cw = 0
    for tok in tokens:
        if tok.isalpha():
            cw += 1
            dw = dec_word(tok)
            dec_tokens.append(dw)
            for c, p in zip(tok.lower(), dw.lower()):
                if p != '?':
                    val_rows.append(f'{c}\t{p}')
        else:
            dec_tokens.append(tok)
    dec_lines.append(head + ''.join(dec_tokens))
    print(f'{doc_id} ({cw} cipher words): {head}{"".join(dec_tokens)}')

(HERE / 'decryption.txt').write_text('\n'.join(dec_lines) + '\n', encoding='utf-8')
(HERE / 'validation.tsv').write_text('# model: fr-modern\n' + '\n'.join(val_rows) + '\n', encoding='utf-8')
print(f'Wrote decryption.txt and validation.tsv ({len(val_rows)} mapped letter tokens).')
