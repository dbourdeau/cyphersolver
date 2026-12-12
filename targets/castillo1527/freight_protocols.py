"""Repeat the freight join on the Justiniano abstracts and the 1519 accounts."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import re
import sys

from freight_pairs import lexicon, partitions
from capacity_check import pattern_at, sign_evidence
from replay import rows


def pages(path, start, stop, join):
    data = path.read_text().split("\f")
    assert data.pop() == "" and len(data) == stop - start + 1
    return {i: re.sub(r"(?<=[^\W\d_])- *\n *(?=[^\W\d_])", "", text) if join else text
            for i, text in enumerate(data, start)}


def search(docs, accounts):
    forms = lexicon(docs)
    for token in ("llete", "neladas", "fleite"):
        print(token, sorted(forms.get(token, ())))
    print("forms", len(forms), "toneladas", sorted(forms.get("toneladas", ())))
    print("extracted tokens", Counter(w.lower() for text in docs.values()
                                      for w in re.findall(r"\b(?:fle[iy]?tes?|toneladas)\b", text, re.I)))
    print("before que", Counter(w.lower() for text in docs.values()
                                for w in re.findall(r"\b([a-z]?asta)\s+que\b", text, re.I)))
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    assert [i for i, s in enumerate(signs, 1) if s == "smallM"] == [149, 193]
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                 and (int(w["last"]) < 142 or int(w["first"]) > 204)]
        evidence = sign_evidence(signs, train)
        unit = pattern_at(signs, evidence, 193, 201)[0]
        freight = pattern_at(signs, evidence, 145, 155)[0]
        fit = re.compile(unit.replace("?", ".")).fullmatch
        units = sorted(w for w in forms if fit(w))
        print(face, unit, units)
        for label, vocab in (("local", forms), ("plus accounts", forms.keys() | accounts.keys())):
            @lru_cache(None)
            def matches(mask):
                test = re.compile(mask.replace("?", ".")).fullmatch
                return sorted(w for w in vocab if test(w))

            if label == "local":
                splits = list(partitions(unit, 2, matches))
                print("unit splits", len(splits), "second tokens", sorted({b for a, b in splits}))
            for drop in (False, True):
                mask = freight[:3] + freight[4:] if drop else freight
                pairs = list(partitions(mask, 2, matches))
                kept = [p for p in pairs if any("".join(p)[4-int(drop)] == u[0] for u in units)]
                print(label, mask, len(pairs), "pairs before join, kept", kept)


if __name__ == "__main__":
    first, second, account = map(Path, sys.argv[1:])
    # Add the accounts to the freight vocabulary only. Keep the capacity
    # search independent of the account text and the Academy collection.
    accounts = lexicon(pages(account, 1, 390, False))
    print("1519 fleyte/fleite pages", sorted(accounts.get("fleite", ())))
    for join in (False, True):
        for path, a, b in ((first, 64, 515), (second, 6, 398)):
            print(path, "join line breaks", join)
            search(pages(path, a, b, join), accounts)
