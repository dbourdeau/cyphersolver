"""Recompute the original fixed-key shuffle tests and planted controls (Python 3, NumPy).

Pass a directory containing the three Project Gutenberg files in sources.tsv.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import re
import statistics
import unicodedata

import numpy as np
import replay_added as replay

TRAIN = {k: v for k, v in {"carranza": 5527, "trevino": 5773, "pesqueira": 5759, "pablo": 5755,
         "castro": 5651, "millan": 5758, "arnulfo": 5772}.items() if k in json.loads((replay.HERE/"controls.json").read_text())["target"]}


def corpus(path, sha):
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
        raise ValueError(f"Source hash mismatch: {path}")
    text = path.read_text(encoding="utf-8-sig")
    start = re.search(r"\*\*\* START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK[^\n]*\n", text, re.I)
    end = re.search(r"\*\*\* END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK", text, re.I)
    text = unicodedata.normalize("NFKD", text[start.end():end.start()].lower())
    return re.sub("[^a-z]", "", text)


def model(texts):
    counts = [np.zeros(26**k, dtype=np.int64) for k in range(1, 5)]
    for text in texts:
        letters = np.frombuffer(text.encode(), dtype=np.uint8).astype(np.int32) - 97
        for k, count in enumerate(counts, 1):
            index = np.zeros(len(letters) - k + 1, dtype=np.int32)
            for j in range(k):
                index = index * 26 + letters[j:j+len(index)]
            count += np.bincount(index, minlength=len(count))
    prob = (counts[0]+1)/(counts[0].sum()+26)
    levels = [prob]
    for count, weight in zip(counts[1:], [16., 12., 8.], strict=True):
        obs = count.reshape(-1, 26)
        prior = np.tile(prob.reshape(-1, 26), (26, 1))
        prob = ((obs + weight*prior)/(obs.sum(axis=1, keepdims=True)+weight)).ravel()
        levels.append(prob)
    return [np.log(.85*p+.15/26).astype("<f4") for p in levels]


def score(rows, key, levels):
    total = 0.
    for row in rows:
        context = depth = 0
        for sign in row:
            letter = key[sign] if sign >= 0 else -1
            if letter < 0:
                total -= math.log(26)
                context = depth = 0
            else:
                idx = 26*context + letter
                total += float(levels[depth][idx])
                context = idx % (26**3)
                depth = min(depth+1, 3)
    return total / sum(map(len, rows))


def shuffled(rows, rng):
    for row in rows:
        visible = [s for s in row if s >= 0]
        rng.shuffle(visible)
        values = iter(visible)
        yield [next(values) if s >= 0 else -1 for s in row]


def check_test(rows, key, levels, seed, expected):
    obs = score(rows, key, levels)
    rng = random.Random(seed)
    null = [score(list(shuffled(rows, rng)), key, levels) for _ in range(199)]
    ge = sum(s >= obs-1e-10 for s in null)
    actual = dict(n=sum(map(len, rows)), observed=obs, mean=statistics.mean(null),
                  max=max(null), ge=ge, p=(ge+1)/200)
    for field, v in actual.items():
        if not math.isclose(v, expected[field], abs_tol=1e-8):
            raise ValueError(f"{seed} {field}: {v} vs {expected[field]}")


def plant(rows, balmes, seed, free, start):
    rng = random.Random(seed)
    heads = [rng.randrange(26) for _ in range(4)]
    table = [(heads[((s or 100)-1)//26] + ((s or 100)-1)%26)%26 for s in range(100)]
    if free:
        rng.shuffle(table)
    cipher, truth = [], []
    for row in rows:
        signs, letters = [], []
        for sign in row:
            letter = -1
            if sign >= 0:
                letter = ord(balmes[start])-97
                start += 1
                sign = rng.choice([i for i, v in enumerate(table) if v == letter])
            signs.append(sign)
            letters.append(letter)
        cipher.append(signs)
        truth.extend(letters)
        start += 19
    return cipher, truth


def main(folder):
    texts = {s["name"]: corpus(folder/s["name"], s["sha256"])
             for s in replay.rows("sources.tsv") if s["name"].startswith("pg")}
    levels = model([texts["pg67676.txt"], texts["pg68444.txt"]])
    keys = json.loads((replay.HERE/"frozen/frozen_keys.json").read_text())
    tests = json.loads((replay.HERE/"controls.json").read_text())
    documents = {d["catalogue"]: d for d in replay.telegrams() if d["origin"] == "PR 1861"}
    for family, baseline in TRAIN.items():
        # The original reserve ordering is numeric within each family.
        for j, n in enumerate(sorted(tests["target"][family]["disk"], key=int)):
            runs = replay.runs(documents[n])
            use = [r["partition"] for r in replay.rows(f"telegrams/{n}/decryption.tsv")]
            rows = [[int(s) if "?" not in s else -1 for s in row]
                    for row, part in zip(runs, use, strict=True) if part == "reserve"]
            for m, mode in enumerate(("disk", "free")):
                seed = baseline + int(n)
                check_test(rows, keys[family][mode]["key"], levels, seed, tests["target"][family][mode][n])
                signs, truth = plant(rows, texts["pg28929.txt"], 19160+baseline+37*m, m==1, 155000+4*baseline+1400*j)
                plantkey = keys[family+"_"+mode][mode]["key"]
                expected = tests["plants"][family][mode][n]
                check_test(signs, plantkey, levels, seed, expected)
                correct = sum(s >= 0 and plantkey[s] == letter for s, letter in zip(
                    (s for row in signs for s in row), truth, strict=True))
                if (correct, sum(l >= 0 for l in truth)) != (expected["correct"], expected["legible"]):
                    raise ValueError(f"Planted recovery disagrees for {family}/{n}/{mode}")
    print(f"All {sum(len(tests['target'][f]['disk']) for f in TRAIN)} reserved samples reproduce both historical-key tests and both planted controls.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gutenberg_directory", type=Path)
    main(parser.parse_args().gutenberg_directory)
