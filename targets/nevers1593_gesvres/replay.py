"""Key replay for nevers1593_gesvres (catalogue #13195, BnF fr. 3985, no. 53, f. 89v).
Applies confirmed values from key.tsv (Turenne-Nevers Cipher, NeversTurenne.png)
to transcription/nevers1593_gesvres.txt and compares against decryption/nevers1593_gesvres.txt.
"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription/nevers1593_gesvres.txt',
    'reading': 'decryption/nevers1593_gesvres.txt',
}


def _load_key():
    keys = {}
    with (HERE / 'key.tsv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            keys[row['cipher']] = row['value'] if row['value'] else None
    return keys


def _load_lines(path):
    lines = []
    for raw in path.read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if not s or s.startswith('#') or s.startswith('=='):
            continue
        parts = s.split()
        lines.append((parts[0], parts[1:]))
    return lines


def mechanical():
    keys = _load_key()
    all_units = []
    for _, toks in _load_lines(HERE / 'transcription' / 'nevers1593_gesvres.txt'):
        for t in toks:
            all_units.append((t, keys[t]))
    return [('f89v_postscript', [all_units])]


def reading():
    toks = []
    for _, parts in _load_lines(HERE / 'decryption' / 'nevers1593_gesvres.txt'):
        toks.extend(parts)
    return {'f89v_postscript': ' '.join(toks)}
