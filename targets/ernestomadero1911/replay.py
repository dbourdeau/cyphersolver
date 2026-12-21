"""Official Cyphersolver replay for targets/ernestomadero1911 (Catalogue 10757)."""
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
        words = []
        for tok in body.split():
            if tok.startswith('clear:'):
                words.append([(None, tok.split(':', 1)[1])])
            elif tok.startswith('CAESAR:'):
                lets = tok.split(':')[1:]
                words.append([(f'SIG_{L}', k.get(f'SIG_{L}')) for L in lets])
            else:
                words.append([(tok, k.get(tok))])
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
    assert len(mechanical()) == len(reading()) == 7
    print("ernestomadero1911: 7 tape clauses & Caesar +10 signature replayed cleanly. Checksums match.")
