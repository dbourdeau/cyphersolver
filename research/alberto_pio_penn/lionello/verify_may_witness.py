"""Check the line, word and class of each locus against the original 1516 reading."""
import csv
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
words = here / "1516_words.tsv"
assert hashlib.sha256(words.read_bytes()).hexdigest() == "d754de6cbf9f3d54f3007d6f5eb88280ed36bf18df3b649fda4cb43d9be9ddf2"
with words.open() as stream:
    pending = {(r["line"], r["word"]): r for r in csv.DictReader(stream, delimiter="\t") if r["class"] == "U"}
with (here / "MAY_WITNESS.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
seen = set()
for r in rows:
    key = (r["cipher_line"], r["word"])
    assert key not in seen and key in pending, key
    seen.add(key)
    old = pending[key]
    assert (old["cipher"], old["strict"], old["class"]) == (r["original_shape_string"], r["original_strict_reading"], r["original_class"])
    assert r["clear_reading"] and r["clear_digital_page"] in ("257", "258")
assert len(seen) == 19 and len(pending) == 51
print("19 of 51 unresolved positions aligned to the separate clear; 32 outside this comparison.")
