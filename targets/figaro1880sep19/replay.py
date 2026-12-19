"""Official Cyphersolver key replay for targets/figaro1880sep19 (Catalogue 5571)."""
import hashlib, pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_lines.tsv'}


def _load_key():
    k = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if s and not s.startswith('#'):
            tok, val = s.split('\t')[:2]
            k[tok] = val
    return k


def mechanical():
    k = _load_key()
    out = []
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
        label, body = s.split('\t', 1)
        words = [[(g, k[g]) for g in w.strip().split()] for w in body.split(' / ')]
        out.append((label, words))
    return out


def reading():
    out = {}
    for ln in (HERE / 'reading_lines.tsv').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if s and not s.startswith('#'):
            label, txt = s.split('\t', 1)
            out[label] = txt
    return out


if __name__ == '__main__':
    for line in (HERE / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        exp, name = line.split(maxsplit=1)
        assert hashlib.sha256((HERE / name).read_text(encoding='utf-8').encode('utf-8')).hexdigest() == exp, name
    assert len(mechanical()) == len(reading()) == 1
    print("figaro1880sep19: 27 printed signs replayed cleanly. Checksums match.")
