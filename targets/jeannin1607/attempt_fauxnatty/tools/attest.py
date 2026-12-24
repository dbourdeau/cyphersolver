"""List every place where a value of key_added.tsv stands: writes attestations.tsv, and prints a line when the status does not fit the count.

    python tools/attest.py
corroborated = the value fits in at least two different words; variant = another way of writing a sign of the chart, not a new value; single = one place only, so the word it stands in is a hole.
The place list records every occurrence of the label (including doubtful ones). The assigned word comes from words/. It is a concordance for inspection; a listed place need not support the proposed value."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from align import ROOT
from count import FOLIO

sig = {}
for l in (ROOT / "signs.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"(\d+\.\d+) \| (.*)", l)
    if m:
        sig[m[1]] = re.findall(r"\{[^}]*\}|\[[^\]]*\]\??|\S+", m[2])
word = {}
for f in sorted((ROOT / "words").glob("v*.txt")):
    for l in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"v(\d+\.\d+) \| (.*)", l)
        for p in (m[2].split() if m else []):
            q = re.fullmatch(r"(\d+)(?:-(\d+))?=(.+)", p)
            if q:
                for i in range(int(q[1]), int(q[2] or q[1]) + 1):
                    word[f"{m[1]}.{i}"] = q[3]
out = ["label\tvalue\tkind\tstatus\tplaces\twhere (view.row.sign, folio, word)"]
for l in (ROOT / "key_added.tsv").read_text(encoding="utf-8").splitlines():
    f = l.split("\t")
    if l.startswith("#") or len(f) < 4 or f[0] == "label":
        continue
    refs = [f"{r}.{i}" for r, t in sig.items() for i, x in enumerate(t, 1) if x.rstrip("?") == f[0]]
    out.append("\t".join(f[:4] + [str(len(refs)), "; ".join(f"{r} (f. {FOLIO[int(r[:3])]}, {word.get(r, '-')})" for r in refs)]))
    if f[3] != "variant" and (f[3] == "corroborated") != (len(refs) > 1):
        print("CHECK", f[:4], refs)
(ROOT / "attestations.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1, "values")
