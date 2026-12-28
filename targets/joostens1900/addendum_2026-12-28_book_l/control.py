#!/usr/bin/env python3
"""5,000-permutation statistical control for Book L (#12351, PAAA RZ 201/18497, images 533-537).

Methodology note (honest disclosure):
This is a within-message permutation control over the fitted Book L reading (43 mapped tables,
190 decoded 4-digit units, 128 distinct decoded codegroups). It is NOT a blind held-out test:
the 10 newly added tables (5 verified, 5 single-line probable) were selected using Sittler 1879
line matches in French context.

Under each of 5,000 random permutations, the bijection from the 128 distinct decoded codegroups
to their 128 decoded French values is randomly shuffled (preserving exact unigram frequencies
and all 19 clear words in place). To avoid circularity, the scoring bigram set is generated
purely from closed-class French grammatical categories (subject pronouns, auxiliaries/modals,
clitics, prepositions, determiners, conjunctions, and negation adverbs — zero proper nouns,
zero content words, and zero pairs extracted from this telegram) and evaluated strictly across
adjacent unit boundaries (last word of unit i -> first word of unit i+1) so that intra-codegroup
multi-word Sittler entries cannot inflate either the real or null score.
"""
import csv
import math
import pathlib
import random
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent


def build_french_grammar_bigrams():
    """Pure closed-class French grammatical bigrams (lemma-compatible, zero content words)."""
    subj = ["je", "tu", "il", "elle", "on", "nous", "vous", "ils", "elles", "qui"]
    aux_mod = [
        "etre", "avoir", "faire", "pouvoir", "falloir", "devoir", "vouloir",
        "savoir", "aller", "venir", "en", "y", "ne", "me", "te", "se", "nous", "vous",
    ]
    preps = [
        "a", "de", "dans", "sur", "pour", "par", "avec", "sans", "sous",
        "vers", "entre", "avant", "apres", "chez", "contre", "depuis", "pendant",
    ]
    dets = [
        "le", "la", "les", "l", "un", "une", "des", "du", "au", "aux",
        "ce", "cet", "cette", "ces", "mon", "ma", "mes", "ton", "ta", "tes",
        "son", "sa", "ses", "notre", "nos", "votre", "vos", "leur", "leurs",
        "tout", "tous", "toute", "toutes", "quelque", "chaque", "plusieurs",
        "autre", "autres",
    ]
    conjs = [
        "et", "ou", "mais", "donc", "or", "ni", "car", "que", "si",
        "comme", "quand", "lorsque", "puisque",
    ]
    obj_pron = [
        "me", "te", "se", "nous", "vous", "le", "la", "les",
        "lui", "leur", "eux", "moi", "toi",
    ]
    neg_adv = [
        "ne", "pas", "plus", "jamais", "rien", "encore", "toujours",
        "bien", "mal", "mieux", "tres", "trop", "peu", "assez",
        "beaucoup", "aussi", "deja", "point", "guere",
    ]

    bigrams = set()
    # 1. Subject pronoun / relative 'qui' + auxiliary/modal/clitic
    for s in subj:
        for v in aux_mod:
            bigrams.add((s, v))
    # 2. Clitic 'en'/'y' + auxiliary/motion verb
    for cl in ("en", "y"):
        for v in ("etre", "avoir", "faire", "aller", "venir"):
            bigrams.add((cl, v))
    # 3. Preposition + determiner / pronoun / modal-infinitive
    for p in preps:
        for d in dets + obj_pron:
            bigrams.add((p, d))
        if p in ("a", "de", "pour", "sans", "avant", "apres"):
            for v in aux_mod[:10]:
                bigrams.add((p, v))
    # 4. Conjunction + subject / determiner / negation / clitic
    for c in conjs:
        for s in subj + dets + ["pas", "ne", "ou", "non", "oui", "bien", "en", "y"]:
            bigrams.add((c, s))
    # 5. Negation / polarity adverb + adverb / auxiliary
    for a in ("ne", "pas", "plus", "non"):
        for b in neg_adv + aux_mod[:10]:
            if a != b:
                bigrams.add((a, b))
    # 6. Copula 'etre' + preposition
    for p in ("a", "de", "dans", "sur", "pour", "par", "avec", "sans", "en", "sous", "chez"):
        bigrams.add(("etre", p))
    return bigrams


FRENCH_GRAMMAR_BIGRAMS = build_french_grammar_bigrams()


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
    """Count closed-class French grammatical bigrams strictly across adjacent unit boundaries."""
    units = []
    for t in toks:
        if re.fullmatch(r"\d{4}", t):
            if t in mapping:
                w = fold_words(mapping[t])
                units.append(w if w else None)
            else:
                units.append(None)  # break bigram across unread gap
        else:
            w = fold_words(t)
            units.append(w if w else None)
    hits = 0
    for u1, u2 in zip(units, units[1:]):
        if u1 is not None and u2 is not None and (u1[-1], u2[0]) in FRENCH_GRAMMAR_BIGRAMS:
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
    print(f"Closed-class French grammatical bigrams (cross-unit only, {len(FRENCH_GRAMMAR_BIGRAMS)} pairs, zero content words)")
    print(f"Real score: {real_score}")
    print(f"Null mean: {mean:.3f}, std: {std:.3f}, max: {max(scores)}")
    print(f"z-score: {z:.2f}, exceedances: {exceed}/{n_perm}")
    assert z >= 4.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
