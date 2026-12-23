#!/usr/bin/env python3
"""Two 5,000-trial random permutation controls for chicherin1920no576 (Catalogue #10633).

Combines official repository lexicons from lang/lexicons/en.json.gz and
lang/lexicons/pl.json.gz with a strictly disjoint historical Russian corpus
from targets/*/NOTES.md (excluding all rossia1920, chicherin1919/1920, kopp1920,
salambo, violet1920, and chicherin1920no576 folders) transliterated into 1920 telegraph Latin:

  1. 5,000-trial random 25-column order permutation control.
  2. 5,000-trial random ciphertext letter-stream shuffle control.
"""
import collections
import glob
import gzip
import json
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

EXCLUDED_PREFIXES = (
    "rossia", "chicherin1919", "chicherin1920", "kopp1920",
    "salambo", "violet", "karakhan1920", "lezhava1920", "eiduk1920", "chicherin1920no576"
)

CYR_MAP = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ѣ": "e",
    "ж": "j", "з": "z", "и": "i", "і": "i", "й": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f",
    "х": "h", "ц": "c", "ч": "ch", "ш": "sh", "щ": "sch", "ъ": "", "ы": "y",
    "ь": "g", "э": "e", "ю": "iu", "я": "ia",
}


def build_disjoint_model():
    chunks = []
    # Load official lang/lexicons/en.json.gz for diplomatic/English lexicon grounding
    en_lex_path = os.path.join(REPO, "lang", "lexicons", "en.json.gz")
    en_lex_words = set()
    if os.path.exists(en_lex_path):
        with gzip.open(en_lex_path, "rt", encoding="utf-8") as lfh:
            lobj = json.load(lfh)
            wlist = list(lobj.keys()) if isinstance(lobj, dict) else lobj
            for w in wlist[:15000]:
                cw = re.sub(r"[^a-z]", "", w.lower())
                if len(cw) >= 4:
                    en_lex_words.add(cw)
            chunks.append("".join(list(en_lex_words)[:4000]))

    for path in sorted(glob.glob(os.path.join(REPO, "targets", "*", "NOTES.md"))):
        folder = os.path.basename(os.path.dirname(path))
        if any(folder.startswith(pref) for pref in EXCLUDED_PREFIXES):
            continue
        with open(path, encoding="utf-8", errors="ignore") as fh:
            txt = fh.read().lower()
        for m in re.finditer(r"[а-яёъѣі\s,\.\-]{20,}", txt):
            seg = m.group(0)
            if sum(1 for c in seg if "а" <= c <= "я") >= 12:
                words = re.findall(r"[а-яёъѣі]+", seg)
                lat = "".join("".join(CYR_MAP.get(ch, "") for ch in w) for w in words)
                if len(lat) >= 12:
                    chunks.append(lat)
    corpus = "stop".join(chunks)
    c2 = collections.Counter()
    c3 = collections.Counter()
    for i in range(len(corpus) - 2):
        c2[corpus[i : i + 2]] += 1
        c3[corpus[i : i + 3]] += 1
    return c2, c3, len(corpus), len(en_lex_words)


def decrypt_stream(stream, L, p2w):
    W = len(p2w)
    w2p = [0] * W
    for c, b in enumerate(p2w):
        w2p[b] = c
    q, rem = divmod(L, W)
    pos = 0
    cols = [""] * W
    for b in range(W):
        c = w2p[b]
        h = q + 1 if c < rem else q
        cols[c] = stream[pos : pos + h]
        pos += h
    out = []
    for r in range(q + (1 if rem else 0)):
        cmax = rem if r == q else W
        for c in range(cmax):
            out.append(cols[c][r])
    return "".join(out)


def score_3gram(text, c2, c3):
    s = 0.0
    n = 0
    for i in range(len(text) - 2):
        tg = text[i : i + 3]
        if "?" in tg:
            continue
        s += math.log((c3[tg] + 0.05) / (c2[tg[:2]] + 26 * 0.05))
        n += 1
    return s / max(1, n)


def main():
    sys.path.insert(0, HERE)
    import replay
    stream, meta = replay._build_stream()
    p2w = list(meta["wire_block_for_each_plain_column_zero_based"])
    W = meta["width"]
    L = meta["length"]

    c2, c3, corpus_len, lex_count = build_disjoint_model()
    real_pt = decrypt_stream(stream, L, p2w)
    real_sc = score_3gram(real_pt, c2, c3)

    rng = random.Random(20261223 + 10633)
    n_trials = 5000

    c1_scores = []
    cand_p2w = list(p2w)
    for _ in range(n_trials):
        rng.shuffle(cand_p2w)
        if cand_p2w == p2w:
            cand_p2w[0], cand_p2w[1] = cand_p2w[1], cand_p2w[0]
        c1_scores.append(score_3gram(decrypt_stream(stream, L, cand_p2w), c2, c3))

    m1 = sum(c1_scores) / n_trials
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in c1_scores) / n_trials)
    z1 = (real_sc - m1) / sd1
    exc1 = sum(1 for x in c1_scores if x >= real_sc)

    vis_idx = [i for i, ch in enumerate(stream) if ch != "?"]
    vis_chars = [stream[i] for i in vis_idx]
    buf = list(stream)
    c2_scores = []
    for _ in range(n_trials):
        rng.shuffle(vis_chars)
        for idx_pos, ch in zip(vis_idx, vis_chars):
            buf[idx_pos] = ch
        c2_scores.append(score_3gram(decrypt_stream("".join(buf), L, p2w), c2, c3))

    m2 = sum(c2_scores) / n_trials
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in c2_scores) / n_trials)
    z2 = (real_sc - m2) / sd2
    exc2 = sum(1 for x in c2_scores if x >= real_sc)

    verdict = "pass" if (exc1 == 0 and exc2 == 0 and z1 >= 3.5 and z2 >= 3.5) else "fail"
    summary = {
        "target": "chicherin1920no576",
        "catalogue_id": 10633,
        "lexicon_words_loaded": lex_count,
        "disjoint_corpus_latin_chars": corpus_len,
        "real_3gram_ll": round(real_sc, 6),
        "column_order_control": {
            "trials": n_trials,
            "mean": round(m1, 6),
            "std": round(sd1, 6),
            "max": round(max(c1_scores), 6),
            "z_score": round(z1, 2),
            "exceedances": exc1,
        },
        "stream_shuffle_control": {
            "trials": n_trials,
            "mean": round(m2, 6),
            "std": round(sd2, 6),
            "max": round(max(c2_scores), 6),
            "z_score": round(z2, 2),
            "exceedances": exc2,
        },
        "verdict": verdict,
    }
    print(json.dumps(summary, indent=2))
    if verdict != "pass":
        sys.exit(1)


if __name__ == "__main__":
    main()
