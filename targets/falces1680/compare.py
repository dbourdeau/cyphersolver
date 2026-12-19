"""Replay the two 1680 transcriptions against their period decipherments."""
import csv
import random
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def need(condition, message):
    if not condition:
        raise ValueError(message)


def read_groups(folder):
    groups = []
    labels = set()
    for line in (folder / "cipher.txt").read_text(encoding="utf-8").splitlines():
        label, *cells = line.split()
        need(cells and label not in labels, f"Check cipher line {label}")
        labels.add(label)
        for slot, token in enumerate(cells, 1):
            deleted = token.startswith("[") and token.endswith("]")
            code = token.split("/")[0].rstrip("?") or "?"
            groups.append((label, slot, None if deleted else code))
    return groups


def load_key(april):
    addresses = defaultdict(list)
    for line, slot, sign in april:
        if sign is not None:
            addresses[sign].append(f"{line}.{slot}")
    with (ROOT / "key.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    signs = {row["sign"] for row in rows}
    need(len(signs) == len(rows) and not (addresses.keys() - signs), "Check sign inventory")
    key = {}
    for row in rows:
        sign = row["sign"]
        occurrences = addresses[sign]
        need(int(row["april_groups"]) == len(occurrences), f"April count for {sign}")
        need(row["april_addresses"] == (" ".join(occurrences) or "-"), f"Locations for {sign}")
        if row["output"] != "?":
            key[sign] = row["output"]
    print(f"{len(signs)} rows, {len(key)} proposals, "
          f"{sum(bool(addresses[k]) for k in key)} with April examples")
    return key


def apply(groups, key):
    output = ["×" if sign is None else key.get(sign, "?") for _, _, sign in groups]
    for i in range(len(output) - 1):
        if output[i] == "que" and output[i + 1].startswith("i"):
            output[i] = "qu"
    return output


def normalize(text, *, prediction=False, strict=False):
    if strict and not prediction:
        text = re.sub(r"\[[^]]*\]", "", text)
    text = unicodedata.normalize("NFKD", text.lower())
    text = re.sub("[^a-z?]" if prediction else "[^a-z]", "", text)
    return text if strict else text.translate(str.maketrans("vjy", "uii"))


def distance_from(reference):
    """Myers bit-vector Levenshtein distance, with unit cost and no free ends."""
    masks = defaultdict(int)
    for i, char in enumerate(reference):
        masks[char] |= 1 << i
    last = 1 << (len(reference) - 1)

    def distance(text):
        pos, neg, total = -1, 0, len(reference)
        for char in text:
            equal = masks[char]
            vertical = equal | neg
            horizontal = (((equal & pos) + pos) ^ pos) | equal
            plus = neg | ~(horizontal | pos)
            minus = pos & horizontal
            total += bool(plus & last) - bool(minus & last)
            plus = (plus << 1) | 1
            minus <<= 1
            pos = minus | ~(vertical | plus)
            neg = plus & vertical
        return total
    return distance


def score_function(period, strict=False):
    ref = normalize(period, strict=strict)
    distance = distance_from(ref)

    def score(outputs):
        pred = normalize("".join(outputs), prediction=True, strict=strict)
        edits = distance(pred)
        return 1 - edits / max(len(ref), len(pred)), edits, len(pred), len(ref)
    return score


def controls(groups, key, score):
    # Preserve key order. Permute outputs within each of four sign classes.
    buckets = defaultdict(list)
    for sign, value in key.items():
        buckets[sign.isdigit(), len(value) == 1].append(sign)
    rng = random.Random(16800427)
    scores = []
    for _ in range(999):
        shuffled = key.copy()
        for signs in buckets.values():
            values = [key[s] for s in signs]
            rng.shuffle(values)
            shuffled.update(zip(signs, values, strict=True))
        scores.append(score(apply(groups, shuffled))[0])
    return scores


def main():
    folders = [ROOT / "texts" / date for date in ("1680-04-27", "1680-08-10")]
    key = load_key(read_groups(folders[0]))
    for folder in folders:
        groups = read_groups(folder)
        outputs = apply(groups, key)
        by_line = defaultdict(list)
        for (line, _, _), value in zip(groups, outputs, strict=True):
            by_line[line].append(value)
        rendered = "".join(line + " " + " ".join(v) + "\n" for line, v in by_line.items())
        need(rendered == (folder / "mechanical.txt").read_text(encoding="utf-8"),
             f"Mechanical output mismatch in {folder.name}")
        kept = len(outputs) - outputs.count("×")
        assigned = kept - outputs.count("?")
        period = (folder / "period.txt").read_text(encoding="utf-8")
        score = score_function(period)
        agreement, edits, pred, ref = score(outputs)
        strict = score_function(period, strict=True)(outputs)[0]
        print(f"{folder.name}  {assigned}/{kept} assigned  "
              f"{edits} edits over max({pred}, {ref})  {agreement:.2%}  strict {strict:.2%}")
        if folder == folders[1]:
            results = controls(groups, key, score)
            hits = sum(x >= agreement for x in results)
            print(f"Shuffles reaching August agreement {hits}/{len(results)}, "
                  f"highest {max(results):.2%}")


if __name__ == "__main__":
    main()
