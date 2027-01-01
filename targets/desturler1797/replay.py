"""Input for docs/_replay.py. Covers De Sturler Dispatch N° 92 (22 April 1797, inv. 253 scans 0420R-0421L).

Only enciphered tokens are emitted (clear French prose is excluded from the cipher-word denominator).
Spelled runs [S:...] are emitted as individual letter units from the 3-column table (inv. 252 scan 0353),
with V/W polyphony declared on 27/51/75 (used for 'w' in Zastrow = 78.7.48.25.47.68.75).
"""
import importlib.util
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("desturler1797_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

DIVIDED = True
POLYPHONY = {"27": ["w"], "51": ["w"], "75": ["w"]}
SOURCES = {
    "key": "key.json",
    "transcription": "transcription_no92.txt",
    "reading": "reading_lines.txt",
}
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
        elif kind == "D":
            # the number as written decides the key output; the reading carries the cover word's value in [ ]
            words.append([(f"D:{code}", dec.KEY["nomenclator_numbers"].get(code.split("+", 1)[1]))])
        else:
            val, ok = dec.decode_token(kind, code)
            unit = f"{kind}:{code}"
            words.append([(unit, val if (ok and val is not None) else None)])
    return words


def mechanical():
    out = []
    for lbl, body in dec.parse_lines("transcription_no92.txt"):
        words = _line_to_cipher_words(body)
        if words:
            out.append((lbl, words))
    return out


def reading():
    out = _extract_reading_lines()
    mech_labels = {lbl for lbl, _ in mechanical()}
    return {k: v for k, v in out.items() if k in mech_labels}
