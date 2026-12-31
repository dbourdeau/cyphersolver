"""Check words_f22.tsv against the settled cipher and count the words.

  python targets/bongars1594/f22_3112/count_words.py

A word is "sure" only if the key letters, joined, are the word as printed (abbreviations keep their short form).
"""
import csv
import pathlib

import importlib.util

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("measure", HERE / "measure.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

published = m.grid()
published.update(m.tsv(HERE.parent / "key.tsv"))
published["60"] = "di"
extended = {**published, **m.tsv(HERE / "key_extension_f21.tsv")}

stream = [t for _, b in m.rows(HERE / "transcription_f22.txt") for t in b.split()]
with (HERE / "words_f22.tsv").open(newline="", encoding="utf-8") as f:
    words = list(csv.DictReader(f, delimiter="\t"))
assert [t for w in words for t in w["signs"].split()] == stream, "signs do not follow the transcription"

count = {}
for w in words:
    toks = w["signs"].split()
    dec = m.norm("".join(extended.get(t, "?") for t in toks))
    pub = m.norm("".join(published.get(t, "?") for t in toks))
    same = dec == m.norm(w["word"].replace("'", ""))
    if w["class"] == "sure":
        assert same, (w, dec)
    if w["class"] in ("probable-slip", "restored", "open"):
        assert not same, (w, dec)
    part = "postscript" if w["where"].startswith("P") else "body"
    for k in (part, "all"):
        c = count.setdefault(k, {"words": 0})
        c["words"] += 1
        c[w["class"]] = c.get(w["class"], 0) + 1
        if same:
            c["key letters give the word"] = c.get("key letters give the word", 0) + 1
        if pub == m.norm(w["word"].replace("'", "")):
            c["published key alone gives the word"] = c.get("published key alone gives the word", 0) + 1
for k, c in count.items():
    print(k, c, f"sure {c.get('sure', 0) / c['words']:.3f}", f"sure+probable {(c.get('sure', 0) + c.get('probable-sign', 0) + c.get('probable-slip', 0)) / c['words']:.3f}")
