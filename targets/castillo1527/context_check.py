"""Show what the accepted words alone supply at each conjectural span."""
from collections import defaultdict
import unicodedata

from replay import rows


def main():
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    words = rows("word_alignment.tsv")
    witnesses = defaultdict(list)
    for word in words:
        if word["status"] != "read":
            continue
        text = unicodedata.normalize("NFD", word["reading"].lower())
        text = "".join(c for c in text if not unicodedata.combining(c))
        text = text.replace("v", "u").replace("y", "i")
        start = int(word["first"])
        assert len(text) == int(word["last"]) - start + 1
        for i, letter in enumerate(text, start):
            witnesses[signs[i-1]].append((i, letter))
    print("Accepted positions", sum(map(len, witnesses.values())))
    for word in words:
        if word["status"] != "probable":
            continue
        start, stop = int(word["first"]), int(word["last"])
        pattern = ""
        missing = []
        for i in range(start, stop + 1):
            label = signs[i-1]
            letters = {c for _, c in witnesses.get(label, [])}
            if len(letters) == 1:
                pattern += letters.pop()
            else:
                pattern += "?"
                missing.append(f"{i}={label}")
        print(start, pattern, *missing)


if __name__ == "__main__":
    main()
