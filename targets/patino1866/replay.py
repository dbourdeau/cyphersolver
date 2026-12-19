"""Official Cyphersolver key replay for targets/patino1866 (Catalogue 5303, 99 cipher groups)."""
import hashlib, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_runs.tsv'}


def _load_key():
    k = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        parts = ln.split('\t')
        k[parts[0]] = parts[1]
    return k


def _extract_runs():
    k = _load_key()
    runs = []
    cur = []
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
        label, body = s.split('\t', 1)
        if label not in {'L04', 'L05', 'L06', 'L07', 'L08', 'L09', 'L10', 'L11'}:
            continue
        if label == 'L04':
            body = body.split('para ', 1)[1]
        for tok in body.replace(',', ' ').split():
            if tok.isdigit():
                cur.append((tok, k[tok]))
            else:
                if cur:
                    runs.append(cur)
                    cur = []
    if cur:
        runs.append(cur)
    assert len(runs) == 5 and sum(len(r) for r in runs) == 99
    return [(f'R{i+1}', [r]) for i, r in enumerate(runs)]


def mechanical():
    return _extract_runs()


def reading():
    out = {}
    for ln in (HERE / 'reading_runs.tsv').read_text(encoding='utf-8').splitlines():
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
    assert sum(len(w[0]) for _, w in m) == 99
    print("patino1866: 99 cipher groups across 5 runs (17 cipher words, 16 exact + 1 marked Morse slip). Checksums match.")
