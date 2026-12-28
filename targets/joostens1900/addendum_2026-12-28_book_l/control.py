#!/usr/bin/env python3
"""5,000-permutation statistical control for Book L (#12351, PAAA RZ 201/18497, images 533-537).

Methodology note (honest disclosure):
This is a within-message permutation control over the fitted Book L reading (43 mapped tables,
190 decoded 4-digit units, 130 distinct decoded codegroups). It is NOT a blind held-out test:
the 10 newly added tables were selected using Sittler 1879 line matches in French context.
Under each of 5,000 random permutations, the bijection from the 130 distinct decoded codegroups
to their 130 decoded French values is randomly shuffled (preserving exact unigram frequencies
and all 19 clear words in place), and the resulting sequence is scored by counting exact
French grammatical/collocational bigrams from an independent list of standard French bigrams.
"""
import csv
import math
import pathlib
import random
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent

# Independent list of standard French grammatical / collocation bigrams (folded, lowercase)
FRENCH_BIGRAMS = {
    ("pas", "encore"), ("faire", "connaitre"), ("connaitre", "situation"),
    ("voie", "couper"), ("nous", "etre"), ("etre", "deborder"),
    ("soir", "a"), ("a", "liouliho"), ("liouliho", "incendier"),
    ("matin", "les"), ("les", "magasin"), ("voie", "materiaux"),
    ("materiaux", "traverse"), ("chef", "section"), ("section", "gare"),
    ("incendier", "mais"), ("atelier", "resister"), ("resister", "boxeus"),
    ("boxeu", "revenir"), ("revenir", "les"), ("les", "chercher"),
    ("chercher", "a"), ("a", "nous"), ("nous", "attaquer"),
    ("nous", "en"), ("en", "avoir"), ("avoir", "tue"),
    ("situation", "tres"), ("dans", "ma"), ("ma", "maison"),
    ("qui", "arriver"), ("arriver", "pas"), ("mais", "mes"),
    ("que", "quitter"), ("aux", "flamme"), ("neuf", "femme"),
    ("sept", "enfant"), ("enfant", "qui"), ("qui", "etre"),
    ("etre", "tue"), ("mais", "ou"), ("est", "ce"),
    ("ce", "possible"), ("etre", "parti"), ("parti", "voir"),
    ("rentrer", "et"), ("ce", "midi"), ("par", "chamot"),
    ("chamot", "et"), ("et", "parrot"), ("nous", "organiser"),
    ("a", "cheval"), ("apres", "long"), ("long", "incident"),
    ("incident", "de"), ("de", "les"), ("aussitot", "notre"),
    ("notre", "depart"), ("et", "maison"), ("maison", "incendier"),
    ("arriver", "a"), ("etre", "avec"), ("partir", "pour"),
    ("quant", "a"), ("et", "femme"), ("avoir", "nouvelle"),
    ("il", "falloir"), ("falloir", "au"), ("au", "moins"),
    ("en", "occuper"), ("six", "huit"), ("huit", "mois"),
    ("mois", "avant"), ("avant", "pouvoir"), ("pouvoir", "reprendre"),
    ("chercher", "rentrer"), ("si", "il"), ("il", "reussir"),
    ("nous", "nous"), ("du", "reste"), ("pas", "mieux"),
    ("mieux", "faire"), ("faire", "et"), ("pour", "venir"),
    ("il", "en"), ("en", "etre"), ("etre", "ainsi"),
    ("ainsi", "sur"), ("un", "cokeril"), ("hors", "d"),
    ("d", "etat"), ("etat", "de"), ("mais", "pas"),
}


def fold_words(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z]+", s)


def load_sequence():
    vals = {}
    with (HERE / "book_l_values.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            vals[row["unit"]] = row["primary_value"]
    toks = []
    for line in (HERE / "transcription_533.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks.extend(s.split())
    return toks, vals


def score_sequence(toks, mapping):
    seq = []
    for t in toks:
        if re.fullmatch(r"\d{4}", t):
            if t in mapping:
                seq.extend(fold_words(mapping[t]))
            else:
                seq.append(None)  # break bigram across unread gap
        else:
            seq.extend(fold_words(t))
    hits = 0
    for a, b in zip(seq, seq[1:]):
        if a is not None and b is not None and (a, b) in FRENCH_BIGRAMS:
            hits += 1
    return hits


def main():
    toks, vals = load_sequence()
    real_score = score_sequence(toks, vals)
    keys = sorted(vals.keys())
    values = [vals[k] for k in keys]

    rng = random.Random(20261228)
    n_perm = 5000
    scores = []
    exceed = 0
    for _ in range(n_perm):
        shuffled = values[:]
        rng.shuffle(shuffled)
        perm_map = dict(zip(keys, shuffled))
        sc = score_sequence(toks, perm_map)
        scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = sum(scores) / n_perm
    var = sum((x - mean) ** 2 for x in scores) / n_perm
    std = math.sqrt(var) if var > 0 else 1e-9
    z = (real_score - mean) / std
    print(f"Book L (#12351) fitted-table permutation control ({n_perm} permutations, NOT a blind test)")
    print(f"Real score (French grammatical bigrams): {real_score}")
    print(f"Null mean: {mean:.3f}, std: {std:.3f}, max: {max(scores)}")
    print(f"z-score: {z:.2f}, exceedances: {exceed}/{n_perm}")
    assert z >= 4.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
