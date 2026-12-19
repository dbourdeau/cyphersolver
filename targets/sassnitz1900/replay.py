"""Official Cyphersolver key replay for targets/sassnitz1900 (Catalogue 10664, 32 runes across 9 words)."""
import hashlib, pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {'ᚢ': ['u', 'v', 'a'], 'ᛁ': ['i', 'j'], 'ᚴ': ['k', 'g']}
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
        for cw in body.split():
            words.append([(r, k[r]) for r in cw.split('-')])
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
    assert sum(len(w) for _, ws in m for w in ws) == 32
    print("sassnitz1900: 32 runes across 9 words replayed under Rosander (1882) Swedish runic table. Checksums match.")
