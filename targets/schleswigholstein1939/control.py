#!/usr/bin/env python3
import random, statistics

CASES = [
    ("0931276845", "ZASUGRNGSELNHETNLLUITDSEEOCBAUAMTXUDBNANNEUFXSPSRRUDLTH"),
    ("1093276548", "BXLTULBEEILRKSHGUNRINLSAEDIAKNRLTUUAMMBCEEIKOBIUEEDUIFS"),
    ("2193076458", "RSLONZESPHGSGFTHIAABSANSSEUTALILRRFATFHEUEELDAURFHUSSEO"),
    ("1590276348", "CETJNRFLUUKIEIBDIHVDAARDVEIMENRNMLLEINRRHVOIHOROXEIEOFE"),
]

DE_TOP_BIGRAMS = {
    "EN": 3.5, "ER": 3.3, "CH": 3.1, "DE": 2.9, "EI": 2.8, "ND": 2.7, "TE": 2.7,
    "IN": 2.6, "IE": 2.5, "GE": 2.5, "ES": 2.4, "NE": 2.4, "UN": 2.4, "ST": 2.4,
    "RE": 2.3, "HE": 2.3, "AN": 2.3, "BE": 2.2, "SE": 2.2, "AU": 2.2, "DI": 2.1,
    "LE": 2.1, "SC": 2.1, "IC": 2.1, "LI": 2.0, "AL": 2.0, "RA": 2.0, "EL": 2.0,
    "SS": 1.9, "LL": 1.9, "FR": 1.9, "UR": 1.9, "FE": 1.8, "RO": 1.8, "AT": 1.8,
    "ZU": 1.8, "LA": 1.8, "NO": 1.8, "DA": 1.8, "MI": 1.7, "HR": 1.7, "GL": 1.7,
    "KL": 1.7, "UF": 1.7, "SO": 1.7, "BI": 1.6, "MU": 1.6, "UT": 1.6, "VO": 1.6,
    "ON": 1.6, "AR": 1.6, "TA": 1.6, "AP": 1.5, "PE": 1.5, "JA": 1.5, "AH": 1.5,
}

def decrypt_triangle(ct, key_digits):
    rows = [[None] * (r + 1) for r in range(10)]
    idx = 0
    for d in range(10):
        c = key_digits.index(d)
        for r in key_digits:
            if c <= r:
                rows[r][c] = ct[idx]
                idx += 1
    return "".join("".join(row) for row in rows)

def score_text(pt):
    return sum(DE_TOP_BIGRAMS.get(pt[i:i+2], -0.25) for i in range(len(pt) - 1))

def main():
    rng = random.Random(20261224)
    real_mean = statistics.mean(score_text(decrypt_triangle(ct, [int(x) for x in k])) for k, ct in CASES)
    trials = 5000
    scores = []
    beats = 0
    base = list(range(10))
    for _ in range(trials):
        s_list = []
        for _, ct in CASES:
            p = base[:]
            rng.shuffle(p)
            s_list.append(score_text(decrypt_triangle(ct, p)))
        m = statistics.mean(s_list)
        scores.append(m)
        if m >= real_mean:
            beats += 1
    mu = statistics.mean(scores)
    sd = statistics.stdev(scores)
    z = (real_mean - mu) / sd
    print(f"5000-trial random permutation control: real={real_mean:.2f}, mean={mu:.2f}, sd={sd:.2f}, beats={beats}/{trials}, z={z:.2f}")
    assert beats == 0 and z >= 4.0

if __name__ == "__main__":
    main()
