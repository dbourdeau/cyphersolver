"""Diagnose the thematic reading against frozen complete C-row form candidates."""
from csv import DictReader
from itertools import permutations
from pathlib import Path

here = Path(__file__).resolve().parent
with (here / "C_FORMS.tsv").open() as source:
    forms = list(DictReader(source, delimiter="\t"))
thematic = {"lieb", "liep", "ist", "laides", "leides", "anfang"}
bigrams = {("lieb", "ist"), ("liep", "ist"), ("ist", "laides"),
           ("ist", "leides"), ("laides", "anfang"), ("leides", "anfang")}

def possible(cipher, word, key, optional):
    if "?" in cipher or len(cipher) != len(word):
        return False
    return all(key.get(c, c) == w or (optional and c == w)
               for c, w in zip(cipher, word))

def score(order, optional):
    key = dict(zip("bfkpx", order))
    hits = [{w for raw in item["forms"].split("|") for w in thematic
             if possible(raw, w, key, optional)} for item in forms]
    run_count = sum(
        sum(pair in bigrams for pair in ((a, b) for a in hits[i - 1] for b in hits[i]))
        for i in range(1, len(forms)) if forms[i]["row"] == forms[i - 1]["row"]
    )
    return run_count, hits

order = "aeiou"
for optional in (False, True):
    observed, hits = score(order, optional)
    alternate = [score(candidate, optional)[0] for candidate in permutations(order)
                 if candidate != tuple(order)]
    print("Optional literals:", optional)
    for item, words in zip(forms, hits):
        print(item["row"], item["slot"], ",".join(sorted(words)) or "-", sep="\t")
    print(f"Adjacent hits: {observed}; alternate maximum: {max(alternate)}; "
          f"alternates with a hit: {sum(n > 0 for n in alternate)}/119")
    print("PASS" if observed >= 1 and observed > max(alternate) else "MISS")
