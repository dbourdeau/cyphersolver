"""Adapter for docs/_replay.py: key.tsv (MANCHESTERBLUFF) on transcription/*.txt against reading/*.md.

Only the enciphered words are emitted on both sides (interspersed clear prose from decode.SKELETONS is stripped from
reading/*.md) so word counts cover strictly the cipher words and never inflate with clear prose.
"""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/57-0241-gardner.txt .. 60-0132-johnston.txt",
    "reading": "reading/57-0241-gardner.md .. 60-0132-johnston.md",
}

_spec = importlib.util.spec_from_file_location("pemberton1863_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def _strip_clear(did, text):
    """Remove the clear-prose segments listed in decode.SKELETONS[did] from the reading text in order."""
    parts = []
    pos = 0
    for item in _d.SKELETONS[did]:
        if item[0] != "clear":
            continue
        words = re.findall(r"[A-Za-z0-9'-]+", item[1])
        pat = r"\b" + r"[^A-Za-z0-9'\[\]-]+".join(re.escape(w) for w in words) + r"[.,;:?!-]*"
        m = re.search(pat, text[pos:], re.I)
        if not m:
            raise ValueError(f"{did}: clear segment not found in reading: {item[1]!r}")
        seg = text[pos:pos + m.start()].strip(" ,.;:?!-")
        if seg:
            parts.append(seg)
        pos += m.end()
    tail = text[pos:].strip(" ,.;:?!-")
    if tail:
        parts.append(tail)
    return " ".join(parts)


def mechanical():
    key = _d.load_key()
    out = []
    for did, _ in _d.DOCS:
        groups = _d.load_groups(did)
        dec = _d.vig_decrypt_groups(groups, key, 0)
        words = []
        pos = 0
        for g, _, pt in dec:
            units = []
            for c, p in zip(g, pt):
                units.append((f"{pos % len(key)}:{c.lower()}", p.lower()))
                pos += 1
            words.append(units)
        out.append((did, words))
    return out


def reading():
    res = {}
    for did, _ in _d.DOCS:
        raw = open(os.path.join(HERE, "reading", f"{did}.md"), encoding="utf-8").read()
        m = re.search(r"## Reading\s*\n\n(.+)", raw, re.S)
        body = m.group(1).strip() if m else ""
        res[did] = _strip_clear(did, body)
    return res
