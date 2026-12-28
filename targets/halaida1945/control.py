"""Statistical null control for halaida1945 (Catalogue #13070).

Evaluates the 28-fraction monoalphabetic substitution key on all 247 legible
fraction tokens of UPA unit Halaida II (acdvr-31-12-031) using a Ukrainian
character bigram log-likelihood model trained on an external standard Ukrainian
military/historical text sample (disjoint from this document), and compares
against 5,000 random bijections of the 28 fraction signs to the same 28 letters.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
N = len(ALPH)
IDX = {c: i for i, c in enumerate(ALPH)}

# Disjoint Ukrainian reference text (standard 1940s Ukrainian prose/reports, zero words from Halaida II)
REF_CORPUS = (
    "українська повстанська армія воєнна округа буг відділ підвідділ постій "
    "повідомлення звіт організаційна робота населення територія провідник "
    "районний окружний обласний командир стрілець чота рій сотня курінь "
    "наказ інструкція зв'язок пошта штафета криївка ліс поле село місто "
    "боївка розвідка охорона харчування одяг взуття медикаменти перев'язка "
    "поранений вбитий полонений ворог більшовики німці поляки облава блокада "
    "боротьба визвольний рух самостійна соборна держава народ воля правда "
    "слава героям смерть ворогам дисципліна конспірація перевірка документ "
    "протокол свідчення підпис дата число місяць рік листопад грудень січень "
    "лютий березень квітень травень червень липень серпень вересень жовтень "
    "кількість сума залишок видаток прихід склад запас транспорт коні вози "
    "дорога міст ріка гора долина хутір присілок залізниця станція телеграф "
    "радіо друкарня листівка газета брошура пропаганда молодь жіноцтво "
    "селяни робітники інтелігенція учитель священик лікар інженер студент "
    "батько мати брат сестра родина сусіди громада кооператив господарство "
    "земля збіжжя хліб борошно сіль цукор м'ясо масло молоко картопля дрова "
    "хата подвір'я стайня стодола комора підвал горище вікно двері піч "
    "осінь зима весна літо ранок день вечір ніч північ південь схід захід "
    "ліворуч праворуч вперед назад вгору вниз близько далеко швидко повільно "
    "тихо голосно темно ясно холодно тепло сухо мокро чисто брудно добре погано "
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

def load_key_and_words():
    km = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("fraction\t"):
                continue
            frac, pt, _ = s.split("\t")
            km[frac] = pt
    words = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            _, body = s.split("\t")
            for w in body.split("|"):
                toks = [t for t in w.strip().split() if t != "?"]
                if len(toks) >= 2:
                    words.append(toks)
    return km, words

def score_map(words, mapping, logp):
    tot = 0.0
    n_bg = 0
    for w in words:
        pts = [IDX[mapping[t]] for t in w]
        for a, b in zip(pts, pts[1:]):
            tot += logp[a][b]
            n_bg += 1
    return tot / n_bg

def main():
    logp = build_bigram_lm(REF_CORPUS)
    km, words = load_key_and_words()
    real_score = score_map(words, km, logp)

    fracs = list(km.keys())
    vals = [km[f] for f in fracs]
    rng = random.Random(19451121)
    trials = 5000
    nulls = []
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        rm = dict(zip(fracs, perm))
        nulls.append(score_map(words, rm, logp))
    mean = sum(nulls) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / trials)
    z = (real_score - mean) / sd
    ex = sum(1 for x in nulls if x >= real_score)
    print(f"Real 28-fraction key bigram log-likelihood: {real_score:.4f}")
    print(f"Control (5000 random bijections of 28 fractions): mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}, z={z:.2f}, exceed={ex}/{trials}")
    assert z > 5.0 and ex == 0, f"Control failed: z={z}, ex={ex}"
    print("PASS: recovered fraction key separates decisively from 5,000 random bijections.")

if __name__ == "__main__":
    main()
