"""List every word in Cyphersolver's fr-gutenberg corpus that fits each group."""
import hashlib
import re
import unicodedata
from collections import Counter
from pathlib import Path

from replay import printed_lines

source = Path(__file__).resolve().parents[2] / "lang/corpora/fr-gutenberg.txt"
raw = source.read_bytes()
print("fr-gutenberg.txt SHA-256", hashlib.sha256(raw).hexdigest())
body = unicodedata.normalize("NFD", raw.decode().lower().replace("œ", "oe"))
body = "".join(c for c in body if not unicodedata.combining(c))
counts = Counter(re.findall("[a-z]+", body))
encode = str.maketrans("aeiou", "bfkpx")
groups = [w.removeprefix("d'") for line in printed_lines() for w in line.split()]
matches = {c: [] for c in groups}
for word, n in counts.most_common():
    cipher = word.translate(encode)
    if cipher in matches:
        matches[cipher].append((word, n))
for c in groups:
    print(c, *matches[c])
