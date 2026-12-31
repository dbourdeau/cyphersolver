"""Input for docs/_replay.py. Covers all six Breukelman cipher letters (N° 1, N° 3, N° 4, N° 5, N° 6, N° C)."""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("breukelman1796_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.json",
    "transcription": "transcription_noC.txt",
    "reading": "reading_lines.txt",
}

TFILES = [
    "transcription_no1.txt",
    "transcription_no3.txt",
    "transcription_no4.txt",
    "transcription_no5.txt",
    "transcription_no6.txt",
    "transcription_noC.txt",
]


def _extract_reading_lines():
    out = {}
    for raw in (HERE / "reading_lines.txt").read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            lbl, body = line.split(":", 1)
            out[lbl.strip()] = body.strip()
    return out


def _line_to_words(body: str):
    """Split a transcription line into [(unit, value), ...] word lists for docs/_replay.py."""
    words = []
    pos = 0
    for m in dec.TOKEN_RE.finditer(body):
        if m.start() > pos:
            pre = body[pos:m.start()]
            for cw in pre.split():
                if any(ch.isalpha() for ch in cw):
                    words.append([(None, cw)])
        kind, code = m.group(1), m.group(2)
        val, ok = dec.decode_token(kind, code)
        unit = f"{kind}:{code}"
        if kind == "D":
            pass
        elif ok and val is not None:
            words.append([(unit, val)])
        else:
            words.append([(unit, None)])
        pos = m.end()
    if pos < len(body):
        for cw in body[pos:].split():
            if any(ch.isalpha() for ch in cw):
                words.append([(None, cw)])
    return words


# Four lines where a cipher word ending in '-n' immediately precedes secondary [G:♆] (naar -> [zal]).
# Splitting at that word boundary prevents character-level edit distance from matching the preceding
# word's final '-n' to the initial 'n-' of 'naar' across the word boundary.
SPLIT_BEFORE_ZAL = {"N03_05", "N03_24", "N04_18", "N06_40"}


def mechanical():
    out = []
    for tfile in TFILES:
        for lbl, body in dec.parse_lines(tfile):
            if not dec.TOKEN_RE.search(body):
                continue
            if lbl in SPLIT_BEFORE_ZAL and "[G:♆]" in body:
                left, right = body.split("[G:♆]", 1)
                w1 = _line_to_words(left)
                w2 = _line_to_words("[G:♆]" + right)
                if w1:
                    out.append((lbl + "a", w1))
                if w2:
                    out.append((lbl + "b", w2))
                continue
            words = _line_to_words(body)
            if words:
                out.append((lbl, words))
    return out


def reading():
    raw = _extract_reading_lines()
    out = {}
    for k, v in raw.items():
        if k in SPLIT_BEFORE_ZAL and "[zal]" in v:
            left, right = v.split("[zal]", 1)
            out[k + "a"] = left.strip()
            out[k + "b"] = "[zal]" + right
        else:
            out[k] = v
    mech_labels = {lbl for lbl, _ in mechanical()}
    return {k: v for k, v in out.items() if k in mech_labels}
