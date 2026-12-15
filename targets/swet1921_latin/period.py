"""Build compact four-gram counts from the reviewed Project Gutenberg streams.

Run python period.py DIR with the ten pg<ID>_<language>.txt files in DIR.
Source URLs and original IDs are in books.json. No download during validation.
"""
import gzip
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np

from replay import ROOT, read

BOOKS = json.loads(read("books.json"))


def rebuild(directory, trimmed=False):
    for lang, info in BOOKS.items():
        parts = []
        for book in info["books"]:
            raw = (directory / f"pg{book['pg_id']}_{lang}.txt").read_bytes()
            assert hashlib.sha256(raw).hexdigest() == book["raw_sha256"]
            text = raw.decode("utf-8", errors="replace")
            assert re.search(r"^Language:\s*(.+)$", text, re.M)[1].strip() == book["header_language"]
            start = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", text, re.I)
            end = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", text, re.I)
            # Reproduce the review's two consecutive slices, including its
            # small overrun into the Gutenberg footer. Check the exact stream.
            body = text[start.end():] if start else text
            s = (body[:end.start()] if end else body).lower()
            if trimmed and end:
                s = text[start.end() if start else 0:end.start()].lower()
            if lang == "de":
                s = s.replace("ß", "ss").replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
            parts.append(re.sub("[^a-z]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()))
        letters = "".join(parts).encode()
        print(lang, "trimmed" if trimmed else "review", len(letters), hashlib.sha256(letters).hexdigest())
        if not trimmed:
            assert hashlib.sha256(letters).hexdigest() == info["stream_sha256"]
        x = np.frombuffer(letters, dtype=np.uint8).astype(np.int32) - 97
        idx, counts = x, []
        for n in range(1, 5):
            counts.append(np.bincount(idx, minlength=26 ** n))
            idx = idx[:-1] * 26 + x[n:]
        data = np.concatenate(counts).astype("<u4").tobytes()
        (ROOT / (lang + ("-trim" if trimmed else "") + ".u32.gz")).write_bytes(gzip.compress(data, mtime=0))


def model(*languages):
    """Dirichlet smoothing used for the internal replication. Pool counts for the joint test."""
    counts = sum(np.frombuffer(gzip.decompress((ROOT / (s + ".u32.gz")).read_bytes()), dtype="<u4")
                 for s in languages).astype(float)
    h, start = counts[:26], 26
    p = (h + 50 / 26) / (h.sum() + 50)
    for n, alpha in ((2, 50), (3, 25), (4, 12)):
        old, h = h, counts[start:start + 26**n]
        p = (h + alpha * np.tile(p, 26)) / np.repeat(old + alpha, 26)
        start += 26**n
    return np.log(p)


if __name__ == "__main__":
    rebuild(Path(sys.argv[1]))
    rebuild(Path(sys.argv[1]), True)
