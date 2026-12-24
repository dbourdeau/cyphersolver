"""Join the punctuated text (text/<letter>.txt) to the checked words, and write reading_<letter>.md.

    python tools/build_reading.py LETTER
text/<letter>.txt adds only what the cipher does not have: capitals, punctuation, apostrophes, v and j, y for i, paragraphs. Every word is compared letter by
letter with the word list made by count.py (u = v, i = j = y); any other difference stops the script. Cipher words are set between ** **,
words the key does not give in full stand in [ ].
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from align import ROOT, norm
from count import FOLIO

L = sys.argv[1]
toks = []
for l in (ROOT / "work" / f"tokens_{L}.tsv").read_text(encoding="utf-8").splitlines():
    ref, kind, w, st = (l.split("\t") + [""])[:4]
    if kind == "clear":
        for x in re.findall(r"[^\W_]+(?:['’^.][^\W_]+)*|&", re.sub(r"[{}]", "", w)):
            toks.append((ref, "clear", x, ""))
    else:
        for x in core.split("_") if (core := w) else []:
            toks.append((ref, "cipher", x, st))
src = (ROOT / "text" / f"{L}.txt").read_text(encoding="utf-8")
parts = re.split(r"(\[\?\]|[^\W_]+(?:['’^][^\W_]+)*|&)", src)
out, i, page, open_ = [], 0, None, False


def letters(x):
    return "&" if x == "&" else "?" if x in ("?", "[?]") else norm(x) or x


k = 0
while k < len(parts):
    gap, word = parts[k], parts[k + 1] if k + 1 < len(parts) else None
    nxt = toks[i] if word is not None and i < len(toks) else None
    if word is not None and nxt is None:
        sys.exit(f"text goes on after the last word: {word}")
    cipher = bool(nxt and nxt[1] == "cipher")
    if open_ and (not cipher or "\n\n" in gap):
        out.append("**"); open_ = False
    out.append(gap)
    if word is None:
        break
    ref, kind, w, st = nxt
    if letters(word) != letters(w):
        # one clear word written in two parts, or two in one
        sys.exit(f"{ref}: the text has {word!r}, the word list {w!r} (…{' '.join(t[2] for t in toks[max(0, i - 5):i])})")
    v = int(ref[:3])
    if v != page:
        if open_:
            out.append("**"); open_ = False
        out.append(f"[f. {FOLIO[v]}] "); page = v
    if cipher and not open_:
        out.append("**"); open_ = True
    out.append(f"[{word}]" if st == "hole" and word != "[?]" else word)
    i += 1
    k += 2
if i != len(toks):
    sys.exit(f"text ends early: next word {toks[i]}")
body = re.sub(r" \*\*(\[f\. \w+\]) \*\*", r"** \1 **", "".join(out))          # at a page mark: close and open the bold next to a word
body = re.sub(r"([\s]+)\*\*(?=[\s]|$)", r"**\1", body).strip()
body = re.sub(r"\*\*([,.;: ]+)\*\*", r"\1", body)
head = (ROOT / "text" / f"{L}_head.md").read_text(encoding="utf-8")
(ROOT / f"reading_{L}.md").write_text(head.rstrip() + "\n\n## Reading\n\n" + body + "\n", encoding="utf-8")
print(L, len(toks), "words matched")
