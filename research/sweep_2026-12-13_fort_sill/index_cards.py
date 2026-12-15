"""Count public RG 165 metadata hits by digital object, preserving the index locator."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

patterns = {
    "file": r"4[1il]3[1il][^a-z0-9]{0,4}[8b]3[1il]\b",
    "phrase": r"spanish\s+codes?",
    "mountains": r"navaj[o0]e?\s+mount",
    "camp": r"ca[mn]\s*p\s+wi(?:tch|ch)",
    "treasure": r"\b4131\b.{0,150}\btreasure\b",
    "officer": r"watson,?\s*harry\s*l\b",
}
queries = {name: re.compile(pattern, re.I) for name, pattern in patterns.items()}
counts = Counter()
for n in range(1, 401):
    path = Path(sys.argv[1]) / f"{n}.jsonl"
    with path.open(encoding="utf-8") as src:
        for line in src:
            record = json.loads(line)["record"]
            for obj in record.get("digitalObjects") or []:
                text = " ".join((obj.get("extractedText") or "").split())
                if not text:
                    continue
                counts["with_text"] += 1
                hits = [name for name, query in queries.items() if query.search(text)]
                if hits:
                    counts.update(hits)
                    print(n, record["naId"], obj.get("objectFilename"), hits, text)
print(counts)
