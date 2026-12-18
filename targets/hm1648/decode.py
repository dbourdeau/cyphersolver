"""Run with Python 3. No dependencies. Regenerate reading.txt and check the key."""
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent
key = {}
for line in (root / "key.txt").read_text().splitlines():
    if line and not line.startswith("#"):
        token, value = line.split()
        assert token not in key
        key[token] = value

# Check every used syllable against one grid, including the exceptional V row.
grid = {str(56 + 5*i + j): c+v for i,c in enumerate("bcdfgh?lmnpqrst")
        for j,v in enumerate("aeiou") if c != "?"}
grid.update({str(i)+"^": "v"+v for i,v in enumerate("aeiou", 2)})
for token in key.keys() & grid.keys():
    assert key[token] == grid[token], token

counts = Counter()
seen = Counter()
report = []
pairs = ["# model: fr-grand-siecle", "# source: decode.py, tentative values excluded"]
for row in (root / "transcription.txt").read_text().splitlines():
    label, *tokens = row.split()
    literal, aligned = [], []
    for raw in tokens:
        if raw.startswith("["):
            text = raw[1:-1].replace("_", " ")
            literal.append(" " + text + " ")
            aligned.append(raw)
            continue
        token = raw.rstrip("?")
        value = key[token]
        seen[token] += 1
        uncertain = raw.endswith("?") or value.endswith("?")
        text = value.rstrip("?")
        if value == "-":
            text = "<"+token+">"
            counts["open"] += 1
        elif uncertain:
            text = "{"+text+"?}"
            counts["tentative"] += 1
        elif label == "41.11" and raw == "a" and len(aligned) == len(tokens)-1:
            text = "{o?}"
            counts["tentative"] += 1
        else:
            counts["read"] += 1
        pairs.append(token + "\t" + ("?" if text.startswith(("<", "{")) else text))
        literal.append(text)
        aligned.append(raw+"="+text)
    report.extend([label+"  "+"".join(literal).strip(), "  "+" ".join(aligned), ""])
assert set(key) == set(seen)
assert sum(seen.values()) == 223
for cipher, plain in [("109 q P","pour"), ("64 q 123 h","cousin"),
                      ("64 n 97 h 62 97 h r","commencement"),
                      ("64 h 123 67 116 9' 92 w","considerables"),
                      ("117 64 35' 104 d w 121 h 62 w","reconnoissances")]:
    assert "".join(key[t] for t in cipher.split()) == plain
summary = f"{sum(seen.values())} tokens, {len(seen)} types. {dict(counts)}"
print(summary)

(root / "reading.txt").write_text("\n".join(report+[summary,""]), encoding="utf8", newline="\n")
(root / "validation.tsv").write_text("\n".join(pairs)+"\n", encoding="utf8", newline="\n")
