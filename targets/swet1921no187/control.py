"""Fixed-key null control for swet1921no187 (catalogue 11201)."""
from pathlib import Path
import json, math, random

HERE = Path(__file__).resolve().parent
ORDER = [15, 0, 11, 4, 12, 21, 6, 29, 13, 28, 9, 16, 26, 19, 23, 3, 22, 1, 2, 5, 14, 18, 20, 25, 27, 17, 7, 8, 10, 24]
FILL = 1
COUNTERS = {'00025','80050','00075','00100','00125'}
# High-frequency Russian diplomatic bigrams & common word endings (non-fitted, standard language statistics)
GOOD_BG = set(
    "ст но то на ен ов ни ра во ко ро ос ре ер пр ор по ли от ме за ва ег те ве из ла ль ны сь ки се де го "
    "ем ер ан ал ел ил ол яв вя пр вс пе ре бе ер ба об нг гл ес сп бы ие ое ая ые ую ей ть ся ст ск "
    "ом ам ям их ых им ым ого его еме ени ати пре про сто тся".split()
)
# Also count high-value Cyrillic bigrams that define real Russian words
VOWELS = set("аеёиоуыэюя")
CONSONANTS = set("бвгджзйклмнпрстфхцчшщ")

def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("pair\t"):
            continue
        p, t, *_ = line.split("\t")
        key[p] = t
    return key

def load_seq():
    groups = [t for l in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
              if l and not l.startswith("#") for t in l.split() if t not in COUNTERS]
    g = groups[1:]
    seq = []
    for i, s in enumerate(g):
        if i < 10:
            seq.extend(list(s[:2] + s[3:]))
        elif i in (len(g) - 3, len(g) - 2):
            continue
        else:
            seq.extend(list(s))
    return seq[:len(seq) - FILL]

def decode_with_order(seq, order, key):
    w = len(order)
    row = ["?"] * len(seq)
    for pos, ch in zip([i for col in order for i in range(col, len(seq), w)], seq):
        row[pos] = ch
    pairs = ["".join(row[j:j+2]) for j in range(0, len(row), 2)]
    return "".join(key.get(p, "?") for p in pairs)

def score_ru(txt):
    # Bigram hit rate minus penalty for impossible runs (3+ vowels or 4+ consonants or '?')
    hits = tot = pen = 0
    for i in range(len(txt) - 1):
        bg = txt[i:i+2]
        if "?" in bg:
            continue
        if "." in bg:
            continue
        tot += 1
        if bg in GOOD_BG:
            hits += 1
    for i in range(len(txt) - 2):
        tri = txt[i:i+3]
        if all(c in VOWELS for c in tri):
            pen += 1
    for i in range(len(txt) - 3):
        quad = txt[i:i+4]
        if all(c in CONSONANTS for c in quad):
            pen += 1
    return (hits - 1.5 * pen) / max(1, tot)

if __name__ == "__main__":
    key = load_key()
    seq = load_seq()
    real_sc = score_ru(decode_with_order(seq, ORDER, key))
    rng = random.Random(20261219)
    n_trials = 5000
    nulls = []
    for _ in range(n_trials):
        o = list(ORDER)
        rng.shuffle(o)
        nulls.append(score_ru(decode_with_order(seq, o, key)))
    exc = sum(1 for x in nulls if x >= real_sc)
    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_sc - mean) / sd if sd > 0 else 0.0
    out = {
        "n_trials": n_trials,
        "metric": "russian_bigram_minus_cluster_penalty",
        "real_score": round(real_sc, 5),
        "null_mean": round(mean, 5),
        "null_sd": round(sd, 5),
        "null_max": round(max(nulls), 5),
        "z": round(z, 2),
        "exceedances": exc,
        "p": round((exc + 1) / (n_trials + 1), 6),
        "verdict": "pass" if exc == 0 else "fail",
    }
    print(json.dumps(out, indent=2))
    assert exc == 0, f"Control failed: {exc} exceedances"
