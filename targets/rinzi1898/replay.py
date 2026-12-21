"""Official Cyphersolver key replay for targets/rinzi1898 (Catalogue 10781)."""
import os, pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
RAW = os.environ.get('RINZI_RAW') == '1'
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'decryption.txt' if RAW else 'reading_lines.tsv',
}


def _load_key():
    k = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        tok, val, _ = s.split('\t', 2)
        k[tok] = val
    return k


def mechanical():
    k = _load_key()
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        label, body = s.split('\t', 1)
        words = []
        for cw in body.split():
            w = []
            for tok in cw.split('-'):
                if tok == '#':
                    w.append(('#', None))
                else:
                    w.append((tok, k.get(tok)))
            words.append(w)
        out.append((label, words))
    return out


def reading():
    src = HERE / ('decryption.txt' if RAW else 'reading_lines.tsv')
    out = {}
    for line in src.read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        label, txt = s.split('\t', 1)
        out[label] = txt
    return out
