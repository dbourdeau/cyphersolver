"""Test a local 24 to 64 substitution against two held-out personas readings."""
import argparse
import gzip
import json
import re
from pathlib import Path

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, help="corrected.txt from regional_trial.md")
    args = parser.parse_args()
    if args.corpus:
        forms = re.findall(r"[^\W\d_]+", args.corpus.read_text(encoding="utf-8"))
    else:
        with gzip.open(Path(__file__).resolve().parents[2] / "lang/lexicons/es.json.gz", "rt") as f:
            forms = json.load(f)
    vocab = {normalize(w) for w in forms if w.isalpha()}
    print("Vocabulary", len(vocab))
    signs = [t for line in rows("decipherment.tsv") for t in line["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    for face in ("179r", "179v"):
        training = [w for w in words if w["from"].startswith(face)
                    and int(w["first"]) not in {142, 270, 517, 533}]
        evidence = sign_evidence(signs, training)
        print(face, "24", dict(evidence["24"]), "64", dict(evidence["64"]))
        completions = []
        for start in (270, 517):
            mask, _ = pattern_at(signs, evidence, start, start + 7)
            matches = sorted(w for w in vocab if re.fullmatch(mask.replace("?", "."), w))
            print(start, mask, matches)
            completions.append(matches)
        if len(completions[0]) != 1 or evidence["64"] or signs[269] != "64":
            continue
        inferred = completions[0][0][0]
        candidates = {k for k, counts in evidence.items() if set(counts) == {inferred}}
        for sign in sorted(candidates | {"64"}):
            if sign.isdigit() and len(sign) == 2:
                print(sign, inferred, "digits changed from 24", sum(a != b for a, b in zip("24", sign)))
        neighbors = {k: next(iter(counts)) for k, counts in evidence.items()
                     if k.isdigit() and len(k) == 2 and len(counts) == 1
                     and sum(a != b for a, b in zip("24", k)) == 1}
        neighbors["64"] = inferred
        for start, end in ((3, 10), (202, 204), (431, 437)):
            mask, _ = pattern_at(signs, evidence, start, end)
            if signs[start-1] != "24":
                continue
            for sign, value in sorted(neighbors.items()):
                changed = value + mask[1:]
                matches = sorted(w for w in vocab if re.fullmatch(changed.replace("?", "."), w))
                print(start, mask, sign, changed, matches)


if __name__ == "__main__":
    main()
