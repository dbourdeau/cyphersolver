"""Input for docs/_replay.py. Covers four De Sturler System B dispatches (June-October 1797, inv. 253)."""
import importlib.util
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("desturler1797b_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

DIVIDED = True
POLYPHONY = {
    "30": ["v"],
    "70": ["v"],
    "8": ["j"],
    "18": ["j"],
}
SOURCES = {
    "key": "key.json",
    "transcription": "transcription_no11.txt",
    "reading": "reading_lines.txt",
}
TFILES = [
    "transcription_no11.txt",
    "transcription_no12.txt",
    "transcription_no22.txt",
    "transcription_sr07oct.txt",
]
SPAN_RE = re.compile(r"⟦([^⟧]+)⟧")


def _extract_reading_lines():
    out = {}
    for lbl, body in dec.parse_lines("reading_lines.txt"):
        spans = SPAN_RE.findall(body)
        if spans:
            out[lbl] = " ".join(spans)
    return out


def _line_to_cipher_words(body: str):
    words = []
    for m in dec.TOKEN_RE.finditer(body):
        kind, code = m.group(1), m.group(2)
        if kind == "S":
            parts = [p for p in code.split(".") if p]
            words.append([(p, dec.KEY["spelling"].get(p)) for p in parts])
        else:
            val, ok = dec.decode_token(kind, code)
            unit = f"{kind}:{code}"
            words.append([(unit, val if (ok and val is not None) else None)])
    return words


def mechanical():
    out = []
    for tf in TFILES:
        for lbl, body in dec.parse_lines(tf):
            words = _line_to_cipher_words(body)
            if words:
                out.append((lbl, words))
    return out


def reading():
    out = _extract_reading_lines()
    mech_labels = {lbl for lbl, _ in mechanical()}
    return {k: v for k, v in out.items() if k in mech_labels}
