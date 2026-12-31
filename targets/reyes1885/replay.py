"""Official Cyphersolver key replay for targets/reyes1885 (Catalogue 1446)."""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key_1885.tsv',
    'transcription': 'texts/DLI.2.283.1.txt, texts/DLI.2.292.1.txt, texts/DLI.2.299.1.txt, texts/DLI.3.409.1.txt',
    'reading': 'decryption.txt',
}

DOCS = ['DLI.2.283.1', 'DLI.2.292.1', 'DLI.2.299.1', 'DLI.3.409.1']
# Dates in clear headers / body text that are not cipher codes
CLEAR_NUMBERS = {'10', '85', '12', '1885', '13', '9', '27', '10747', '409', '3', '1'}


def _load_key():
    k = {}
    for line in (HERE / 'key_1885.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = line.split('\t')
        if len(parts) >= 3 and parts[2].strip() in ('high', 'medium', 'shift'):
            k[parts[0].strip()] = parts[1].strip()
    k['N'] = 'N'  # the clear initial in 'lleva N. Davila para'
    return k


def _extract_cipher_words(body):
    """Extract cipher words from a telegram body, joining hyphenated <=3-digit syllable chains."""
    raw_runs = re.findall(r'(?<!\w)(?:\d+(?:(?:\.-|-)(?:\d+|N))*)(?!\w)', body)
    words = []
    for run in raw_runs:
        if run in CLEAR_NUMBERS:
            continue
        parts = re.split(r'\.-|-', run)
        buf = []
        for p in parts:
            if p == 'N' or (p.isdigit() and len(p) <= 3):
                buf.append(p)
            else:
                if buf:
                    words.append(buf)
                    buf = []
                words.append([p])
        if buf:
            words.append(buf)
    return words


def mechanical():
    k = _load_key()
    out = []
    for doc in DOCS:
        lines = (HERE / 'texts' / f'{doc}.txt').read_text(encoding='utf-8').splitlines()
        for idx, line in enumerate(lines[1:], start=2):
            cwords = _extract_cipher_words(line)
            if not cwords:
                continue
            words = []
            for parts in cwords:
                words.append([(p, k.get(p)) for p in parts])
            out.append((f'{doc}.L{idx}', words))
    return out


def reading():
    out = {}
    for line in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        label, txt = s.split('\t', 1)
        out[label] = txt
    return out
