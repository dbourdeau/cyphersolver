"""Input for docs/_replay.py covering Cammack to Keith (18 Dec 1863, Bates 1907 p. 73).

Emits all 92 alphabetic cipher words (excluding the 2 unenciphered plain-English words
'reaches you' and the 4 pure-numeric cipher tokens '18', '1863', '12000', '$2000', which
have no letters under docs/_replay.py's alphabetic fold). All 4 numeric cipher tokens are
verified separately in decode.py --check.
"""
import importlib.util
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cammack1863_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

DIVIDED = True
POLYPHONY = dec.KEY.get("polyphony", {})
SOURCES = {
    "key": "key.json",
    "transcription": "transcription.txt",
    "reading": "reading_lines.txt",
}

SKIP_GLYPHS = {"LIT_APOS", "LIT_Q", "N_DOL"}
PLAIN_WORDS_PER_LINE = {"L15": {"reaches"}, "L16": {"you"}}


def _is_alpha_cipher_word(glyphs):
    if len(glyphs) == 1 and glyphs[0].startswith("PLAIN:"):
        return False
    # Exclude pure numeric words (all glyphs in alphabet 0)
    return any(dec.GAL.get(g, -1) != 0 for g in glyphs)


def mechanical():
    out = []
    for lid, body in dec.parse_lines("transcription.txt"):
        words = []
        for glyphs, _punct in dec.split_words(body):
            if not _is_alpha_cipher_word(glyphs):
                continue
            units = []
            for g in glyphs:
                if g in SKIP_GLYPHS:
                    continue
                val = dec.G2C.get(g)
                units.append((g, val))
            if units:
                words.append(units)
        if words:
            out.append((lid, words))
    return out


def reading():
    out = {}
    for lid, body in dec.parse_lines("reading_lines.txt"):
        kept = []
        skip_plain = PLAIN_WORDS_PER_LINE.get(lid, set())
        for tok in body.split():
            cleaned = re.sub(r"[^A-Za-z\[\]]", "", tok)
            if not cleaned:
                continue
            if cleaned.lower() in skip_plain:
                continue
            kept.append(cleaned)
        if kept:
            out[lid] = " ".join(kept)
    return out
