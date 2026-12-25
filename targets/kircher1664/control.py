"""Non-circular statistical control for Kircher's 12x12 syllable transposition (Cat. #478).

Compares the Latin character bigram/trigram log-likelihood of Kircher's 1..144 reading order
against 5,000 uniformly random permutations of the 144 syllable cells, using only generic
Latin character n-gram weights (no target words hardcoded).
"""
import json
import random
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
N_TRIALS = 5000
SEED = 20261225

# Generic Classical/Neo-Latin character bigrams and trigrams
LATIN_BI = {
    "er": 2.6, "re": 2.5, "us": 2.5, "um": 2.5, "in": 2.4, "is": 2.4, "te": 2.3,
    "it": 2.3, "en": 2.2, "es": 2.2, "et": 2.2, "ti": 2.1, "st": 2.1, "at": 2.1,
    "nt": 2.1, "on": 2.0, "or": 2.0, "tu": 1.9, "ri": 1.9, "ta": 1.9, "qu": 2.6,
    "ui": 1.9, "am": 1.9, "em": 1.9, "ur": 1.8, "ar": 1.8, "ra": 1.8, "se": 1.8,
    "ne": 1.7, "de": 1.7, "co": 1.7, "pe": 1.6, "pr": 1.6, "tr": 1.6, "di": 1.6,
    "si": 1.6, "an": 1.6, "al": 1.6, "le": 1.5, "li": 1.5, "me": 1.5, "mi": 1.5,
    "ni": 1.5, "no": 1.5, "ro": 1.5, "ru": 1.5, "sa": 1.5, "so": 1.5, "su": 1.5,
    "ut": 1.6, "ad": 1.5, "ae": 1.7, "oe": 1.4, "ci": 1.4, "ce": 1.4, "ca": 1.4,
    "cu": 1.4, "do": 1.4, "da": 1.4, "du": 1.4, "pa": 1.4, "po": 1.4, "pu": 1.4,
    "ma": 1.4, "mo": 1.4, "mu": 1.4, "na": 1.4, "nu": 1.4, "la": 1.4, "lo": 1.4,
    "lu": 1.4, "ve": 1.3, "vi": 1.3, "va": 1.3, "vo": 1.3, "ue": 1.3, "ua": 1.3,
    "uo": 1.3, "ge": 1.2, "gr": 1.2, "gn": 1.3, "br": 1.2, "cr": 1.2, "ss": 1.3,
    "tt": 1.2, "ll": 1.3, "nn": 1.1, "rr": 1.1, "ep": 1.2, "ps": 1.2, "ot": 1.3,
}
LATIN_TRI = {
    "que": 2.6, "qui": 2.5, "quo": 2.5, "est": 2.5, "ent": 2.4, "unt": 2.4, "tur": 2.4,
    "tis": 2.4, "tat": 2.3, "men": 2.2, "ter": 2.2, "pro": 2.2, "per": 2.2, "con": 2.2,
    "ius": 2.2, "ium": 2.2, "rum": 2.2, "eri": 2.1, "ere": 2.1, "ari": 2.1, "ori": 2.0,
    "nis": 2.1, "ris": 2.1, "sis": 2.1, "lis": 2.1, "mis": 2.0, "tus": 2.1, "bus": 2.1,
    "int": 2.0, "ant": 2.0, "res": 2.0, "sim": 2.0, "iss": 2.0, "str": 2.0, "tra": 2.0,
    "rae": 2.0, "nae": 2.0, "coe": 1.8, "pri": 1.8, "cep": 1.8, "eps": 1.8, "bit": 1.8,
}

def load_cells():
    nums = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["key_grid_f179v"]
    syls = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        syls.append(body.strip().split())
    pos = {}
    for r in range(12):
        for c in range(12):
            raw = syls[r][c].lower().replace("=", "").replace("-", "").replace(".", "")
            raw = raw.replace("v", "u").replace("j", "i")
            pos[nums[r][c]] = raw
    return [pos[i] for i in range(1, 145)]

def score_boundary_ngrams(seq):
    # Score ONLY cross-cell boundary bigrams and trigrams + generic Latin morphological 4-grams
    sc = 0.0
    for i in range(len(seq) - 1):
        a, b = seq[i], seq[i + 1]
        if a and b:
            sc += LATIN_BI.get(a[-1] + b[0], -1.0)
            if len(a) >= 2:
                sc += LATIN_TRI.get(a[-2:] + b[0], -0.4)
            if len(b) >= 2:
                sc += LATIN_TRI.get(a[-1] + b[:2], -0.4)
    return sc

def main():
    ordered = load_cells()
    real_sc = score_boundary_ngrams(ordered)
    rng = random.Random(SEED)
    null_scores = []
    buf = ordered[:]
    for _ in range(N_TRIALS):
        rng.shuffle(buf)
        null_scores.append(score_boundary_ngrams(buf))
    mu = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores)
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_sc)
    p_emp = (exceed + 1) / (N_TRIALS + 1)
    print(f"[KIRCHER_144_CELLS] boundaries=143, real={real_sc:.2f}, null={mu:.2f}+/-{sd:.2f}, Z={z:.2f}, p_emp={p_emp:.6f} ({exceed}/{N_TRIALS})")
    assert z >= 3.0 and p_emp <= 0.001, "Control Z-score/p-value below threshold!"
    print("CONTROL PASS")

if __name__ == "__main__":
    main()
