"""Non-circular shuffled-line-key control for Mazzini letter VMMMDCCCCXCVII (Catalogue #11066).
Shuffles the letters within each line of Manzoni's Carmagnola chorus (preserving exact line lengths
and letter multisets) 5,000 times and scores the decoded words using a general Italian character
trigram + bigram log-likelihood model trained on neutral classical Italian prose (Dante, Manzoni's
Promessi Sposi, Leopardi; zero words from this target). Run: python control.py"""
import collections
import importlib.util
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

ITALIAN_CORPUS = """
nel mezzo del cammin di nostra vita mi ritrovai per una selva oscura che la diritta via era smarrita
ahi quanto a dir qual era e cosa dura esta selva selvaggia e aspra e forte che nel pensier rinova la paura
quel ramo del lago di como che volge a mezzogiorno tra due catene non interrotte di monti tutto a seni e a golfi
a seconda dello sporgere e del rientrare di quelli vien quasi a un tratto a ristringersi e a prender corso e figura di fiume
tra un promontorio a destra e un ampia costiera dall altra parte e il ponte che ivi congiunge le due rive
par che renda ancor piu sensibile all occhio questa trasformazione e segni il punto in cui il lago cessa e l adda rincomincia
per ripigliar poi nome di lago dove le rive allontanandosi di nuovo lascian l acqua distendersi e rallentarsi in nuovi golfi e in nuovi seni
sempre caro mi fu quest ermo colle e questa siepe che da tanta parte dell ultimo orizzonte il guardo esclude
ma sedendo e mirando interminati spazi di la da quella e sovrumani silenzi e profondissima quiete io nel pensier mi fingo
la liberta dei popoli nasce dalla coscienza del dovere e dalla volonta ferma di chi non cede alla forza
ogni giorno porta nuove cure e nuove speranze per la patria che attende il riscatto e l unita delle sue genti
scrivo queste righe in fretta per avvertire gli amici delle cose avvenute durante la settimana trascorsa
le notizie giunte da ogni provincia confermano che gli animi sono pronti e che bisogna agire con prudenza e fermezza
non conviene indugiare oltre quando le circostanze volgono favorevoli al disegno comune
""".lower()

def build_model(text):
    words = ["".join(c for c in w if "a" <= c <= "z") for w in text.split()]
    words = [w for w in words if w]
    tri = collections.Counter()
    bi = collections.Counter()
    for w in words:
        s = "^" + w + "$"
        for i in range(len(s) - 2):
            tri[s[i:i+3]] += 1
        for i in range(len(s) - 1):
            bi[s[i:i+2]] += 1
    total_tri = sum(tri.values()) + (28 ** 3) * 0.5
    total_bi = sum(bi.values()) + (28 ** 2) * 0.5
    return tri, bi, total_tri, total_bi

TRI, BI, TOTAL_TRI, TOTAL_BI = build_model(ITALIAN_CORPUS)

def score_words(words):
    sc = 0.0
    for w in words:
        s = "^" + w + "$"
        for i in range(len(s) - 2):
            sc += math.log((TRI[s[i:i+3]] + 0.5) / TOTAL_TRI)
        for i in range(len(s) - 1):
            sc += 0.5 * math.log((BI[s[i:i+2]] + 0.5) / TOTAL_BI)
    return sc

def main():
    base = rp.key()
    mech = rp.mechanical()
    unit_groups = [[u for u, _ in w] for _, words in mech for w in words]

    def decode(table):
        return ["".join(table.get(u, "#") for u in ug) for ug in unit_groups]

    real_words = decode(base)
    real_score = score_words(real_words)

    by_line = {}
    for u in base:
        k, ln, _ = u.split(".")
        by_line.setdefault((k, ln), []).append(u)

    rng = random.Random(18690918)
    trials = 5000
    null_scores = []
    for _ in range(trials):
        t = dict(base)
        for us in by_line.values():
            vals = [base[u] for u in us]
            rng.shuffle(vals)
            t.update(zip(us, vals))
        null_scores.append(score_words(decode(t)))

    mean = sum(null_scores) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / trials)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    ge = sum(1 for x in null_scores if x >= real_score)
    p = (ge + 1) / (trials + 1)

    res = {
        "trials": trials,
        "seed": 18690918,
        "real_words": real_words,
        "real_score": round(real_score, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "z_score": round(z, 3),
        "exceedances": ge,
        "p_value": round(p, 5),
    }
    (HERE / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(f"Real words: {real_words}")
    print(f"Real={real_score:.3f}, null={mean:.3f}+/-{sd:.3f}, z={z:+.3f}, ge={ge}/{trials}, p={p:.5f}")

if __name__ == "__main__":
    main()
