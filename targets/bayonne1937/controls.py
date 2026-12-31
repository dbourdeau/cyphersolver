#!/usr/bin/env python3
"""Self-contained statistical control test for bayonne1937 (zero external paths).

Evaluates:
  1. Zero-shot out-of-sample test of the 44-pair primary key from the 9 January 1937
     clear/cipher pair (0001/027942 ff. 48-49, zero parameters fitted to either bare
     telegram) against 1,000 random-key permutations and 1,000 shuffled-pair texts on
     027942_f50 (101/155 pairs) and 034_05237_f1 (52/79 pairs).
  2. Full strict 84-pair key (MGL CDXXXVI + 87=C; 84, 30, 74 left unread) against
     1,000 random-key permutations and 1,000 shuffled-pair texts on 027942_f50,
     034_05237_f1, and both combined.
  3. Exhaustive 26-letter test on pair 87 across all 6 occurrences in 027942_f50,
     comparing 87=C against MGL CDXXXVI's 87=R and all 24 other Spanish letters.

Run:
  python3 controls.py --write
  python3 controls.py --check
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import replay

SEED = 20261230
TRIALS = 1000

# Public-domain Spanish prose snippet (Cervantes, Don Quijote, 1605; zero overlap with
# 1937 Basque telegrams) used only to estimate a key-independent Spanish character
# bigram log-probability table for reproducible standalone control scoring.
REF_ES_PROSE = (
    "en un lugar de la mancha de cuyo nombre no quiero acordarme no ha mucho tiempo "
    "que vivia un hidalgo de los de lanza en astillero adarga antigua rocin flaco y "
    "galgo corredor una olla de algo mas vaca que carnero salpicon las mas noches "
    "duelos y quebrantos los sabados lantejas los viernes algun palomino de anadidura "
    "los domingos consumian las tres partes de su hacienda el resto della concluian "
    "sayo de velarte calzas de velludo para las fiestas con sus pantuflos de lo mesmo "
    "y los dias de entresemana se honraba con su vellori de lo mas fino tenia en su casa "
    "una ama que pasaba de los cuarenta y una sobrina que no llegaba a los veinte y un "
    "mozo de campo y plaza que asi ensillaba el rocin como tomaba la podadera frisaba "
    "la edad de nuestro hidalgo con los cincuenta anos era de complexion recia seco de "
    "carnes enjuto de rostro gran madrugador y amigo de la caza quieren decir que tenia "
    "el sobrenombre de quijada o quesada que en esto hay alguna diferencia en los autores "
    "que deste caso escriben aunque por conjeturas verosimiles se deja entender que se "
    "llamaba quijana pero esto importa poco a nuestro cuento basta que en la narracion "
    "del no se salga un punto de la verdad es pues de saber que este sobredicho hidalgo "
    "los ratos que estaba ocioso que eran los mas del ano se daba a leer libros de "
    "caballerias con tanta aficion y gusto que olvido casi de todo punto el ejercicio de "
    "la caza y aun la administracion de su hacienda y llego a tanto su curiosidad y "
    "desatino en esto que vendio muchas hanegas de tierra de sembradura para comprar "
    "libros de caballerias en que leer y asi llevo a su casa todos cuantos pudo haber "
    "dellos y de todos ningunos le parecian tan bien como los que compuso el famoso "
    "feliciano de silva porque la claridad de su prosa y aquellas entricadas razones "
    "suyas le parecian de perlas y mas cuando llegaba a leer aquellos requiebros y "
    "cartas de desafios donde en muchas partes hallaba escrito la razon de la sinrazon "
    "que a mi razon se hace de tal manera mi razon enflaquece que con razon me quejo "
    "de la vuestra fermosura con estas razones perdia el pobre caballero el juicio y "
    "desvelabase por entenderlas y desentranarles el sentido que no se lo sacara ni "
    "las entendiera el mesmo aristoteles si resucitara para solo ello"
)

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A2I = {c: i for i, c in enumerate(ALPHA)}


def build_bigram_logp() -> list[list[float]]:
    clean = [A2I[c] for c in REF_ES_PROSE.upper() if c in A2I]
    counts = [[0.25] * 26 for _ in range(26)]
    for x, y in zip(clean, clean[1:]):
        counts[x][y] += 1.0
    logp = [[0.0] * 26 for _ in range(26)]
    for i in range(26):
        tot = sum(counts[i])
        for j in range(26):
            logp[i][j] = math.log(counts[i][j] / tot)
    return logp


LOGP2 = build_bigram_logp()


def score_sequence(pairs: list[str], kmap: dict[str, str]) -> tuple[float, int]:
    """Mean Spanish character bigram log-prob across decoded contiguous letter runs."""
    tot = 0.0
    n = 0
    prev = None
    for p in pairs:
        v = kmap.get(p)
        if v and len(v) == 1 and v in A2I:
            idx = A2I[v]
            if prev is not None:
                tot += LOGP2[prev][idx]
                n += 1
            prev = idx
        else:
            prev = None
    return (tot / n if n else float("-inf")), n


def run_nulls(pairs: list[str], kmap: dict[str, str], rng: random.Random) -> dict:
    obs, n_bg = score_sequence(pairs, kmap)
    # Random-key null: permute values among the keys present in kmap
    keys = sorted(kmap.keys())
    vals = [kmap[k] for k in keys]
    rk_scores = []
    rk_ge = 0
    for _ in range(TRIALS):
        sh = vals[:]
        rng.shuffle(sh)
        sc, _ = score_sequence(pairs, dict(zip(keys, sh)))
        rk_scores.append(sc)
        if sc >= obs:
            rk_ge += 1
    # Shuffled-pair null: permute the ciphertext pairs (leaving open positions random)
    sp_scores = []
    sp_ge = 0
    for _ in range(TRIALS):
        sp = pairs[:]
        rng.shuffle(sp)
        sc, _ = score_sequence(sp, kmap)
        sp_scores.append(sc)
        if sc >= obs:
            sp_ge += 1

    def stats(xs: list[float]) -> tuple[float, float, float, float]:
        mean = sum(xs) / len(xs)
        sd = (sum((x - mean) ** 2 for x in xs) / max(1, len(xs) - 1)) ** 0.5
        z = (obs - mean) / sd if sd > 0 else float("inf")
        return mean, sd, max(xs), z

    rk_m, rk_sd, rk_max, rk_z = stats(rk_scores)
    sp_m, sp_sd, sp_max, sp_z = stats(sp_scores)
    return {
        "n_bigrams": n_bg,
        "obs": obs,
        "rk_ge": rk_ge, "rk_mean": rk_m, "rk_sd": rk_sd, "rk_max": rk_max, "rk_z": rk_z,
        "sp_ge": sp_ge, "sp_mean": sp_m, "sp_sd": sp_sd, "sp_max": sp_max, "sp_z": sp_z,
    }


def build_controls_tsv() -> str:
    rng = random.Random(SEED)
    tiers = replay.tier_keys()
    pB = replay.extract_pairs("027942_f50")
    pC = replay.extract_pairs("034_05237_f1")

    runs = [
        ("027942_f50", "zero_shot_027942_48_49_44pairs", pB, tiers["step_i_48_49"]),
        ("034_05237_f1", "zero_shot_027942_48_49_44pairs", pC, tiers["step_i_48_49"]),
        ("027942_f50", "full_strict_84pairs_MGL_plus_87C", pB, tiers["step_iii_combined"]),
        ("034_05237_f1", "full_strict_84pairs_MGL_plus_87C", pC, tiers["step_iii_combined"]),
        ("combined_f50_05237", "full_strict_84pairs_MGL_plus_87C", pB + ["??"] + pC, tiers["step_iii_combined"]),
    ]

    lines = [
        "scope\tkey_stage\tbigrams\tobs_logp\trandom_key_ge\trandom_key_mean\trandom_key_sd\trandom_key_max\trandom_key_z\tshuffled_pair_ge\tshuffled_pair_mean\tshuffled_pair_sd\tshuffled_pair_max\tshuffled_pair_z"
    ]
    for scope, stage, pairs, kmap in runs:
        r = run_nulls(pairs, kmap, rng)
        assert r["rk_ge"] == 0, (scope, stage, r)
        assert r["sp_ge"] == 0, (scope, stage, r)
        lines.append(
            f"{scope}\t{stage}\t{r['n_bigrams']}\t{r['obs']:.4f}\t"
            f"{r['rk_ge']}/{TRIALS}\t{r['rk_mean']:.4f}\t{r['rk_sd']:.4f}\t{r['rk_max']:.4f}\t{r['rk_z']:.2f}\t"
            f"{r['sp_ge']}/{TRIALS}\t{r['sp_mean']:.4f}\t{r['sp_sd']:.4f}\t{r['sp_max']:.4f}\t{r['sp_z']:.2f}"
        )

    # Pair 87 exhaustive 26-letter ranking across all 6 occurrences in 027942_f50
    scores_87 = []
    for ch in ALPHA:
        km = {**tiers["step_iii_combined"], "87": ch}
        sc, _ = score_sequence(pB, km)
        scores_87.append((sc, ch))
    scores_87.sort(reverse=True)
    rank_c = next(i + 1 for i, (_, ch) in enumerate(scores_87) if ch == "C")
    rank_r = next(i + 1 for i, (_, ch) in enumerate(scores_87) if ch == "R")
    sc_c = dict((ch, sc) for sc, ch in scores_87)["C"]
    sc_r = dict((ch, sc) for sc, ch in scores_87)["R"]
    assert rank_c == 1, scores_87[:5]
    lines.append(
        f"# pair_87_26letter_test_on_027942_f50: 87=C ranks #{rank_c}/26 (logp={sc_c:.4f}) "
        f"vs MGL 87=R rank #{rank_r}/26 (logp={sc_r:.4f}); runner-up {scores_87[1][1]} ({scores_87[1][0]:.4f})"
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    expected = build_controls_tsv()
    out_path = ROOT / "controls.tsv"
    if "--write" in sys.argv:
        out_path.write_text(expected, encoding="utf-8", newline="\n")
        print("Wrote", out_path)
    if "--check" in sys.argv or "--write" not in sys.argv:
        assert out_path.exists(), "controls.tsv missing; run --write first"
        assert out_path.read_text(encoding="utf-8") == expected, "controls.tsv drift"
        print("OK bayonne1937 controls --check (0/1,000 random keys and 0/1,000 shuffled pairs on all 5 tests; 87=C ranks #1/26).")


if __name__ == "__main__":
    main()
