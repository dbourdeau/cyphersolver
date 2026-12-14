"""Reproduce both recorded controls and count the staged reading."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay


def key_from(path, sign, letter):
    with path.open(encoding="utf-8") as stream:
        return {row[sign]: row[letter] for row in csv.DictReader(stream, delimiter="\t")}


def frozen_groups(folder, witness):
    return [line.split() for line in
            (folder / f"{witness}.txt").read_text(encoding="utf-8").splitlines()]


def expand(word, key, missing):
    return "".join(key[sign] if sign in key else missing.format(sign)
                   for sign in replay.glyphs(word))


def shuffled(key, score, replicates, seed):
    randomizer = random.Random(seed)
    values = list(key.values())
    observed = score(key)
    controls = []
    for _ in range(replicates):
        randomizer.shuffle(values)
        controls.append(score(dict(zip(key, values))))
    return {
        "observed": observed,
        "best_shuffle": max(controls),
        "shuffles_at_or_above": sum(value >= observed for value in controls),
        "shuffles": replicates,
    }


def first_control(lexicon):
    folder = HERE / "frozen/first"
    key = key_from(folder / "CORE.tsv", "sign", "plain")
    cold_key = key_from(HERE / "frozen/cold/B-key.tsv", "glyph", "letter")
    assert len(key) == len(set(key.values())) == 18
    assert all(cold_key[sign] == value for sign, value in key.items())
    expected_rows = []
    for witness in "AB":
        for line, words in enumerate(frozen_groups(folder, witness), 1):
            for position, word in enumerate(words, 1):
                expected_rows.append((witness, str(line), str(position), word, expand(word, key, "[{}]")))
    with (folder / "REPLAY.tsv").open(encoding="utf-8") as stream:
        rows = list(csv.reader(stream, delimiter="\t"))[1:]
    assert expected_rows == [tuple(row) for row in rows]
    words = [word for row in frozen_groups(folder, "A") for word in row
             if set(word) <= key.keys() and len(expand(word, key, "[{}]")) >= 3]

    def score(mapping):
        return sum(lexicon.get(expand(word, mapping, "[{}]"), 0) >= 5 for word in words)

    result = shuffled(key, score, 4999, 411196411197)
    result["eligible_words"] = len(words)
    assert result == {"observed": 44, "best_shuffle": 15, "shuffles_at_or_above": 0,
                      "shuffles": 4999, "eligible_words": 46}
    return result


def cold_controls(lexicon):
    folder = HERE / "frozen/cold"
    key = key_from(folder / "B-key.tsv", "glyph", "letter")
    expected = json.loads((folder / "RESULTS.json").read_text(encoding="utf-8"))
    results = {}
    for witness in "AB":
        lines = frozen_groups(folder, witness)
        computed = "\n".join(" ".join(expand(word, key, "?") for word in row) for row in lines) + "\n"
        assert computed == (folder / f"{witness}-literal.txt").read_text(encoding="utf-8")
        words = [word for row in lines for word in row]

        def score(mapping):
            expanded = [expand(word, mapping, "?").casefold() for word in words]
            return sum(len(word) for word in expanded if len(word) >= 3 and word in lexicon)

        result = shuffled(key, score, 199, 19020402)
        assert expected[witness] == {
            "segments": len(words),
            "dictionary_character_score": result["observed"],
            "best_shuffle": result["best_shuffle"],
            "shuffles_ge": result["shuffles_at_or_above"],
        }
        result["segments"] = len(words)
        results[witness] = result
    with (folder / "doubts.tsv").open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            words = frozen_groups(folder, row["card"])
            assert words[int(row["line"])-1][int(row["segment"])-1] == row["cipher"]
            result = results[row["card"]]
            result["word_holes"] = result.get("word_holes", 0) + 1
    for result in results.values():
        result["strict_words"] = result["segments"] - result["word_holes"]
    return results


def stage_counts():
    profile = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    texts = {entry["doc"]: entry for entry in profile["outcome"]["texts"]}
    docs = {entry["id"]: entry for entry in profile["documents"]}
    results = {}
    for witness in replay.WITNESSES:
        assert replay.literal(witness) == (HERE / f"{witness}-decryption.txt").read_text(encoding="utf-8")
        cipher = [word for line in replay.lines(f"{witness}-cipher.txt") for word in line.split()]
        reading = [word for line in replay.lines(f"{witness}-reading.md") for word in line.split()]
        assert len(cipher) == len(reading) == texts[witness]["cipher_words"]
        holes = sum("[" in word for word in reading)
        assert holes == texts[witness]["holes"]
        read = len(cipher) - holes
        assert read / len(cipher) == texts[witness]["read_share"]
        symbols = "".join(replay.glyphs(word) for word in cipher)
        assert len(symbols) == docs[witness]["length"]["tokens"]
        assert len(set(symbols) - {"?"}) == docs[witness]["length"]["distinct"]
        results[witness] = {"words": len(cipher), "holes": holes, "exact": read, "symbols": len(symbols)}
    n_words = sum(record["words"] for record in results.values())
    n_exact = sum(record["exact"] for record in results.values())
    assert n_exact / n_words == profile["outcome"]["fraction_read"]
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lexicon", type=Path, default=HERE.parents[1] / "lang/lexicons/de.json.gz")
    args = parser.parse_args()
    with gzip.open(args.lexicon, "rt", encoding="utf-8") as stream:
        lexicon = json.load(stream)
    print(json.dumps({
        "first_fixed_key_lexicon_hits": first_control(lexicon),
        "cold_character_score": cold_controls(lexicon),
        "staged_exact_words": stage_counts(),
    }, indent=2))


if __name__ == "__main__":
    main()
