"""Key replay for docs/_replay.py: key.tsv (column value, the key sheet) on transcription_R5442.txt, against reading_R5442.md.

    python replay.py             write decryption_R5442.txt (unedited key output), counts.json and validation.tsv
    python replay.py --cipher    the letter output with the values found from the ciphertext before the sheet was seen
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_R5442.txt', 'reading': 'reading_R5442.md'}
REC = 'R5442'


def key(col='value'):
    rows = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if not l.startswith('# ') and '\t' in l]
    h = rows[0]
    out = {}
    for f in rows[1:]:
        v = f[h.index(col)]
        out[f[0]] = '' if f[h.index('kind')] == 'null' else None if v in ('?', '(open)') else v
    return out


def signs():
    """[(row, [sign])]; clear text and remarks are left out."""
    out = []
    for l in (HERE / 'transcription_R5442.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'\d\d ', l):
            out.append((l[:2], re.sub(r'\{[^}]*\}|\[[^\]]*\]', ' ', l[3:]).split()))
    return out


def decrypt(col='value'):
    k = key(col)
    return '\n'.join((n + ' ' + ''.join(f' [{k[t]}] ' if k.get(t) and len(k[t]) > 1 else '?' if k.get(t) is None else k[t] for t in ts)).replace('  ', ' ').rstrip()
                     for n, ts in signs())


def mechanical():
    k = key()
    flat = lambda v: re.sub(r'[ .]', '', v) if v else v
    return [(REC, [[(t, flat(k.get(t))) for _, ts in signs() for t in ts if k.get(t) != '']])]


def text():
    s = (HERE / 'reading_R5442.md').read_text(encoding='utf-8').split('## Reading')[1].split('## Notes')[0]
    s = re.sub(r'\{[^}]*\}', ' ', s)
    return re.sub(r'\[([^\]]*)\]', lambda m: re.sub(r'[ .]', '', m.group(1)), s)


def reading():
    return {REC: ' '.join(re.sub(r'<([^<>:]*):([^<>]*)>', lambda m: f'[{m.group(1).strip()}]', text()).split())}


def counts():
    s = text()
    marked = len(re.findall(r'<[^<>]*>', s))
    words = [w for w in re.sub(r'<[^<>]*>', ' ', s).split() if re.search(r'\w', w)]
    doubt = sum('(?)' in w for w in words)
    toks = [t for _, ts in signs() for t in ts]
    n = len(words) + marked
    return dict(signs=len(toks), kinds=len(set(toks)), cipher_words=n, exact=n - marked - doubt, corrected=marked, doubtful=doubt, holes=marked + doubt, share=round((n - marked - doubt) / n, 4))


if __name__ == '__main__':
    if '--cipher' in sys.argv:
        print(decrypt('value_ciphertext')); sys.exit()
    w = lambda n, s: (HERE / n).write_text(s + '\n', encoding='utf-8', newline='\n')
    w('decryption_R5442.txt', '# R5442: unedited output of key.tsv (column value, the key sheet) on transcription_R5442.txt (replay.py). ? = no value on the sheet, [ ] = word or name sign; nulls and clear text left out.\n' + decrypt())
    w('counts.json', json.dumps(counts(), indent=1))
    k = key()
    w('validation.tsv', '# model: it-cinquecento\n# source: transcription_R5442.txt with key.tsv, column value (the key sheet)\n' + '\n'.join(
        t + '\t' + ('?' if k.get(t) is None else re.sub(r'[ .]', '', k[t]).lower() or '-') for _, ts in signs() for t in ts))
    print(counts())
