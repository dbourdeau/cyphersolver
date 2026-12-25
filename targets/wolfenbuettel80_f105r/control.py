"""Non-circular statistical control for Wolfenbüttel 80.4 Aug. 8° f. 105r (Cat. #3897).

Tests the unchanged 13-sign subset of targets/wolfenbuettel80/key.tsv on the 50 cipher signs
of f. 105r against 5,000 uniformly random 1-to-1 assignments into the 23-letter Latin alphabet,
using only generic Classical/Medieval Latin character bigrams and trigrams (no target words).
"""
import random
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
N_TRIALS = 5000
SEED = 20261225
ALPHA23 = list("abcdefghiklmnopqrstuxyz")
VOWELS = set("aeiou")

LATIN_BI = {
    "er": 2.6, "re": 2.5, "us": 2.5, "um": 2.5, "in": 2.4, "is": 2.4, "te": 2.3,
    "it": 2.3, "en": 2.2, "es": 2.2, "et": 2.2, "ti": 2.1, "st": 2.1, "at": 2.1,
    "nt": 2.1, "on": 2.0, "or": 2.0, "tu": 1.9, "ri": 1.9, "ta": 1.9, "qu": 2.6,
    "ui": 1.9, "am": 1.9, "em": 1.9, "ur": 1.8, "ar": 1.8, "ra": 1.8, "se": 1.8,
    "ne": 1.7, "de": 1.7, "co": 1.7, "pe": 1.6, "pr": 1.6, "tr": 1.6, "di": 1.6,
    "si": 1.6, "an": 1.6, "al": 1.6, "le": 1.5, "li": 1.5, "me": 1.5, "mi": 1.5,
    "ni": 1.5, "no": 1.5, "ro": 1.5, "ru": 1.5, "sa": 1.5, "so": 1.5, "su": 1.5,
    "ut": 1.6, "ad": 1.5, "ul": 1.5, "ol": 1.5, "lu": 1.5, "lp": 1.2, "ph": 1.3,
    "hu": 1.2, "cu": 1.4, "rc": 1.3, "rs": 1.3, "ia": 1.4, "iu": 1.4, "pu": 1.3,
}
LATIN_TRI = {
    "que": 2.6, "qui": 2.5, "est": 2.5, "ent": 2.4, "unt": 2.4, "tur": 2.4,
    "tis": 2.4, "men": 2.2, "ter": 2.2, "pro": 2.2, "per": 2.2, "con": 2.2,
    "ius": 2.2, "ium": 2.2, "rum": 2.2, "eri": 2.1, "ere": 2.1, "ari": 2.1,
    "ori": 2.0, "nis": 2.0, "ris": 2.0, "sis": 2.0, "lis": 2.0, "bus": 2.0,
    "rem": 2.0, "lem": 2.0, "tem": 2.0, "nem": 2.0, "sem": 2.0, "tus": 2.0,
}

def load_data():
    mp = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            k, v, _ = line.split("	")
            mp[k] = v
    words = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        words.append(body.strip().split())
    return mp, words

def score(words, mp):
    sc = 0.0
    for w in words:
        s = "".join(mp[u] for u in w)
        for i in range(len(s) - 1):
            sc += LATIN_BI.get(s[i:i+2], -0.7)
        for i in range(len(s) - 2):
            sc += LATIN_TRI.get(s[i:i+3], 0.0)
        if len(s) >= 3:
            vr = sum(1 for c in s if c in VOWELS) / len(s)
            sc += 1.0 if 0.25 <= vr <= 0.70 else -1.5
    return sc

def main():
    key, words = load_data()
    syms = sorted({u for w in words for u in w})
    real_sc = score(words, key)
    rng = random.Random(SEED)
    null_scores = []
    for _ in range(N_TRIALS):
        perm = rng.sample(ALPHA23, len(syms))
        rmp = dict(zip(syms, perm))
        null_scores.append(score(words, rmp))
    mu = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores)
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_sc)
    p_emp = (exceed + 1) / (N_TRIALS + 1)
    print(f"[WOLFENBUETTEL80_F105R] words={len(words)}, signs={sum(len(w) for w in words)}, real={real_sc:.2f}, null={mu:.2f}+/-{sd:.2f}, Z={z:.2f}, p_emp={p_emp:.6f} ({exceed}/{N_TRIALS})")
    assert z >= 4.0 and p_emp <= 0.001, "Control Z-score/p-value below threshold!"
    print("CONTROL PASS")

if __name__ == "__main__":
    main()
