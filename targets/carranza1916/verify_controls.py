"""Replay the per-wire held-out and planted controls. Pass the corpus directory in corpora.tsv."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import re
import statistics
import subprocess
import tempfile
import unicodedata

import numpy as np
import replay_added as replay


def value3(heads, zero, sign):
    """The four-row rule of the frozen fits (row starts heads, 00 as slot 100 when zero)."""
    if "?" in sign or sign == "00" and not zero:
        return None
    band, offset = divmod((int(sign) or 100) - 1, 26)
    return chr(97 + (ord(heads[band]) - 65 + offset) % 26)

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


KNOWN = {"BZBK": True, "QJSV": False, "UTLH": True, "ZFLH": True,
         "CEED": False, "JKGM": False, "RBHD": False}


def table(heads, zero):
    return [ord(c) - 97 if (c := value3(heads, zero, f"{n:02}")) else -1 for n in range(100)]


def split(runs):
    count = sum(map(len, runs))
    if len(runs) == 1:
        cut = max(1, min(count - 1, round(0.6 * count)))
        return [runs[0][:cut]], [runs[0][cut:]]
    cut = min(range(1, len(runs)), key=lambda i: abs(sum(map(len, runs[:i])) - 0.6 * count))
    return runs[:cut], runs[cut:]


def seed(name):
    return int(hashlib.sha256(name.encode()).hexdigest()[:6], 16)


def numeric(runs):
    return [[int(s) if "?" not in s else -1 for s in row] for row in runs]


def equal(actual, expected):
    if not math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-8):
        raise ValueError(f"Control differs: {actual} vs {expected}")


def check_null(runs, models, levels, rng_seed, recorded):
    observed = [score(runs, key, levels) for key in models]
    rng = random.Random(rng_seed)
    trials = []
    for _ in range(199):
        permuted = list(shuffled(runs, rng))
        trials.append([score(permuted, key, levels) for key in models])
    maxima = [max(t) for t in trials]
    equal(len(maxima), recorded["shuffles"])
    equal(sum(t >= max(observed) - 1e-9 for t in maxima), recorded["choice_adjusted_ge"])
    equal(max(maxima), recorded["null_max"])
    equal(statistics.mean(maxima), recorded["null_mean"])
    for i, val in enumerate(observed):
        equal(val, recorded["observed"][i])
        equal(sum(t[i] >= val - 1e-9 for t in trials), recorded["exceedances"][i])


def check_fit(folder, frozen, control, levels, balmes):
    c = json.loads((folder / control).read_text())
    fit = json.loads((frozen / "FITTED.json").read_text())
    train, reserved = split(numeric(replay.transcript(frozen / "TRANSCRIPTION.txt")))
    equal(sum(map(len, train)), c["train"])
    equal(sum(map(len, reserved)), c["reserve"])
    s = seed(c["name"])
    planted_train, _ = plant(train, balmes, s, False, 5000 + s % 80000)
    planted_reserve, truth = plant(reserved, balmes, s, False, 145000 + s % 50000)
    for case, sample in [("real", train), ("plant", planted_train)]:
        for heads, zero, total in fit[case]:
            equal(score(sample, table(heads, zero), levels) * sum(map(len, sample)), total)
    known = {}
    for heads, zero in KNOWN.items():
        key = table(heads, zero)
        pair = [score(sample, key, levels) for sample in (train, reserved)]
        for a, b in zip(pair, c["known_train_reserve"][heads], strict=True):
            equal(a, b)
        known[heads] = pair[0]
    best = max(c["known_train_reserve"], key=known.get)
    models = list(dict.fromkeys([(best, KNOWN[best]), tuple(fit["real"][0][:2])]))
    if [list(m) for m in models] != c["choice_models"]:
        raise ValueError(f"Training selection differs in {folder.name}")
    check_null(reserved, [table(*m) for m in models], levels, s + 91, c["target"])
    for h, z in models:
        lookup = table(h, z)
        actual = []
        for run in replay.transcript(frozen / "TRANSCRIPTION.txt"):
            row = numeric([run])[0]
            actual.append("".join(chr(97 + lookup[v]) if v >= 0 and lookup[v] >= 0 else "?" for v in row))
        if actual != c["literal_by_model"][h + ("+" if z else "-")]:
            raise ValueError(f"Control literal differs in {folder.name}")
    pkey = table(*fit["plant"][0][:2])
    letters = [pkey[sign] if sign >= 0 else -1 for row in planted_reserve for sign in row]
    equal(sum(v >= 0 and a == v for a, v in zip(letters, truth, strict=True)), c["plant"]["correct"])
    equal(sum(v >= 0 for v in truth), c["plant"]["legible"])
    check_null(planted_reserve, [pkey], levels, s + 44, c["plant"]["null"])


def check_witnesses(d, levels):
    if (d / "cross-wire.json").exists():
        runs = numeric(replay.transcript(d / "frozen/TRANSCRIPTION.txt"))
        for record in json.loads((d / "cross-wire.json").read_text()):
            key = table(record["heads"], record["zero"])
            check_test(runs, key, levels, seed(record["fit_on"] + record["tested_on"]), record["shuffle"])
    if (d / "retransmission.json").exists():
        data = json.loads((d / "retransmission.json").read_text())
        text = (d / "frozen/REPEAT.txt").read_text()
        text = "\n".join(line for line in text.splitlines() if not line.startswith("#"))
        runs = [block.split() for block in text.strip().split("\n\n")]
        for heads in ("DTOR", "DTOV"):
            actual = ["".join(value3(heads, False, sign) or "?" for sign in row) for row in runs]
            if actual != data[heads]:
                raise ValueError(f"{d.name}: retransmitted text differs under {heads}")
    if (d / "witness.json").exists():
        data = json.loads((d / "witness.json").read_text())
        literal = "".join(value3("COEN", False, f"{n:02}") for n in data["codes"])
        if literal != data["decoded"] or literal != data["clear_normalized"]:
            raise ValueError(f"{d.name}: contemporary witness differs")


def refit(d, levels, balmes):
    """Repeat the published two best shifts, for both the real and the planted training signs."""
    c = json.loads((d / "control.json").read_text())
    expected = json.loads((d / "frozen/FITTED.json").read_text())
    original, _ = split(numeric(replay.transcript(d / "frozen/TRANSCRIPTION.txt")))
    s = seed(c["name"])
    synthetic, _ = plant(original, balmes, s, False, 5000 + s % 80000)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for n, level in enumerate(levels, 1):
            level.tofile(tmp / f"es{n}.bin")
        binary = tmp / "fit"
        subprocess.run(["c++", "-std=c++17", "-O3", str(replay.HERE / "fit.cpp"), "-o", str(binary)], check=True)
        for name, sample in (("real", original), ("plant", synthetic)):
            packet = tmp / "training.txt"
            packet.write_text("\n-2\n".join(" ".join(map(str, row)) for row in sample))
            output = subprocess.check_output([binary, packet], cwd=tmp, text=True)
            for line, (heads, zero, total) in zip(output.splitlines(), expected[name], strict=True):
                h, z, score_string = line.split()
                if (h, int(z)) != (heads, int(zero)):
                    raise ValueError(f"{d.name}: exhaustive fit differs")
                equal(float(score_string), total)
    print(f"{d.name}: both exhaustive rankings reproduced.")


def main(folder, refit_id):
    texts = {s["name"]: corpus(folder / s["name"], s["sha256"]) for s in replay.rows(replay.HERE / "corpora.tsv")}
    levels = model([texts["pg67676.txt"], texts["pg68444.txt"]])
    count = 0
    for d in replay.sheets():
        if not (d / "control.json").exists():
            continue                       # telegrams from PR 1861 have their controls in verify_controls_1861.py
        check_fit(d, d / "frozen", "control.json", levels, texts["pg28929.txt"])
        if (d / "ocr-control.json").exists():
            check_fit(d, d / "frozen/ocr", "ocr-control.json", levels, texts["pg28929.txt"])
        if (d / "excerpt-control.json").exists():
            ex = json.loads((d / "excerpt-control.json").read_text())
            h = ex["table"]
            check_test(numeric(replay.transcript(d / "frozen/VERIFIED_PASSAGES.txt")), table(h, KNOWN[h]), levels, seed(d.name + "collation"), ex["shuffle"])
        check_witnesses(d, levels)
        if d.name == refit_id:
            refit(d, levels, texts["pg28929.txt"])
        count += 1
    print(f"{count} telegrams: training scores, reserve shuffles, planted controls and excerpt tests reproduced.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus_directory", type=Path)
    parser.add_argument("--refit", choices=[d.name for d in replay.sheets() if (d / "control.json").exists()], help="repeat the exhaustive fit for one wire")
    args = parser.parse_args()
    main(args.corpus_directory, args.refit)
