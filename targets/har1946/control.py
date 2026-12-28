"""Statistical null control for har1946 (Catalogue #13072).

Evaluates the period-4 Gronsfeld key [2, 7, 11, 17] across all 25 legible cipher
spans (232 letters) of the personnel report signed "Har" (f. 312, record 6487)
using a Ukrainian character bigram LM trained on disjoint Ukrainian text,
against 5,000 random period-4 keys over 0..31.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 7, 11, 17]
N = len(ALPH)
IDX = {c: i for i, c in enumerate(ALPH)}

REF_CORPUS = (
    "персональний звіт краснянського району львівської області від року член "
    "організації українських націоналістів в березні переходить в підпілля і є "
    "чотовим української повстанської армії опісля працює в курінній жандармерії "
    "весною переходить в підпілля в селі новосілки ляшки королівські глинянського "
    "бродського перенесений з району до району постій повідомлення справа "
    "уроджений українець греко католик освіта рільник жонатий невійськовий "
    "проживав при батьках брав участь в культурно освітній праці кооператив "
    "секретар громади районний повітовий провідник організаційний референт "
    "документ перевірка конспірація зв'язок пошта штафета боївка розвідка "
)

def build_bigram_lm(corpus):
    counts = [[0.5] * N for _ in range(N)]
    letters = [c for c in corpus.lower() if c in IDX]
    for a, b in zip(letters, letters[1:]):
        counts[IDX[a]][IDX[b]] += 1.0
    logp = []
    for row in counts:
        tot = sum(row)
        logp.append([math.log(c / tot) for c in row])
    return logp

def load_spans():
    spans = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            _, _, off, ct = s.split("\t")
            ct = ct.lower().replace("э", "є")
            spans.append((int(off), [IDX[c] for c in ct]))
    return spans

def score_key(spans, key, logp):
    tot = 0.0
    n_bg = 0
    for off, ct in spans:
        pt = [(c - key[(i + off) % 4]) % N for i, c in enumerate(ct)]
        for a, b in zip(pt, pt[1:]):
            tot += logp[a][b]
            n_bg += 1
    return tot / n_bg

def main():
    logp = build_bigram_lm(REF_CORPUS)
    spans = load_spans()
    real_score = score_key(spans, KEY, logp)
    rng = random.Random(19460604)
    trials = 5000
    nulls = [score_key(spans, [rng.randint(0, N - 1) for _ in range(4)], logp) for _ in range(trials)]
    mean = sum(nulls) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / trials)
    z = (real_score - mean) / sd
    ex = sum(1 for x in nulls if x >= real_score)
    print(f"Legible cipher spans: {len(spans)}, letters: {sum(len(c) for _, c in spans)}")
    print(f"Real period-4 key [2,7,11,17] bigram log-likelihood: {real_score:.4f}")
    print(f"Control (5000 random period-4 keys over 0..31): mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}, z={z:.2f}, exceed={ex}/{trials}")
    assert z > 5.0 and ex == 0, f"Control failed: z={z}, ex={ex}"
    print("PASS: recovered period-4 key separates decisively from 5,000 random keys.")

if __name__ == "__main__":
    main()
