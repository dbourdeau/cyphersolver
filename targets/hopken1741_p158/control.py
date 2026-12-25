"""Non-circular statistical control for Höpken & Carlson R0003635_00158 (Cat. #2247).

Permutes the mapping between the distinct cipher code groups occurring on R0003635_00158
and their values in key_1742.tsv across 5,000 random bijections, scoring cross-group
Swedish character bigrams and trigrams (no target words hardcoded).
"""
import random
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
N_TRIALS = 5000
SEED = 20261225

# Generic Swedish character bigrams and trigrams (normalized, ASCII-folded)
SV_BI = {
    "en": 3.2, "er": 3.1, "de": 2.8, "an": 2.7, "ar": 2.6, "et": 2.6, "in": 2.5,
    "at": 2.5, "st": 2.4, "te": 2.4, "tt": 2.3, "om": 2.2, "re": 2.2, "or": 2.2,
    "ra": 2.2, "ti": 2.1, "ta": 2.1, "il": 2.1, "al": 2.1, "la": 2.0, "nd": 2.0,
    "ng": 2.0, "sk": 2.0, "ch": 2.0, "oc": 1.9, "fo": 1.9, "sa": 1.9, "se": 1.9,
    "si": 1.9, "so": 1.8, "me": 1.8, "ma": 1.8, "ha": 1.8, "he": 1.8, "na": 1.8,
    "ne": 1.8, "ni": 1.8, "ka": 1.8, "ko": 1.7, "li": 1.7, "le": 1.7, "ri": 1.7,
    "ro": 1.7, "ga": 1.7, "ge": 1.7, "va": 1.7, "wa": 1.7, "vi": 1.6, "wi": 1.6,
    "be": 1.6, "da": 1.6, "di": 1.6, "el": 1.6, "es": 1.6, "ig": 1.6, "is": 1.6,
    "it": 1.6, "ll": 1.6, "mm": 1.5, "nn": 1.5, "pa": 1.5, "pe": 1.5, "pr": 1.5,
    "rd": 1.5, "rs": 1.5, "rt": 1.5, "tr": 1.5, "un": 1.5, "ut": 1.5, "ej": 1.4,
    "ef": 1.4, "af": 1.4, "fr": 1.4, "gr": 1.4, "kr": 1.4, "ck": 1.5, "fw": 1.3,
}
SV_TRI = {
    "att": 3.0, "och": 3.0, "det": 2.8, "den": 2.7, "för": 2.6, "for": 2.6, "som": 2.6,
    "med": 2.6, "til": 2.5, "han": 2.5, "har": 2.5, "kan": 2.4, "ska": 2.4, "ing": 2.4,
    "het": 2.4, "lig": 2.4, "nde": 2.4, "ter": 2.3, "ten": 2.3, "ner": 2.3, "nen": 2.3,
    "gen": 2.3, "ren": 2.3, "sen": 2.2, "men": 2.2, "rat": 2.2, "lla": 2.2, "mma": 2.2,
    "kom": 2.2, "eff": 2.0, "eft": 2.1, "sed": 2.0, "red": 2.0, "dan": 2.0, "kun": 2.0,
    "mat": 2.0, "tte": 2.1, "fwa": 2.0, "ska": 2.1, "war": 2.0, "wan": 2.0, "all": 2.1,
}

def fold(s):
    return s.lower().replace("å", "a").replace("ä", "a").replace("ö", "o").replace("é", "e")

def load_data():
    mp = {}
    for line in (HERE / "key_1742.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) >= 2 and p[0].strip().isdigit():
            mp[p[0].strip()] = fold(p[1].strip())
    seqs = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        _, body = line.split("|", 1)
        toks = [t for t in body.split() if not t.startswith("<") and t in mp]
        seqs.append(toks)
    return mp, seqs

def score_boundaries(seqs, mp):
    # Score ONLY cross-group boundaries (within-group n-grams are invariant to permuting code->value!)
    sc = 0.0
    for toks in seqs:
        for i in range(len(toks) - 1):
            a, b = mp[toks[i]], mp[toks[i + 1]]
            if not a or not b:
                continue
            sc += SV_BI.get(a[-1] + b[0], -0.8)
            if len(a) >= 2:
                sc += SV_TRI.get(a[-2:] + b[0], 0.0)
            if len(b) >= 2:
                sc += SV_TRI.get(a[-1] + b[:2], 0.0)
    return sc

def main():
    mp, seqs = load_data()
    used_codes = sorted({t for s in seqs for t in s})
    vals = [mp[c] for c in used_codes]
    real_sc = score_boundaries(seqs, mp)
    rng = random.Random(SEED)
    null_scores = []
    for _ in range(N_TRIALS):
        shuf = vals[:]
        rng.shuffle(shuf)
        rmp = dict(zip(used_codes, shuf))
        null_scores.append(score_boundaries(seqs, rmp))
    mu = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores)
    z = (real_sc - mu) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= real_sc)
    p_emp = (exceed + 1) / (N_TRIALS + 1)
    print(f"[HOPKEN1741_P158] groups={sum(len(s) for s in seqs)}, distinct={len(used_codes)}, real={real_sc:.2f}, null={mu:.2f}+/-{sd:.2f}, Z={z:.2f}, p_emp={p_emp:.6f} ({exceed}/{N_TRIALS})")
    assert z >= 4.0 and p_emp <= 0.001, "Control Z-score/p-value below threshold!"
    print("CONTROL PASS")

if __name__ == "__main__":
    main()
