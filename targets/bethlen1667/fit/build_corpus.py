#!/usr/bin/env python3
"""Build the Hungarian training text for the 2238 fit from Bethlen's own letters (RMPE 6, vol. 1, 1657-1698).

Input : data/099/sweepC_1211/bethlen1666/rmpe06.txt (pdftotext -layout of the edition PDF)
Output: data/099/sweepC_1211/bethlen1666/corpus_hu.txt (folded letters a-z, one letter per line of the edition)
        data/099/sweepC_1211/bethlen1666/corpus_heldout_letter.txt (one Hungarian letter kept out of the model,
        used only for the planted control)
Rules (PROTOCOL.md): letters section only; modern headings, footnote glosses and line numbers dropped by script;
Latin letters dropped; letters 70 (the cipher letter) and 71 (discusses ciphers) excluded.
"""
import re, sys, unicodedata, collections, json, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument("--exclude-regex", default=""); ap.add_argument("--suffix", default=""); ARGS = ap.parse_args()
D = os.environ["BETHLEN_CORPUS"]
L = open(os.path.join(D, "rmpe06.txt"), encoding="utf-8").read().split("\n")
start = next(i for i, l in enumerate(L) if l.strip() == "LEVELEK" and i > 4000)
end = next(i for i, l in enumerate(L) if l.strip() == "JEGYZETEK A LEVELEKHEZ" and i > start)
MONTHS = r"(január|február|március|április|május|június|július|augusztus|szeptember|október|november|december)"
letters = collections.OrderedDict(); cur = None
for l in L[start:end]:
    s = l.strip()
    m = re.fullmatch(r"(\d{1,3})\.", s)
    if m and len(l) - len(l.lstrip()) > 15:          # centred letter number heading
        cur = int(m.group(1)); letters[cur] = []; continue
    if cur is None: continue
    if not s: continue
    if re.fullmatch(r"\d{1,4}", s): continue          # page numbers / footnote markers
    if re.search(MONTHS + r"\s+\d", s) and len(s) < 70: continue   # dateline heading (modern)
    if re.match(r"^\s{2,}\d{1,2}\s{2,}\S", l): continue          # footnote gloss line
    if len(l) - len(l.lstrip()) > 25 and len(s) < 45: continue    # centred heading / signature lines
    s = re.sub(r"^(\d{1,2}|[sSIl]{1,2}|is|IS|ss|Jo)\s+", "", s)  # left-margin line numbers (incl. OCR forms)
    letters[cur].append(s)
HU = {"az","es","hogy","kgd","kgyd","kegyd","kgydnek","kgdnek","megh","meg","nem","vagy","uagy","is","mint","Uram","Vram","en","mert"}
LA = {"et","ad","in","non","est","quod","cum","Domine","sed","ut","Vestrae","ac","pro"}
def fold(t):
    t = t.lower()
    t = unicodedata.normalize("NFD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = t.replace("j", "i").replace("v", "u").replace("w", "u").replace("q", "k")
    return re.sub(r"[^a-z]", "", t)
keep, stats = [], []
for n, lines in letters.items():
    words = re.findall(r"[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]+", " ".join(lines))
    if not words: continue
    hu = sum(w in HU for w in words); la = sum(w in LA for w in words)
    stats.append((n, len(words), hu, la))
    if n in (70, 71): continue
    if ARGS.exclude_regex and re.search(ARGS.exclude_regex, " ".join(lines)): continue
    if hu < 2 * la or hu < 0.03 * len(words): continue
    keep.append((n, lines))
held_n = keep[len(keep) // 2][0]                      # one mid-volume Hungarian letter kept out for the planted control
corpus = "\n".join(fold(" ".join(lines)) for n, lines in keep if n != held_n)
held = fold(" ".join(dict(keep)[held_n]))
open(os.path.join(D, "corpus_hu%s.txt" % ARGS.suffix), "w").write(corpus)
open(os.path.join(D, "corpus_heldout_letter%s.txt" % ARGS.suffix), "w").write(held)
print("letters parsed", len(letters), "kept Hungarian", len(keep), "held-out letter no.", held_n, "chars", len(held))
print("corpus chars", sum(len(x) for x in corpus.split("\n")))
c = collections.Counter(corpus.replace("\n", ""))
print("letter freq", [(k, round(v / sum(c.values()), 4)) for k, v in c.most_common()])
