"""Adapter for docs/_replay.py for calkoen1752 (NL-HaNA 1.10.29 inv. 4151 / codebook inv. 1243).

DIVIDED = True: each space-separated Dutch word in the cipher passages of
1752aug09_reading.md (inside ⟦...⟧) aligns against the mechanical codebook
output from key.tsv. The table-switch marker 284 emits no word. Each of the six
comma-separated letter-table runs (missing loose letter-table sheet 284) is
emitted as a single open unit (value None) matching its bracketed word in
reading(). The two confirmed 1752 encipherer slips (721 -> g721 ordre;
c730 -> c739 weder) are emitted as their raw codebook values (devoir, gewaegt)
and matched to [ordre] and [weder] in reading(), so docs/_replay.py marks both
differences cleanly with 0 unmarked differences.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as _d
sys.path.remove(str(HERE))

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": ["key.tsv"],
    "transcription": ["1752aug09_transcription.txt"],
    "reading": ["1752aug09_reading.md"],
}


def mechanical():
    key = _d.load_key()
    src = HERE / "1752aug09_transcription.txt"
    words = []
    for raw in src.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        body = s.split(":", 1)[1]
        for tok in _d.parse_line(body):
            if tok.startswith('"') or tok == "284":
                continue
            if "," in tok:
                words.append([(tok, None)])
                continue
            if "+" in tok:
                base, suf = tok.split("+", 1)
                val = key[base] + suf
            else:
                val = key[tok]
            parts = val.split()
            if len(parts) == 1:
                words.append([(tok, parts[0])])
            else:
                for idx, w in enumerate(parts):
                    words.append([(f"{tok}#{idx+1}", w)])
    return [("1752aug09", words)]


OPEN_WORDS = {"[audientie]", "[bekent]", "[was]", "[kragtige]", "[lopen]"}


def reading():
    rd = (HERE / "1752aug09_reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦(.*?)⟧", rd, flags=re.S)
    toks = re.findall(r"\[[^\]]+\]|[A-Za-zÀ-ÿ]+", " ".join(spans))
    out = ["[...]" if t in OPEN_WORDS else t for t in toks]
    return {"1752aug09": " ".join(out)}
