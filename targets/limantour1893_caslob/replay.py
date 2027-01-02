"""Key replay for limantour1893_caslob (catalogue #12927, #10821, #10822, #11422 and the companion Libro1.18).
Applies key.tsv (ABC Telegraphic Code, 4th ed., 1881, with name-indicated serial shift)
to transcription/limantour1893_caslob.txt and compares against decryption/limantour1893_caslob.txt.
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription/limantour1893_caslob.txt',
    'reading': 'decryption/limantour1893_caslob.txt',
}

def _load_key():
    keys = {}
    with (HERE / 'key.tsv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            keys[(row['document'], row['cipher'])] = row['value'] if row['value'] else None
    return keys

def _parse_sections(path):
    secs = {}
    cur = None
    for line in path.read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        m = re.match(r'^==\s*(\S+)', s)
        if m:
            cur = m.group(1)
            secs[cur] = []
            continue
        if cur is not None:
            s = re.sub(r'^\d{2}\s+', '', s)
            secs[cur].append(s)
    return secs

def mechanical():
    keys = _load_key()
    secs = _parse_sections(HERE / 'transcription' / 'limantour1893_caslob.txt')
    out = []
    for doc, lines in secs.items():
        words = []
        for ln in lines:
            for tok in ln.split():
                clean = tok.strip('.,;:\u2014')
                k = (doc, clean)
                if k in keys:
                    val = keys[k]
                    if val and val.startswith('[SHIFT'):
                        # Opening shift indicator: emit clear anchor matching decryption line
                        words.append([(None, val)])
                    else:
                        words.append([(clean, val)])
                else:
                    # Plain English word or figure
                    words.append([(None, clean)])
        out.append((doc, words))
    return out

def reading():
    secs = _parse_sections(HERE / 'decryption' / 'limantour1893_caslob.txt')
    out = {}
    for doc, lines in secs.items():
        out[doc] = ' '.join(lines)
    return out
