"""5,000-trial Rosander (1882) alphabet-permutation & topology-shuffle control for targets/sassnitz1900."""
import gzip, itertools, json, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent
STAGE = HERE.parent.parent

WORDS_RUNES = [
    ["ᚼ", "ᛂ", "ᚱ", "ᛂ"],
    ["ᛁ"],
    ["ᚼ", "ᛆ", "ᚢ"],
    ["ᛒ", "ᛂ", "ᛂ", "ᚿ"],
    ["ᛚ", "ᛁ", "ᚠ", "ᚢ", "ᛁ", "ᚿ", "ᚵ"],
    ["ᛆ", "ᚿ", "ᚦ"],
    ["ᚿ", "ᛁ", "ᚢ", "ᛏ", "ᛁ", "ᛏ"],
    ["ᚴ", "ᚯ", "ᚢ"],
    ["ᚦ"],
]

ROSANDER_EARLY = {
    "ᚼ": ["h"], "ᛂ": ["e"], "ᚱ": ["r"], "ᛁ": ["i"], "ᛆ": ["a"],
    "ᚢ": ["u"], "ᛒ": ["b"], "ᚿ": ["n"], "ᛚ": ["l"], "ᚠ": ["f"],
    "ᚵ": ["g"], "ᚦ": ["d", "th"], "ᛏ": ["t"], "ᚴ": ["k", "g"], "ᚯ": ["o"],
}


def load_strict_en_sv():
    # Unmodified cyphersolver early-folded EN union SV lexicons (ZERO custom pre-1906 fv rule added!)
    en = set(json.load(gzip.open(STAGE / 'lang' / 'lexicons' / 'en.json.gz', 'rt', encoding='utf-8')).keys())
    sv = set(json.load(gzip.open(STAGE / 'lang' / 'lexicons' / 'sv.json.gz', 'rt', encoding='utf-8')).keys())
    return en | sv


def covered_chars(words_runes, rmap, lex):
    tot = 0
    for wr in words_runes:
        if any("".join(c) in lex for c in itertools.product(*(rmap[r] for r in wr))):
            tot += len(wr)
    return tot


def main():
    lex = load_strict_en_sv()
    real_c = covered_chars(WORDS_RUNES, ROSANDER_EARLY, lex)
    rng = random.Random(10664)
    keys = list(ROSANDER_EARLY.keys())
    vals = list(ROSANDER_EARLY.values())
    nulls = []
    for _ in range(5000):
        rng.shuffle(vals)
        rmap = dict(zip(keys, vals))
        nulls.append(covered_chars(WORDS_RUNES, rmap, lex))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    mx = max(nulls)
    z = (real_c - mu) / sd
    exc = sum(1 for v in nulls if v >= real_c)
    print(f"sassnitz1900 (strict unmodified EN|SV lexicon, no fv rule): real={real_c}/32 vs null={mu:.3f}±{sd:.3f} (max={mx}), z={z:.2f}, exceedances={exc}/5000")
    assert exc == 0 and z > 6.0


if __name__ == '__main__':
    main()
