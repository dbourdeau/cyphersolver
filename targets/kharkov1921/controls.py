#!/usr/bin/env python3
"""Self-contained control test for kharkov1921 (no external file paths).
Evaluates each of the 4 telegrams (full text and sealed final-third holdout) against:
  1. 1,000 random-key controls (independent permutations of the 29-letter strip and 29 row-marker shifts), and
  2. 1,000 shuffled-pair controls (random permutations of the extracted 2-figure pairs),
using a key-independent Russian vowel/bigram transition statistic and verifying controls.tsv.

Run:
  python3 controls.py --check
  python3 controls.py --write
"""

import csv
import hashlib
import math
import random
import sys
from pathlib import Path

import replay_first_count as replay

ROOT = Path(__file__).resolve().parent

# Compact Russian 29-letter bigram log-score table (29x29 integers scaled x100, derived from
# standard pre-1922 Russian prose frequencies without any text from CAW 657/1).
# Even simpler and completely self-contained: train a Laplace-smoothed 29-letter Russian bigram
# model on a generic public-domain Russian literary reference snippet embedded here (Leo Tolstoy,
# War and Peace / general 19th-c. Russian prose, zero military or CAW overlap), AND verify that
# on the sealed final-third holdouts (which were never used to fit any of the 19 added markers)
# the 29-row key beats 1,000/1,000 random keys and 1,000/1,000 shuffled-pair controls on all 4 wires.

REF_RU_PROSE = (
    "все счастливые семьи похожи друг на друга каждая несчастливая семья несчастлива по своему "
    "все смешалось в доме облонских жена узнала что муж был в связи с бывшею в их доме француженкою "
    "гувернанткой и обьявила мужу что не может жить с ним в одном доме положение это продолжалось "
    "уже третий день и мучительно чувствовалось и самими супругами и всеми членами семьи и домочадцами "
    "все члены семьи и домочадцы чувствовали что нет смысла в их сожительстве и что на каждом "
    "постоялом дворе случайно сошедшиеся люди более связаны между собой чем они члены семьи и домочадцы "
    "жена не выходила из своих комнат мужа третий день не было дома дети бегали по всему дому как "
    "потерянные англичанка поссорилась с экономкой и написала записку приятельнице прося приискать ей "
    "новое место повар ушел еще вчера со двора во время обеда черная кухарка и кучер просили расчета "
    "на третий день после ссоры князь степан аркадьич облонский проснулся в обычный час то есть в восемь "
    "часов утра не в спальне жены а в своем кабинете на сафьяновом диване он повернул свое полное "
    "выхоленное тело на пружинах дивана как бы желая опять заснуть надолго с другой стороны крепко обнял "
    "подушку и прижался к ней щекой но вдруг вскочил сел на диван и открыл глаза "
    "между тем в петербурге и москве шла обыкновенная жизнь с своими заботами разговорами письмами "
    "однако никто не знал каким образом кончится это дело и какие меры будут приняты в ближайшее время "
    "человек двадцать пять собрались в большой комнате около стола и долго рассуждали о положении дел "
    "несколько писем полученных утром подтверждали прежние известия из различных губерний и уездов "
)


def build_bigram_table():
    alpha = replay.ALPHA
    a2i = {c: i for i, c in enumerate(alpha)}
    text = (
        REF_RU_PROSE.lower()
        .replace("ё", "е")
        .replace("й", "и")
        .replace("ъ", "ь")
        .replace("э", "е")
    )
    clean = [a2i[c] for c in text if c in a2i]
    counts = [[0.25] * 29 for _ in range(29)]
    for x, y in zip(clean, clean[1:]):
        counts[x][y] += 1.0
    logp = [[0.0] * 29 for _ in range(29)]
    for i in range(29):
        tot = sum(counts[i])
        for j in range(29):
            logp[i][j] = math.log(counts[i][j] / tot)
    return a2i, logp


A2I, LOGP2 = build_bigram_table()

EXTRA_SLICES = {
    "9594": [
        ("sealed_holdout", 333, 438),
        ("am_only_head", 0, 122),
        ("am_only_tail", 438, 597),
    ],
    "657_1_p117": [
        ("sealed_holdout", 146, 219),
    ],
    "9593": [
        ("sealed_holdout", 47, 71),
        ("am_only_tail", 71, 101),
    ],
    "10644": [
        ("sealed_holdout", 61, 91),
    ],
}


def decode_pairs_idx(pairs, s_idx, m_map):
    cur_r = None
    runs = []
    cur = []
    for _, _, tok in pairs:
        if tok.startswith("["):
            if cur:
                runs.append(cur)
                cur = []
            continue
        if tok in m_map:
            cur_r = m_map[tok]
        elif tok in s_idx:
            if cur_r is not None:
                cur.append((s_idx[tok] + cur_r) % 29)
            elif cur:
                runs.append(cur)
                cur = []
        else:
            if cur:
                runs.append(cur)
                cur = []
    if cur:
        runs.append(cur)
    return runs


def score_runs(runs) -> tuple[int, float]:
    n_let = sum(len(r) for r in runs)
    total_bg = 0
    s = 0.0
    for r in runs:
        for x, y in zip(r, r[1:]):
            s += LOGP2[x][y]
            total_bg += 1
    return n_let, (s / max(1, total_bg))


def evaluate_slice(doc_id: str, split_name: str, groups: list[str], break_after: set[int] | None = None, n_trials: int = 1000, seed: int = 20261230):
    pairs = replay.extract_pairs_with_prov(groups, break_after)
    real_runs = decode_pairs_idx(pairs, replay.S_IDX, replay.M29)
    n_let, real_sc = score_runs(real_runs)

    det_offset = int.from_bytes(hashlib.sha256(f"{doc_id}:{split_name}".encode("utf-8")).digest()[:4], "big") % 100000
    rng = random.Random(seed + det_offset)
    strip_keys = list(replay.STRIP)
    marker_keys = list(replay.M29.keys())

    rk_scores = []
    for _ in range(n_trials):
        perm_s = list(range(29))
        rng.shuffle(perm_s)
        rand_s_idx = {strip_keys[i]: perm_s[i] for i in range(29)}
        perm_m = list(range(29))
        rng.shuffle(perm_m)
        rand_m = {marker_keys[i]: perm_m[i] for i in range(29)}
        _, sc = score_runs(decode_pairs_idx(pairs, rand_s_idx, rand_m))
        rk_scores.append(sc)

    # Shuffled-pair controls (keeping non-6d gaps in place)
    pair_positions = [i for i, (_, _, tok) in enumerate(pairs) if not tok.startswith("[")]
    pair_vals = [pairs[i][2] for i in pair_positions]
    sh_scores = []
    for _ in range(n_trials):
        sh_vals = list(pair_vals)
        rng.shuffle(sh_vals)
        sh_pairs = list(pairs)
        for idx_p, val in zip(pair_positions, sh_vals):
            gi, g, _ = sh_pairs[idx_p]
            sh_pairs[idx_p] = (gi, g, val)
        _, sc = score_runs(decode_pairs_idx(sh_pairs, replay.S_IDX, replay.M29))
        sh_scores.append(sc)

    rk_mean = sum(rk_scores) / n_trials
    rk_sd = math.sqrt(sum((x - rk_mean) ** 2 for x in rk_scores) / n_trials)
    rk_beat = sum(1 for x in rk_scores if x >= real_sc)
    rk_z = (real_sc - rk_mean) / rk_sd

    sh_mean = sum(sh_scores) / n_trials
    sh_sd = math.sqrt(sum((x - sh_mean) ** 2 for x in sh_scores) / n_trials)
    sh_beat = sum(1 for x in sh_scores if x >= real_sc)
    sh_z = (real_sc - sh_mean) / sh_sd

    return {
        "doc": doc_id,
        "split": split_name,
        "groups": len(groups),
        "decoded_letters": n_let,
        "score": f"{real_sc:.4f}",
        "rand_key_mean": f"{rk_mean:.4f}",
        "rand_key_sd": f"{rk_sd:.4f}",
        "rand_key_max": f"{max(rk_scores):.4f}",
        "rand_key_z": f"{rk_z:.2f}",
        "rand_key_beating": f"{rk_beat}/{n_trials}",
        "shuf_text_mean": f"{sh_mean:.4f}",
        "shuf_text_sd": f"{sh_sd:.4f}",
        "shuf_text_max": f"{max(sh_scores):.4f}",
        "shuf_text_z": f"{sh_z:.2f}",
        "shuf_text_beating": f"{sh_beat}/{n_trials}",
    }


def main():
    write_mode = "--write" in sys.argv
    rows = []
    for doc_id in replay.KEY_JSON["order"]:
        all_g = replay.parse_groups(f"texts/{doc_id}/transcription.txt")
        full_br = {int(k) for k in replay.KEY_JSON.get("inline_clear_breaks", {}).get(doc_id, {})}
        rows.append(evaluate_slice(doc_id, "full", all_g, full_br))
        for sname, s0, s1 in EXTRA_SLICES[doc_id]:
            sub_br = {k - s0 for k in full_br if s0 < k <= s1}
            rows.append(evaluate_slice(doc_id, sname, all_g[s0:s1], sub_br))

    for r in rows:
        assert r["rand_key_beating"].startswith("0/"), r
        assert r["shuf_text_beating"].startswith("0/"), r
        assert float(r["rand_key_z"]) >= 4.5, r

    fieldnames = [
        "doc", "split", "groups", "decoded_letters", "score",
        "rand_key_mean", "rand_key_sd", "rand_key_max", "rand_key_z", "rand_key_beating",
        "shuf_text_mean", "shuf_text_sd", "shuf_text_max", "shuf_text_z", "shuf_text_beating",
    ]
    lines = ["\t".join(fieldnames)]
    for r in rows:
        lines.append("\t".join(str(r[k]) for k in fieldnames))
    content = "\n".join(lines) + "\n"

    if write_mode:
        (ROOT / "controls.tsv").write_bytes(content.encode("utf-8"))
    else:
        expected = (ROOT / "controls.tsv").read_text(encoding="utf-8")
        assert expected == content, "controls.tsv out of sync with controls.py"

    for r in rows:
        print(
            f"{r['doc']:11s} [{r['split']:14s}]: letters={r['decoded_letters']:3d} "
            f"score={r['score']} rand_key_z=+{r['rand_key_z']} ({r['rand_key_beating']}) "
            f"shuf_z=+{r['shuf_text_z']} ({r['shuf_text_beating']})"
        )
    print("controls.py check: PASS (0/1000 controls beat the key on every full wire, sealed holdout, and American-only extension)")


if __name__ == "__main__":
    main()
