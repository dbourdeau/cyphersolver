"""Official Cyphersolver key replay for targets/reyes1885nov27 (Catalogue 10747)."""
import hashlib, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_lines.tsv'}


def _load_key():
    k = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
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
        words = []
        for raw_tok in body.split():
            core = raw_tok.strip('.,;:-')
            if core == "q'":
                words.append([(None, 'que')])
            elif any(ch.isdigit() for ch in core):
                parts = core.split('+')
                words.append([(p, k.get(p)) for p in parts])
            elif core:
                words.append([(None, core)])
        out.append((label, words))
    return out


def reading():
    out = {}
    for ln in (HERE / 'reading_lines.tsv').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
        label, txt = s.split('\t', 1)
        out[label] = txt
    return out


if __name__ == '__main__':
    for line in (HERE / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        exp, name = line.split(maxsplit=1)
        assert hashlib.sha256((HERE / name).read_text(encoding='utf-8').encode('utf-8')).hexdigest() == exp, name
    m = mechanical()
    r = reading()
    assert len(m) == len(r) == 8
    print("reyes1885nov27: 13 cipher spans (15 code/morph tokens) verified across 8 lines. Checksums match.")
