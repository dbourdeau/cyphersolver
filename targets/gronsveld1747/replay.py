"""Adapter for docs/_replay.py for gronsveld1747 (NL-HaNA 1.10.29 inv. 3940 and 3994).

The cipher does not mark word division (DIVIDED = False). Plain numbers 1-200
encode letters and digraphs (en, ij); caret numbers ^2-^733 (plus underlined
_262) encode an alphabetical word/syllable list; ^735-^978 encode Zee-Mogentheden,
numerals (^737-^773), ^778 (geenen), and Imperial/German courts, armies, and
places (^791-^978); unmarked 3-digit numbers 367-938 encode non-German powers
(Dutch Republic, France, Great Britain, Sweden/Finland, Russia). Unvalued codes
and omitted-caret tokens are emitted as open units (value None) and matched to
bracketed emendations or [...] holes in reading().
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

DOCS = [
    "1747oct28",
    "1747dec12",
    "1747dec19",
    "1747dec23",
    "1747dec26",
    "1747dec28",
    "1748jan02",
    "1748jan09",
    "1748jan13",
    "1748jan19",
    "1748jan29",
    "1748feb10",
    "1748mar02",
    "1748apr16",
    "1748apr23",
    "1748jun25",
    "1748jun29",
    "1748undated",
    "1748jul07",
]

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": ["key.tsv"],
    "transcription": [f"{d}_transcription.txt" for d in DOCS],
    "reading": [f"{d}_reading.md" for d in DOCS],
}

INWORD = {"1748jan19": ("per", "is", "missa"), "1748apr16": ("e",)}

TOKEN_RE = re.compile(r"\{[^}]+\}|[_^¯]?\d+")


def _load_key():
    key = {}
    with open(HERE / "key.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["code"]] = row["value"]
    return key


def mechanical():
    key = _load_key()
    out = []
    for doc_id in DOCS:
        words = []
        src = HERE / f"{doc_id}_transcription.txt"
        for raw in src.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            body = re.sub(r"^[0-9]+[RL]\.[0-9]+:\s*", "", s)
            for tok in TOKEN_RE.findall(body):
                if tok.startswith("{") and tok.endswith("}"):
                    clear = tok[1:-1].strip()
                    # In the 1748 letters clear text stands outside ⟦ ⟧, except pieces inside a cipher word
                    if clear and (doc_id.startswith("1747") or clear in INWORD.get(doc_id, ())):
                        words.append([(None, clear)])
                else:
                    val = key.get(tok, None)
                    words.append([(tok, val)])
        out.append((doc_id, words))
    return out


# Multi-word or whole-word open-code supplies mapped to [...] for replay alignment
OPEN_SUPPLIED = {
    "1747dec12": ("[als voor]",),
    "1747dec28": ("[Weenen]",),
}


def reading():
    out = {}
    for doc_id in DOCS:
        src = HERE / f"{doc_id}_reading.md"
        body = "\n".join(
            l for l in src.read_text(encoding="utf-8").splitlines()
            if not l.lstrip().startswith("#")
        )
        # Keep enciphered stretches inside ⟦ ⟧ plus any intervening clear clause
        # that appears inside {...} in the transcription (only 1747dec23 has one)
        if doc_id == "1747dec23":
            # Drop the heading line before first ⟦
            body = body[body.find("⟦"):]
            text = body.replace("⟦", " ").replace("⟧", " ")
        else:
            text = " ".join(re.findall(r"⟦(.*?)⟧", body, flags=re.S))
        for tok in OPEN_SUPPLIED.get(doc_id, ()):
            text = text.replace(tok, "[...]", 1)
        out[doc_id] = re.sub(r"\s+", " ", text).strip()
    return out
