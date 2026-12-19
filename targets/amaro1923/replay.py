"""Replay the printed table. Run directly to check literal files and strict word counts."""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


PROFILE = json.loads(read("profile.json"))
TEXTS = PROFILE["outcome"]["texts"]
SOURCES = {"key": "key.tsv", **{k: [t[k] for t in TEXTS] for k in ("transcription", "reading")}}
KEY = {s: v for s, _, v in (line.split() for line in read("key.tsv").splitlines() if line[:1].isdigit())}


def runs(t):
    return [block.split() for block in re.findall(r"(?m)(?:^\d\d(?: \d\d)*\n)+", read(t["transcription"]))]


def passages(t):
    return re.findall(r"⟦([^⟧]+)⟧", read(t["reading"]).split("## Reading\n", 1)[1])


def mechanical():
    return [(f"{t['doc']}.{i}", [[(s, KEY[s]) for s in run]])
            for t in TEXTS for i, run in enumerate(runs(t), 1)]


def reading():
    return {f"{t['doc']}.{i}": text for t in TEXTS for i, text in enumerate(passages(t), 1)}


def letters(word):
    return "".join(c for c in unicodedata.normalize("NFD", word.lower()) if "a" <= c <= "z")


def audit(write=False):
    pairs = ["# model: es-modern", "# source: all numeric lines in transcription order, literal key.tsv values"]
    firm_total = total = 0
    for t in TEXTS:
        doc = t["doc"]
        lines = ["run\tgroups\tliteral"]
        n = 0
        for line in read(t["transcription"]).splitlines():
            if line.startswith("RUN"):
                n += 1
            elif re.fullmatch(r"\d\d(?: \d\d)*", line):
                lines.append(f"{n}\t{line}\t{''.join(KEY[s] for s in line.split())}")
                pairs.extend(f"{s}\t{KEY[s]}" for s in line.split())
        literal = "\n".join(lines) + "\n"
        if write:
            (HERE / t["decryption"]).write_text(literal, encoding="utf-8")
        assert read(t["decryption"]) == literal
        words = firm = blind = 0
        for run, span in zip(runs(t), passages(t), strict=True):
            pos = 0
            for word in span.split():
                expected = letters(word)
                width = len(expected)
                codes = run[pos:pos + width]
                raw = "".join(KEY[s] for s in codes)
                assert len(codes) == width and "?" not in raw
                words += 1
                if "[" not in word:
                    assert raw == expected, (doc, codes, raw, word)
                    firm += 1
                    blind += all(1 <= int(s) <= 78 for s in codes)
                pos += width
            assert pos == len(run)
        assert (words, words - firm) == (t["cipher_words"], t["holes"])
        assert round(firm / words, 4) == t["read_share"]
        print(doc, f"{firm}/{words} firm")
        if doc == "8438":
            print("OBK- blind transfer:", blind, "of", words)
            assert blind == 8
            for run in runs(t):
                print("".join(KEY[s] if 1 <= int(s) <= 78 else "?" for s in run))
        firm_total += firm
        total += words
    assert round(firm_total / total, 4) == PROFILE["outcome"]["fraction_read"]
    whole = "\n".join(pairs) + "\n"
    if write:
        (HERE / "validation.tsv").write_text(whole, encoding="utf-8")
    assert read("validation.tsv") == whole
    if not write:
        for line in read("SHA256SUMS.txt").splitlines():
            digest, name = line.split("  ", 1)
            assert hashlib.sha256((HERE / name).read_bytes().replace(b"\r", b"")).hexdigest() == digest, name


if __name__ == "__main__":
    audit()
