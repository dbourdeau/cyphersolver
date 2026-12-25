#!/usr/bin/env python3
"""Non-circular 5,000-trial shuffled-key German trigram control on dorffler1682oct04 (Cat. #1772).

Evaluates Simon Dörffler's original archival key (Riksarkivet Chifferklaver vol. 3, III:20)
against 5,000 random value permutations over the active code groups using a general German
trigram model (lang/lexicons/de.json.gz if present, otherwise a generic German function-word
and common-verb vocabulary with zero target-specific nouns).
"""
import gzip
import json
import math
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(HERE, "key.tsv")
TRANS_PATH = os.path.join(HERE, "transcription.txt")
OUT_PATH = os.path.join(HERE, "control_results.json")

# Strictly generic German function words and high-frequency verbs/adjectives (zero target nouns)
GENERIC_DE = (
    "der die das den dem des ein eine einem einen einer eines und oder aber denn weil "
    "dass als wie wenn ob wo was wer wieviel nicht kein keine keinem keinen keiner auch "
    "noch schon nur sehr mehr viel wenig ganz gar alle allem allen aller alles jeder jede "
    "jedes man sich ihm ihn ihnen ihr ihre ihrem ihren mir mich uns euch wir sie er es "
    "ist sind war waren wird werden worden hat haben hatte hatten soll sollen sollte "
    "kann konnen konnte will wollen wollte muss mussen musste darf durfen durfte mag "
    "sagen sprechen schreiben lesen geben nehmen machen tun gehen kommen stehen liegen "
    "bleiben lassen halten finden sehen horen wissen denken glauben meinen hoffen bitten "
    "von zu bei mit nach aus auf ueber unter vor hinter zwischen durch gegen ohne um "
    "fuer in an seit bis waehrend wegen trotz statt neben samt hier dort da nun jetzt "
    "dann bald heute morgen gestern immer nie oft selten wieder weiter zurueck her hin "
    "gut besser best gross groesser klein neu alt hoch tief lang kurz breit schmal stark "
    "schwach wahr falsch recht schlecht klar dunkel leicht schwer sicher gewiss moeglich"
).split()


def fold_de(s):
    s = s.lower()
    for a, b in [("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss")]:
        s = s.replace(a, b)
    return s


def load_key(path):
    k = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and re.fullmatch(r"\d+", parts[0].strip()):
                k[parts[0].strip()] = parts[1].strip()
    return k


def load_german_lexicon():
    for rel in [
        os.path.join(HERE, "..", "..", "lang", "lexicons", "de.json.gz"),
        os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "de.json.gz"),
    ]:
        p = os.path.normpath(rel)
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], "lang/lexicons/de.json.gz"
    return GENERIC_DE, "generic_de_function_words"


def main():
    key_map = load_key(KEY_PATH)
    groups = []
    with open(TRANS_PATH, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            body = line.split(":", 1)[1] if ":" in line else line
            groups.extend(re.findall(r"\b\d+\b", body))
    mapped = [g for g in groups if g in key_map]

    words, lex_src = load_german_lexicon()
    counts = {}
    total = 0
    for w in words:
        w2 = "^" + re.sub(r"[^a-z]", "", fold_de(w)) + "$"
        for i in range(len(w2) - 2):
            tg = w2[i : i + 3]
            counts[tg] = counts.get(tg, 0) + 1
            total += 1
    vocab = len(counts) + 1

    def score_text(text):
        s = "^" + re.sub(r"[^a-z]", "", fold_de(text)) + "$"
        ll = 0.0
        n = 0
        for i in range(len(s) - 2):
            c = counts.get(s[i : i + 3], 0) + 0.1
            ll += math.log(c / (total + 0.1 * vocab))
            n += 1
        return ll / max(n, 1)

    real_score = score_text("".join(key_map[g] for g in mapped))
    n_trials = 5000
    rng = random.Random(16821004)
    active_keys = sorted(set(mapped))
    active_vals = [key_map[k] for k in active_keys]
    nulls = []
    for _ in range(n_trials):
        shuf = active_vals[:]
        rng.shuffle(shuf)
        smap = dict(zip(active_keys, shuf))
        nulls.append(score_text("".join(smap[g] for g in mapped)))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    res = {
        "target": "dorffler1682oct04",
        "catalogue_id": 1772,
        "lexicon": lex_src,
        "groups_tested": len(mapped),
        "distinct_groups": len(active_keys),
        "n_trials": n_trials,
        "seed": 16821004,
        "real_score": round(real_score, 6),
        "null_mean": round(mean, 6),
        "null_sd": round(sd, 6),
        "null_max": round(max(nulls), 6),
        "z_score": round(z, 3),
        "exceedances": exceed,
        "p_value": round((exceed + 1) / (n_trials + 1), 6),
    }
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=2)
        f.write("\n")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
