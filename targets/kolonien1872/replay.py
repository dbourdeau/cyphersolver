#!/usr/bin/env python3
"""Mechanical replay and docs/_replay.py adapter for kolonien1872
(1872-1896 Dutch Colonial 4-digit Cijferdictionnaire across 19 telegrams, 321 verified entries).
"""
import argparse
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}
POLYPHONY = {
  "1120": [
    "verwacht"
  ],
  "1222": [
    "vóór"
  ],
  "1759": [
    "De Gouv. Gen.",
    "G.G.",
    "Gouv. Gen. van N.I.",
    "Gouv. Genl.",
    "Gouverneur-Generaal"
  ],
  "1778": [
    "maken"
  ],
  "1823": [
    "gevraagd"
  ],
  "3096": [
    "publiceren"
  ],
  "3239": [
    "bescherming"
  ],
  "3249": [
    "E"
  ],
  "5105": [
    "Spaansche"
  ],
  "5231": [
    "aanneming"
  ],
  "5521": [
    "gevlugten"
  ],
  "5713": [
    "12"
  ],
  "5780": [
    "Minr v K."
  ],
  "6428": [
    "zenden"
  ],
  "8030": [
    "einde van 't telegram",
    "einde van het telegram"
  ],
  "8330": [
    "einde van den volzin",
    "Einde v/d volzin"
  ],
  "8630": [
    "einde van den volzin",
    "Einde v/d volzin"
  ],
  "9520": [
    "vyftig"
  ]
}


def load_key(path: Path = HERE / "key.tsv") -> dict[str, str]:
    with path.open(encoding="utf-8") as fh:
        return {r["cipher"]: r["plain"] for r in csv.DictReader(fh, delimiter="\t")}


def parse_transcription() -> list[tuple[str, list[str]]]:
    docs = []
    cur_id = None
    cur_codes: list[str] = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("# "):
            continue
        if ln.startswith("## "):
            if cur_id is not None:
                docs.append((cur_id, cur_codes))
            cur_id = ln[3:].split("|")[0].strip()
            cur_codes = []
        else:
            cur_codes.extend(ln.split())
    if cur_id is not None:
        docs.append((cur_id, cur_codes))
    return docs


def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    key = load_key()
    out = []
    for doc_id, codes in parse_transcription():
        words = []
        for c in codes:
            val = key.get(c)
            if val in (".", "?"):
                # Punctuation / end-of-telegram control codeword (8030 / 8330 / 8630 / 9030) carries 0 letters
                words.append([(c, "")])
            elif val is not None and " " in val:
                parts = [p for p in val.split() if any(ch.isalpha() for ch in p)]
                if parts:
                    words.append([(c, parts[0])])
                    for extra in parts[1:]:
                        words.append([("", extra)])
                else:
                    words.append([(c, "")])
            else:
                words.append([(c, val)])
        out.append((doc_id, words))
    return out


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    out = {}
    blocks = re.split(r"^##\s+", txt, flags=re.M)[1:]
    for blk in blocks:
        hdr = blk.splitlines()[0]
        doc_id = hdr.split("—")[0].strip()
        spans = re.findall(r"⟦([^⟧]+)⟧", blk)
        joined = " ".join(" ".join(sp.split()) for sp in spans)
        # Replace [?xxxx] guesses/open codes with [...] so docs/_replay.py counts them cleanly as open holes
        joined = re.sub(r"\[\?[^\]]+\]", "[...]", joined)
        out[doc_id] = joined
    return out


def render_decryption() -> str:
    key = load_key()
    lines = ["# Raw mechanical lookup of all 19 cipher telegrams (479 codewords) through key.tsv (321 verified entries)"]
    for doc_id, codes in parse_transcription():
        lines.append(f"## {doc_id}")
        lines.append(" ".join(key.get(c, f"[?{c}]") for c in codes))
    return "\n".join(lines) + "\n"


def check_open_guesses() -> list[str]:
    """Verify every lexical [?...] guess in reading.md lies strictly between its alphabetical neighbours in key.tsv."""
    def norm_alpha(s: str) -> str:
        s = s.lower().strip()
        if s.endswith("_suffix"):
            s = s[:-7]
        if s == "hebben_had":
            s = "had"
        for ch, rep in [("é", "e"), ("ë", "e"), ("è", "e"), ("ê", "e"), ("ó", "o"), ("ö", "o"), ("ï", "i"), ("ü", "u")]:
            s = s.replace(ch, rep)
        return re.sub(r"[^a-z]", "", s)

    def cyc_line(code: str) -> int:
        return ((int(code[2:]) - 31) % 100) * 100 + int(code[:2])

    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        key_rows = list(csv.DictReader(fh, delimiter="\t"))
    lex = sorted(
        [r for r in key_rows if not r["lemma_1872"].startswith("<PUNCT") and r["page"] != "30"],
        key=lambda r: cyc_line(r["cipher"]),
    )
    key_codes = {r["cipher"] for r in key_rows}
    read_txt = (HERE / "reading.md").read_text(encoding="utf-8")
    blocks = {}
    for blk in re.split(r"^##\s+", read_txt, flags=re.M)[1:]:
        doc_id = blk.splitlines()[0].split("—")[0].strip()
        spans = re.findall(r"⟦([^⟧]+)⟧", blk)
        blocks[doc_id] = re.findall(r"\[\?[^\]]+\]", " ".join(spans))

    failures = []
    for doc_id, codes in parse_transcription():
        open_in_doc = [(i + 1, c) for i, c in enumerate(codes) if c not in key_codes]
        guesses_in_doc = blocks.get(doc_id, [])
        if len(open_in_doc) != len(guesses_in_doc):
            failures.append(f"{doc_id}: {len(open_in_doc)} open codes vs {len(guesses_in_doc)} [?...] marks")
            continue
        for (pos, code), mark in zip(open_in_doc, guesses_in_doc):
            gl = cyc_line(code)
            lo = max((r for r in lex if cyc_line(r["cipher"]) < gl), key=lambda r: cyc_line(r["cipher"]))
            hi = min((r for r in lex if cyc_line(r["cipher"]) > gl), key=lambda r: cyc_line(r["cipher"]))
            inner = mark[2:-1]
            if inner.isdigit():
                continue  # raw open code mark like [?5436] makes no lexical guess
            g_norm = norm_alpha(inner)
            lo_norm = norm_alpha(lo["lemma_1872"])
            hi_norm = norm_alpha(hi["lemma_1872"])
            if not (lo_norm < g_norm < hi_norm):
                failures.append(
                    f"{doc_id} pos {pos} {code} {mark} (norm={g_norm!r}) violates bracket "
                    f"[{lo['cipher']}:{lo['lemma_1872']}={lo_norm!r} .. {hi['cipher']}:{hi['lemma_1872']}={hi_norm!r}]"
                )
    return failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="Verify exact match against decryption.txt and alphabetical bounds of open guesses")
    args = ap.parse_args()
    out = render_decryption()
    if args.check:
        expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
        if out != expected:
            raise SystemExit(f"MISMATCH!\nGot:\n{out}\nExpected:\n{expected}")
        bad = check_open_guesses()
        if bad:
            raise SystemExit("OPEN-GUESS NEIGHBOUR VIOLATION:\n" + "\n".join(bad))
        print("OK: kolonien1872 replay matches decryption.txt across all 19 telegrams (479 codewords, 321 key entries) and all bracketed guesses lie strictly between alphabetical neighbours.")
    else:
        print(out, end="")


if __name__ == "__main__":
    main()
