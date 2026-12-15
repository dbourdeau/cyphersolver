"""Look for short por + freight constructions and test their fit at 137–158."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def examples(paths):
    totals = Counter()
    phrases = Counter()
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").lower().split("\f"), 1):
            text = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", raw)
            words = re.findall("[a-zñáéíóúç]+", text)
            for i, w in enumerate(words):
                if not re.fullmatch("f[lr]e[iy]?tes?", w):
                    continue
                totals[w] += 1
                for j in (i-1, i-2):
                    if j >= 0 and words[j] == "por":
                        phrases[" ".join(words[j:i+1])] += 1
                        print(path.name, page, *words[max(0, j-4):i+4])
    print(totals, phrases)


def compare():
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    assert signs[147] == "blotR09"
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                 and w["to"].startswith(face)
                 and (int(w["last"]) < 137 or int(w["first"]) > 277)]
        mask, counts = pattern_at(signs, sign_evidence(signs, train), 137, 158)
        print(face, mask, "support at 146,147", counts[9:11])
        assert mask[9:11] == "le"
        for keep in (True, False):
            probe = mask if keep else mask[:11]+mask[12:]
            for article in ("", "su", "el", "sus", "los"):
                variants = []
                for noun in ("flete", "fleyte", "frete", "freite"):
                    for ending in ("", "s"):
                        if article and bool(ending) != article.endswith("s"):
                            continue
                        for until in ("asta", "hasta", "fasta"):
                            body = f"{article} {noun}{ending} {until}".strip()
                            phrase = normalize("traerpor"+body.replace(" ", "")+"que")
                            variants.append((distance(probe, phrase), body))
                best = min(variants)[0]
                print("keep" if keep else "skip", article or "bare", best,
                      [phrase for cost, phrase in variants if cost == best])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        examples(map(Path, sys.argv[1:]))
    compare()
