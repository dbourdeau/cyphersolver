"""5,000-trial non-circular French bigram + closed-class stopword control for figaro1886may08 (Cat. 5923)."""
import csv
import json
import random
import re
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Standard French character bigram weights (general French statistics, zero target-specific content words)
FR_BIGRAMS = {
    "es": 3.3, "le": 2.5, "de": 2.4, "en": 2.4, "re": 2.3, "nt": 2.2, "on": 2.1, "er": 2.0,
    "te": 1.9, "el": 1.8, "an": 1.8, "se": 1.7, "et": 1.7, "la": 1.7, "ai": 1.6, "it": 1.6,
    "me": 1.5, "ou": 1.5, "em": 1.5, "ie": 1.4, "ne": 1.4, "qu": 1.4, "is": 1.4, "ur": 1.4,
    "in": 1.3, "eu": 1.3, "us": 1.3, "st": 1.3, "ce": 1.2, "ti": 1.2, "ue": 1.2, "tr": 1.2,
    "ra": 1.2, "ar": 1.2, "ns": 1.1, "co": 1.1, "au": 1.1, "ma": 1.1, "pa": 1.1, "ri": 1.1,
    "or": 1.1, "ch": 1.1, "il": 1.0, "si": 1.0, "ta": 1.0, "ve": 1.0, "ec": 1.0, "pr": 1.0,
    "ro": 1.0, "so": 1.0, "to": 1.0, "un": 1.0, "al": 0.9, "as": 0.9, "ca": 0.9, "ee": 0.9,
    "ir": 0.9, "li": 0.9, "mi": 0.9, "mo": 0.9, "ni": 0.9, "no": 0.9, "pe": 0.9, "pl": 0.9,
    "po": 0.9, "sa": 0.9, "su": 0.9, "tu": 0.9, "ui": 0.9, "ul": 0.9, "va": 0.9, "bi": 0.8,
    "bo": 0.8, "cr": 0.8, "da": 0.8, "do": 0.8, "dr": 0.8, "fa": 0.8, "fo": 0.8, "ge": 0.8,
    "je": 0.8, "jo": 0.8, "lu": 0.8, "nc": 0.8, "nd": 0.8, "om": 0.8, "os": 0.8, "rt": 0.8,
    "ss": 0.8, "tt": 0.8, "vi": 0.8, "vo": 0.8, "ez": 0.7, "cl": 0.7, "ad": 0.7,
}

# Standard French closed-class function words (pronouns, articles, prepositions, conjunctions)
FR_STOPWORDS = {
    "le", "la", "les", "un", "une", "des", "du", "de", "au", "aux", "en", "et", "ou", "ni",
    "je", "tu", "il", "elle", "nous", "vous", "ils", "elles", "me", "te", "se", "moi", "toi",
    "lui", "leur", "ma", "ta", "sa", "mon", "ton", "son", "mes", "tes", "ses", "nos", "vos",
    "ce", "cet", "cette", "ces", "qui", "que", "quoi", "dont", "ne", "pas", "plus", "pour",
    "par", "sur", "sous", "avec", "sans", "dans", "mais", "donc", "car", "si", "aussi",
}


def load_key():
    key = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["value"]:
                key[row["sign"]] = row["value"]
    return key


def load_words():
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    words = []
    for t in prof["outcome"]["texts"]:
        txt = (HERE / t["transcription"]).read_text(encoding="utf-8")
        for span in re.findall("⟦([^⟧]*)⟧", txt):
            words.append([u.split(":", 1)[1] for u in span.split()])
    return words


def score_words(words, mp):
    total = 0.0
    for signs in words:
        w = "".join(mp.get(s, "?") for s in signs)
        if w in FR_STOPWORDS:
            total += 4.0
        for i in range(len(w) - 1):
            bi = w[i:i + 2]
            if "?" in bi:
                continue
            total += FR_BIGRAMS.get(bi, -0.2)
    return total


def main():
    key = load_key()
    words = load_words()
    real_score = score_words(words, key)
    active_syms = sorted({s for w in words for s in w} & set(key.keys()))
    vals = [key[s] for s in active_syms]
    rng = random.Random(5923)
    nulls = []
    for _ in range(5000):
        shuf = vals[:]
        rng.shuffle(shuf)
        mp = dict(zip(active_syms, shuf))
        nulls.append(score_words(words, mp))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls) or 1e-9
    mx = max(nulls)
    z = (real_score - mu) / sd
    exc = sum(1 for x in nulls if x >= real_score)
    print(f"figaro1886may08 (Cat 5923): real={real_score:.2f} vs null={mu:.2f}+/-{sd:.2f} (max={mx:.2f}), z={z:+.2f}, exceedances={exc}/5000")
    assert exc <= 2 and z > 3.5


if __name__ == "__main__":
    main()
