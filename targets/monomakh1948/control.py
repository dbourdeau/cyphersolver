"""Statistical null control for monomakh1948 (Catalogue #13074).

Evaluates the period-6 Gronsfeld key [2, 5, 1, 5, 1, 2] over all 94 cipher letters
of the autobiography of M. M., cover name Monomakh (acdvr-73-1-361) using a Ukrainian character
bigram LM trained on disjoint Ukrainian text, against:
  1. 5,000 random period-6 digit keys (shifts 0..9)
  2. 5,000 random period-6 full-alphabet keys (shifts 0..31)
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 5, 1, 5, 1, 2]
N = len(ALPH)
IDX = {c: i for i, c in enumerate(ALPH)}

REF_CORPUS = (
    "я народився в селянській сімї по закінченні народної школи в рідному селі "
    "вчився я в учительському семінарі в сокалі де здав іспит зрілості у вересні "
    "дістав учительську посаду на протязі двох років мойого вчителювання був я "
    "контрактовим учителем незадовго після мойого прибуття я запізнався з одним "
    "земляком від якого довідався що в цьому повіті вчителює більше українців "
    "почувши це я зрадів і ждав нагоди щоб познайомитись з ними весною одержав "
    "від учителя запрошення на шевченківське свято яке влаштовувала українська "
    "колонія емігрантів з великої україни тут вперше я стрінувся з іншими "
    "вчителями українцями і з нашими братами зі східних областей від цього часу "
    "познайомившись ближче почав з ними співпрацювати згодом вступив я в члени "
    "і став передплачувати наші видання крім цього приходили до мене всякі "
    "новини українські книжки у шкільному році мене часто перекидано з одної "
    "посади на другу тому що я як контрактовий учитель заступав хвилево вчителів "
    "які були на відпустках але тут я довго не забарився бо до кінця шкільного "
    "року побув ще в двох місцевостях польсько німецька війна застала мене таки "
    "в рідному селі до польської армії мене не покликано бо я військово нездібний "
    "з приходом більшовиків я вирішив залишитися на рідній землі і вчителював "
    "спочатку в місті а опісля в селі де викладав географію у вищих клясах "
    "під час німецької окупації я був управителем народної школи крім цього був "
    "секретарем при місцевому комітеті в лютому я одружився з учителькою "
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
            _, _, ct_sp = s.split("\t")
            ct = ct_sp.replace(" ", "").lower()
            spans.append([IDX[c] for c in ct])
    return spans

def score_key(spans, key, logp):
    tot = 0.0
    n_bg = 0
    for ct in spans:
        pt = [(c - key[i % len(key)]) % N for i, c in enumerate(ct)]
        for a, b in zip(pt, pt[1:]):
            tot += logp[a][b]
            n_bg += 1
    return tot / n_bg

def main():
    logp = build_bigram_lm(REF_CORPUS)
    spans = load_spans()
    real_score = score_key(spans, KEY, logp)
    rng = random.Random(19481127)
    trials = 5000

    c1 = [score_key(spans, [rng.randint(0, 9) for _ in range(6)], logp) for _ in range(trials)]
    m1 = sum(c1) / trials
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in c1) / trials)
    z1 = (real_score - m1) / sd1
    ex1 = sum(1 for x in c1 if x >= real_score)

    c2 = [score_key(spans, [rng.randint(0, N - 1) for _ in range(6)], logp) for _ in range(trials)]
    m2 = sum(c2) / trials
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in c2) / trials)
    z2 = (real_score - m2) / sd2
    ex2 = sum(1 for x in c2 if x >= real_score)

    print(f"Real period-6 key [2,5,1,5,1,2] bigram log-likelihood: {real_score:.4f}")
    print(f"Control 1 (5000 random 0..9 keys, period 6):  mean={m1:.4f}, sd={sd1:.4f}, max={max(c1):.4f}, z={z1:.2f}, exceed={ex1}/{trials}")
    print(f"Control 2 (5000 random 0..31 keys, period 6): mean={m2:.4f}, sd={sd2:.4f}, max={max(c2):.4f}, z={z2:.2f}, exceed={ex2}/{trials}")
    assert z1 > 5.0 and ex1 == 0, f"Control 1 failed: z={z1}, ex={ex1}"
    assert z2 > 5.0 and ex2 == 0, f"Control 2 failed: z={z2}, ex={ex2}"
    print("PASS: recovered period-6 key separates decisively from both 5,000-trial null distributions.")

if __name__ == "__main__":
    main()
