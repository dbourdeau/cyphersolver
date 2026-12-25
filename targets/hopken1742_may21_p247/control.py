#!/usr/bin/env python3
"""Non-circular 5,000-trial shuffled-key Swedish trigram control on hopken1742_may21_p247 (Cat. #2244)."""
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

GENERIC_SV = (
    "och att det som en ett med for till af av pa vid man han hon vi de den dem sig sin "
    "sitt sina har hade hafva hafwer skall skulle kan kunde vill ville var vara blifvit "
    "blifwa blef ar ej icke uti utan men dock eller samt om nar hwar hwad hwilken hwilket "
    "hwilka efter under ofwer emot fran igenom genom allenast emedlertid dageligen snart "
    "kunna beratta gifva taga komma gora saga weta se hora tro mena hoppas bedja skrifva "
    "lasa stalla halla lagga draga fara folja finna bliva taga lata ga sta ligga sitta "
    "mycket litet stor liten god battre bast ny gammal lang kort hog lag stark svag ratt "
    "fel klar mork latt svar saker viss mojlig nojd nodvandig tid dag ar manad stund gang"
).split()


def fold_sv(s):
    s = s.lower()
    for a, b in [("å", "a"), ("ä", "a"), ("ö", "o"), ("é", "e"), ("ü", "u")]:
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
            if len(parts) >= 2 and re.fullmatch(r"\d{4}", parts[0].strip()):
                k[parts[0].strip()] = parts[1].strip()
    return k


def load_swedish_lexicon():
    for rel in [
        os.path.join(HERE, "..", "..", "lang", "lexicons", "sv.json.gz"),
        os.path.join(HERE, "..", "..", "..", "lang", "lexicons", "sv.json.gz"),
    ]:
        p = os.path.normpath(rel)
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as f:
                data = json.load(f)
            words = data if isinstance(data, list) else data.get("words", list(data.keys()))
            return [w for w in words if isinstance(w, str)], "lang/lexicons/sv.json.gz"
    return GENERIC_SV, "generic_sv_function_words"


def main():
    key_map = load_key(KEY_PATH)
    groups = []
    with open(TRANS_PATH, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            body = line.split(":", 1)[1] if ":" in line else line
            body = re.sub(r"\[[^\]]+\]", " ", body)
            groups.extend(re.findall(r"\b\d{4}\b", body))
    mapped = [g for g in groups if g in key_map]

    words, lex_src = load_swedish_lexicon()
    counts = {}
    total = 0
    for w in words:
        w2 = "^" + re.sub(r"[^a-z]", "", fold_sv(w)) + "$"
        for i in range(len(w2) - 2):
            tg = w2[i : i + 3]
            counts[tg] = counts.get(tg, 0) + 1
            total += 1
    vocab = len(counts) + 1

    bg_counts = {}
    bg_total = 0
    for w in words:
        w2 = re.sub(r"[^a-z]", "", fold_sv(w))
        for i in range(len(w2) - 1):
            bg = w2[i : i + 2]
            bg_counts[bg] = bg_counts.get(bg, 0) + 1
            bg_total += 1
    bg_vocab = len(bg_counts) + 1

    def score_text(text):
        s = re.sub(r"[^a-z]", "", fold_sv(text))
        ll = 0.0
        n = 0
        for i in range(len(s) - 1):
            c = bg_counts.get(s[i : i + 2], 0) + 0.5
            ll += math.log(c / (bg_total + 0.5 * bg_vocab))
            n += 1
        for i in range(len(s) - 2):
            c = counts.get(s[i : i + 3], 0) + 0.1
            ll += math.log(c / (total + 0.1 * vocab))
            n += 1
        return ll / max(n, 1)

    real_score = score_text("".join(key_map[g] for g in mapped))
    n_trials = 5000
    rng = random.Random(17420521)
    active_keys = sorted(set(mapped))
    all_keys = sorted(key_map.keys())
    all_vals = [key_map[k] for k in all_keys]
    nulls = []
    for _ in range(n_trials):
        shuf = all_vals[:]
        rng.shuffle(shuf)
        smap = dict(zip(all_keys, shuf))
        nulls.append(score_text("".join(smap[g] for g in mapped)))

    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in nulls if x >= real_score)
    res = {
        "target": "hopken1742_may21_p247",
        "catalogue_id": 2244,
        "lexicon": lex_src,
        "groups_tested": len(mapped),
        "distinct_groups": len(active_keys),
        "n_trials": n_trials,
        "seed": 17420521,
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
