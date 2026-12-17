#!/usr/bin/env python3
"""Self-contained, pure-Python stdlib, CRLF-safe, zero-disk-write-by-default reproducibility harness
for salmen1902 (Catalogue #7177 / HCPortal 1089).

Uses ONLY bundled relative files (transcription_v1.txt, verification/key.tsv, verification/lexicon.txt):
  1. Training-only (L1-L5 of transcription_v1.txt, 24 groups, 170 digits) Family A-D sweep:
     - Family A: 2-digit pair substitution SA (00..99) + 5x5 Polybius (normal & transposed).
     - Family B: 3x10 single-digit compressed column alphabets (direct + keywords) via bigram+lexicon beam.
     - Family C: variable-width 1-2 digit DP segmentation across 25_IJ, 25_UV, 26_AZ (start 1/0,
       direct/reversed, all cyclic shifts, and keywords SALMEN, FRITZ, DORTMUND, KRIEGERDENKMAL).
     - Family D: reversed digits per group + periodic mod-10 Gronsfeld (1902, 51902, 051902, +/-1).
  2. 20 period-matched 1902 Wilhelmine German postcard controls: enciphered across 20 varied Family C
     ground-truth keys and solved blindly by the exact same Family C candidate solver (reporting X/20
     exact ground-truth key recovery and score distribution).
  3. Unbiased re-segmenting Holdout control on raw unsegmented L6-L7, U1-U2 of transcription_v1.txt
     (seed 7177; 999 quick / 9,999 --full), giving every shuffled control key optimal DP segmentation.
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
TRAIN_LINES = {"L1", "L2", "L3", "L4", "L5"}
HOLD_LINES = {"L6", "L7", "U1", "U2"}
SHORT_DE = {"zu", "du", "ia", "ja", "er", "es", "in", "an", "am", "im", "um", "so", "da", "wo", "ob", "ab", "ich", "das", "und", "die", "der", "den", "dem", "ein", "wir", "ihr", "sie", "mir", "dir", "mit", "auf", "aus", "bei", "von", "vor", "zur", "zum", "nur", "nun", "wie", "was", "wer", "war", "bin", "ist", "hat"}

CONTROLS_1902 = [
    "Mein lieber Fritz, ich bin heute Abend um acht Uhr am Hafen und warte auf dich mit vielen Gruessen",
    "Lieber Freund, danke fuer deine Karte aus Dortmund, komme morgen Nachmittag um drei Uhr an die Bruecke",
    "Mein theurer Schatz, gestern war ich lange im Garten und dachte immer an dich, sei herzlich gegruesst",
    "Werther Herr Salmen, bitte senden Sie mir bald Nachricht wegen der Reise nach Bochum am naechsten Sonntag",
    "Lieber Fritz, heute Nachmittag kann ich leider nicht kommen, denn meine Mutter ist krank, bis Donnerstag",
    "Mein lieber Junge, wir fahren am Sonntag frueh mit dem Zuge nach Hagen, hoffentlich ist das Wetter schoen",
    "Herzliche Gruesse aus Dortmund sendet dir deine treue Freundin, ich freue mich sehr auf unser Wiedersehen",
    "Lieber Bruder, dein Brief ist heute frueh angekommen, wir treffen uns um sieben Uhr vor dem Denkmal",
    "Mein bester Freund, vergiss nicht unsere Verabredung am Freitag Abend beim Hafen, ich bringe das Buch mit",
    "Theurer Fritz, ich habe dir gestern geschrieben aber noch keine Antwort erhalten, bitte melde dich bald",
    "Lieber Schatz, es regnet den ganzen Tag in Dortmund, darum bleibe ich heute zu Hause und schreibe dir",
    "Mein lieber Freund, am Dienstag um halb sechs bin ich am Bahnhof, warte bitte dort auf mich, tausend Gruesse",
    "Werther Freund, vielen Dank fuer die schoene Ansichtskarte vom Kriegerdenkmal, wir sehen uns am Montag",
    "Lieber Fritz, ich muss heute lange arbeiten und komme erst spaet nach Hause, gruesse alle herzlich von mir",
    "Mein lieber Schatz, ich kuesse dich tausendmal und wuensche dir eine recht gute Nacht, bis morgen frueh",
    "Lieber Kamerad, die Versammlung findet am Mittwoch um acht Uhr statt, komm bitte puenktlich zum Saale",
    "Mein theurer Fritz, ich war heute beim Markte und habe dich leider nicht gesehen, schreib mir recht bald",
    "Lieber Freund, wir wollen am Sonntag zusammen spazieren gehen wenn die Sonne scheint, viele liebe Gruesse",
    "Mein lieber Junge, sei nicht boese dass ich erst heute antworte, ich hatte diese Woche sehr viel zu thun",
    "Herzlichen Glueckwunsch zum Geburtstage lieber Fritz, bleibe gesund und froehlich, deine treue Anna",
]


def load_groups(line_set: set[str]) -> list[str]:
    groups = []
    text = (HERE / "transcription_v1.txt").read_text(encoding="utf-8").replace("\r\n", "\n")
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith("#") or "\t" not in ln:
            continue
        lid, body = ln.split("\t", 1)
        if lid.strip() not in line_set:
            continue
        for m in re.finditer(r"[0-9\u0308]+", body):
            groups.append(m.group(0).replace("\u0308", ""))
    return groups


def load_lexicon_and_bigrams() -> tuple[set[str], dict[str, float]]:
    text = (HERE / "verification" / "lexicon.txt").read_text(encoding="utf-8").replace("\r\n", "\n")
    lex = {w.strip() for w in text.splitlines() if w.strip()}
    bg_cnt: collections.Counter = collections.Counter()
    uni_cnt: collections.Counter = collections.Counter()
    for w in lex:
        for i in range(len(w) - 1):
            bg_cnt[w[i : i + 2]] += 1
            uni_cnt[w[i]] += 1
    bg_log: dict[str, float] = {}
    for a in "abcdefghijklmnopqrstuvwxyz":
        denom = uni_cnt[a] + 26.0
        for b in "abcdefghijklmnopqrstuvwxyz":
            bg_log[a + b] = math.log((bg_cnt[a + b] + 1.0) / denom)
    return lex, bg_log


def fold_early(s: str) -> str:
    return s.replace("j", "i").replace("v", "u")


def bigram_score(text: str, bg: dict[str, float]) -> float:
    s = fold_early(text)
    if len(s) < 2:
        return -3.2
    tot = sum(bg.get(s[i : i + 2], -4.5) for i in range(len(s) - 1))
    return tot / (len(s) - 1)


def lex_cov(word: str, lex: set[str], min_word: int = 4) -> int:
    w = fold_early(word)
    if w in lex or w in SHORT_DE:
        return len(w)
    n = len(w)
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        best[i] = best[i - 1]
        for j in range(max(0, i - 16), i - min_word + 1):
            if w[j:i] in lex and best[j] + (i - j) > best[i]:
                best[i] = best[j] + (i - j)
    return best[n]


def enumerate_segs(digits: str, valid: set[str], max_paths: int = 2048) -> list[list[str]]:
    n = len(digits)
    out: list[list[str]] = []

    def dfs(i: int, cur: list[str]) -> None:
        if len(out) >= max_paths:
            return
        if i == n:
            out.append(cur[:])
            return
        for L in (2, 1):
            if i + L <= n and digits[i : i + L] in valid:
                cur.append(digits[i : i + L])
                dfs(i + L, cur)
                cur.pop()

    dfs(0, [])
    return out


def keyword_alpha(kw: str, base: str) -> str:
    seen = []
    for c in kw.lower() + base:
        if c in base and c not in seen:
            seen.append(c)
    return "".join(seen)


def build_family_c_candidates() -> list[tuple[str, str, dict[str, str]]]:
    """Return list of (name, codeset_id, key_dict) for Family C sweep."""
    alphabets = {
        "25_IJ": "abcdefghiklmnopqrstuvwxyz",
        "25_UV": "abcdefghijklmnopqrstuwxyz",
        "26_AZ": "abcdefghijklmnopqrstuvwxyz",
    }
    keywords = ["", "salmen", "fritz", "dortmund", "kriegerdenkmal"]
    cands = []
    for aname, base in alphabets.items():
        for kw in keywords:
            a = keyword_alpha(kw, base) if kw else base
            for start in (1, 0):
                cs_id = f"{len(a)}_{start}"
                for rev in (False, True):
                    ar = a[::-1] if rev else a
                    shifts = range(len(a)) if not kw else (0,)
                    for sh in shifts:
                        ash = ar[sh:] + ar[:sh]
                        k = {str(start + i): ch for i, ch in enumerate(ash)}
                        name = f"{aname}_kw={kw or 'none'}_start={start}_rev={rev}_sh={sh}"
                        cands.append((name, cs_id, k))
    return cands


def precompute_group_segs(groups: list[str]) -> dict[str, list[list[list[str]]]]:
    code_sets = {
        "25_1": {str(i) for i in range(1, 26)},
        "25_0": {str(i) for i in range(0, 25)},
        "26_1": {str(i) for i in range(1, 27)},
        "26_0": {str(i) for i in range(0, 26)},
    }
    cache: dict[str, list[list[list[str]]]] = {}
    for cid, valid in code_sets.items():
        cache[cid] = [enumerate_segs(g[:16], valid) for g in groups]
    return cache


def score_varwidth_precomp(
    group_segs: list[list[list[str]]], key: dict[str, str], lex: set[str], bg: dict[str, float]
) -> tuple[float, float]:
    """Return (combined_score, lex_coverage_ratio)."""
    tot_cov = tot_len = 0
    dec_words = []
    for cands in group_segs:
        if not cands:
            return -10.0, 0.0
        best_s = -1e9
        best_w = ""
        best_cov = 0
        for toks in cands:
            w = "".join(key[t] for t in toks)
            cov = lex_cov(w, lex, 4)
            s = (cov / max(1, len(w))) * 2.5 + bigram_score(w, bg)
            if s > best_s:
                best_s, best_w, best_cov = s, w, cov
        dec_words.append(best_w)
        tot_cov += best_cov
        tot_len += len(best_w)
    cov_ratio = tot_cov / max(1, tot_len)
    comb = cov_ratio * 2.5 + bigram_score("".join(dec_words), bg)
    return comb, cov_ratio


def run_family_a(groups: list[str], lex: set[str], bg: dict[str, float]) -> dict:
    # A1: 2-digit pair substitution SA (even-padded)
    pairs = []
    for g in groups:
        d = ("0" + g) if len(g) % 2 == 1 else g
        pairs.extend(d[i : i + 2] for i in range(0, len(d), 2))
    types = sorted(set(pairs))
    freq_order = [t for t, _ in collections.Counter(pairs).most_common()]
    de_freq = list("enisratdhulcgmobwfkzpvjyxq")
    rng = random.Random(7177)
    best_sa = -1e9
    for r in range(3):
        if r == 0:
            k = {t: de_freq[i % 26] for i, t in enumerate(freq_order)}
        else:
            vals = [de_freq[i % 26] for i in range(len(types))]
            rng.shuffle(vals)
            k = dict(zip(types, vals))
        cur = bigram_score("".join(k[p] for p in pairs), bg)
        for _ in range(300):
            a, b = rng.sample(types, 2)
            k[a], k[b] = k[b], k[a]
            sc = bigram_score("".join(k[p] for p in pairs), bg)
            if sc >= cur:
                cur = sc
                if sc > best_sa:
                    best_sa = sc
            else:
                k[a], k[b] = k[b], k[a]
    # A2: 5x5 Polybius (digits 1..5 and 0..4, normal & transposed)
    alpha25 = "abcdefghiklmnopqrstuvwxyz"
    best_poly = -1e9
    for start in (1, 0):
        for trans in (False, True):
            grid = {}
            for idx, ch in enumerate(alpha25):
                r, c = divmod(idx, 5)
                code = f"{(c if trans else r) + start}{(r if trans else c) + start}"
                grid[code] = ch
            dec = "".join(grid.get(p, "") for p in pairs)
            if len(dec) >= 10:
                sc = bigram_score(dec, bg)
                if sc > best_poly:
                    best_poly = sc
    return {
        "2digit_sa_bigram": round(best_sa, 4),
        "polybius_5x5_bigram": round(best_poly, 4) if best_poly > -1e8 else None,
        "distinct_pairs": len(types),
    }


def run_family_b(groups: list[str], lex: set[str], bg: dict[str, float]) -> dict:
    base = "abcdefghijklmnopqrstuvwxyz"
    best = {"combined": -1e9, "lex_ratio": 0.0, "name": ""}
    for kw in ("", "salmen", "fritz", "dortmund", "kriegerdenkmal"):
        a = keyword_alpha(kw, base) if kw else base
        buckets = {str(d): [a[i] for i in range(d, len(a), 10)] for d in range(10)}
        tot_cov = tot_len = 0
        words = []
        for g in groups:
            beams = [(0.0, "")]
            for ch in g:
                nb = []
                for sc, s in beams[:6]:
                    for c in buckets[ch]:
                        ns = s + c
                        step = bg.get(fold_early(ns[-2:]), -4.5) if len(ns) >= 2 else -2.8
                        nb.append((sc + step, ns))
                nb.sort(key=lambda x: x[0], reverse=True)
                beams = nb[:6]
            w = beams[0][1] if beams else ""
            words.append(w)
            tot_cov += lex_cov(w, lex, 4)
            tot_len += len(w)
        cov_r = tot_cov / max(1, tot_len)
        comb = cov_r * 2.5 + bigram_score("".join(words), bg)
        if comb > best["combined"]:
            best = {"combined": round(comb, 4), "lex_ratio": round(cov_r, 4), "name": f"3x10_kw={kw or 'none'}"}
    return best


def run_family_c(groups: list[str], cands: list[tuple[str, str, dict[str, str]]], lex: set[str], bg: dict[str, float]) -> dict:
    cache = precompute_group_segs(groups)
    best = {"combined": -1e9, "lex_ratio": 0.0, "name": ""}
    for name, cid, key in cands:
        comb, cov_r = score_varwidth_precomp(cache[cid], key, lex, bg)
        if comb > best["combined"]:
            best = {"combined": round(comb, 4), "lex_ratio": round(cov_r, 4), "name": name}
    return best


def run_family_d(groups: list[str], cands: list[tuple[str, str, dict[str, str]]], lex: set[str], bg: dict[str, float]) -> dict:
    # D1: reversed digits per group across Family C
    rev_groups = [g[::-1] for g in groups]
    rev_res = run_family_c(rev_groups, cands, lex, bg)
    # D2: periodic mod-10 Gronsfeld offsets (1902, 51902, 051902, +/-1) composed with 25_IJ & 26_AZ
    base_keys = [c for c in cands if c[0] in ("25_IJ_kw=none_start=1_rev=False_sh=0", "26_AZ_kw=none_start=1_rev=False_sh=0")]
    best_gron = {"combined": -1e9, "lex_ratio": 0.0, "name": ""}
    for gkey in ("1902", "51902", "051902"):
        for sign in (-1, 1):
            shifted = []
            idx = 0
            for g in groups:
                s = "".join(str((int(ch) + sign * int(gkey[(idx + j) % len(gkey)])) % 10) for j, ch in enumerate(g))
                idx += len(g)
                shifted.append(s)
            cache = precompute_group_segs(shifted)
            for name, cid, key in base_keys:
                comb, cov_r = score_varwidth_precomp(cache[cid], key, lex, bg)
                if comb > best_gron["combined"]:
                    best_gron = {"combined": round(comb, 4), "lex_ratio": round(cov_r, 4), "name": f"gronsfeld_{gkey}_{sign:+d}+{name}"}
    return {"reversed_digits": rev_res, "gronsfeld": best_gron}


def encode_with_key(text: str, key: dict[str, str], merge_pair: tuple[str, str] | None = None) -> list[str]:
    inv = {v: k for k, v in key.items()}
    if merge_pair:
        inv[merge_pair[1]] = inv[merge_pair[0]]
    out = []
    for w in re.findall(r"[a-z]+", text.lower()):
        out.append("".join(inv[c] for c in w if c in inv))
    return out[:24]


def run_20_blind_controls(cands: list[tuple[str, str, dict[str, str]]], lex: set[str], bg: dict[str, float]) -> dict:
    """Encipher 20 period-matched 1902 controls under 20 varied Family C keys and recover blindly."""
    by_name = {n: k for n, _, k in cands}
    gt_names = [
        "25_IJ_kw=none_start=1_rev=False_sh=0",
        "25_IJ_kw=none_start=1_rev=True_sh=0",
        "25_IJ_kw=none_start=1_rev=False_sh=3",
        "25_IJ_kw=none_start=1_rev=False_sh=7",
        "25_IJ_kw=none_start=0_rev=False_sh=0",
        "25_IJ_kw=salmen_start=1_rev=False_sh=0",
        "25_IJ_kw=fritz_start=1_rev=False_sh=0",
        "25_IJ_kw=dortmund_start=1_rev=False_sh=0",
        "25_IJ_kw=kriegerdenkmal_start=1_rev=False_sh=0",
        "25_UV_kw=none_start=1_rev=False_sh=0",
        "25_UV_kw=none_start=1_rev=True_sh=0",
        "25_UV_kw=none_start=1_rev=False_sh=5",
        "25_UV_kw=salmen_start=1_rev=False_sh=0",
        "25_UV_kw=fritz_start=1_rev=False_sh=0",
        "26_AZ_kw=none_start=1_rev=False_sh=0",
        "26_AZ_kw=none_start=1_rev=True_sh=0",
        "26_AZ_kw=none_start=1_rev=False_sh=4",
        "26_AZ_kw=none_start=0_rev=False_sh=0",
        "26_AZ_kw=salmen_start=1_rev=False_sh=0",
        "26_AZ_kw=dortmund_start=1_rev=False_sh=0",
    ]
    exact = 0
    scores = []
    for txt, gt in zip(CONTROLS_1902, gt_names):
        mp = ("i", "j") if gt.startswith("25_IJ") else (("u", "v") if gt.startswith("25_UV") else None)
        cg = encode_with_key(txt, by_name[gt], mp)
        res = run_family_c(cg, cands, lex, bg)
        if res["name"] == gt:
            exact += 1
        scores.append(res["lex_ratio"])
    return {
        "n": len(CONTROLS_1902),
        "exact_key_recovery": exact,
        "lex_mean": round(statistics.mean(scores), 4),
        "lex_sd": round(statistics.pstdev(scores), 4),
        "lex_min": round(min(scores), 4),
        "lex_max": round(max(scores), 4),
    }


def run_resegmenting_holdout(n_ctrl: int, seed: int, lex: set[str]) -> dict:
    # Load frozen verification/key.tsv
    key = {}
    for ln in (HERE / "verification" / "key.tsv").read_text(encoding="utf-8").replace("\r\n", "\n").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            c, v = ln.split("\t", 1)
            key[c.strip()] = v.strip()
    raw_groups = load_groups(HOLD_LINES)
    valid = set(key.keys())
    all_cands = [enumerate_segs(g, valid, max_paths=4096) for g in raw_groups]
    used_codes = sorted({c for cands in all_cands for toks in cands for c in toks})

    def lex_cov_min4(word: str) -> int:
        n = len(word)
        best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i - 1]
            for j in range(max(0, i - 16), i - 3):
                if word[j:i] in lex and best[j] + (i - j) > best[i]:
                    best[i] = best[j] + (i - j)
        return best[n]

    def score_k(k: dict[str, str]) -> float:
        tc = tl = 0
        for cands in all_cands:
            br, bp = -1.0, (0, 1)
            for toks in cands:
                w = "".join(k[t] for t in toks)
                c = lex_cov_min4(w)
                r = c / max(1, len(w))
                if r > br or (r == br and c > bp[0]):
                    br, bp = r, (c, len(w))
            tc += bp[0]
            tl += bp[1]
        return tc / max(1, tl)

    real = score_k(key)
    rng = random.Random(seed)
    vals = [key[c] for c in used_codes]
    ctrls = []
    for _ in range(n_ctrl):
        shuf = vals[:]
        rng.shuffle(shuf)
        k2 = dict(key)
        k2.update(zip(used_codes, shuf))
        ctrls.append(score_k(k2))
    ctrls.sort()
    mean_c = statistics.mean(ctrls)
    sd_c = statistics.pstdev(ctrls)
    ge = sum(1 for c in ctrls if c >= real)
    return {
        "n_groups": len(raw_groups),
        "controls": n_ctrl,
        "seed": seed,
        "real_score": round(real, 4),
        "control_best": round(ctrls[-1], 4),
        "control_p95": round(ctrls[int(0.95 * (n_ctrl - 1))], 4),
        "control_mean": round(mean_c, 4),
        "control_sd": round(sd_c, 4),
        "at_or_above_real": ge,
        "p_empirical": round((1 + ge) / (n_ctrl + 1), 4),
        "z": round((real - mean_c) / sd_c, 2) if sd_c > 0 else 99.0,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Reproduce salmen1902 Family A-D sweep, 20 blind controls, and unbiased re-segmenting Holdout test.")
    ap.add_argument("--full", action="store_true", help="Run full 9,999 unbiased re-segmenting holdout controls.")
    ap.add_argument("--out-json", type=str, default=None, help="Optional path to write JSON summary (zero disk writes by default).")
    args = ap.parse_args()

    lex, bg = load_lexicon_and_bigrams()
    tr_groups = load_groups(TRAIN_LINES)
    all_tr_digits = "".join(tr_groups)
    c1 = collections.Counter(all_tr_digits)
    n1 = len(all_tr_digits)
    ic1 = sum(v * (v - 1) for v in c1.values()) / (n1 * (n1 - 1))

    cands_c = build_family_c_candidates()
    res_a = run_family_a(tr_groups, lex, bg)
    res_b = run_family_b(tr_groups, lex, bg)
    res_c = run_family_c(tr_groups, cands_c, lex, bg)
    res_d = run_family_d(tr_groups, cands_c, lex, bg)
    res_ctrl20 = run_20_blind_controls(cands_c, lex, bg)
    res_hold = run_resegmenting_holdout(9999 if args.full else 999, 7177, lex)

    out = {
        "mode": "full" if args.full else "quick",
        "training_diagnostics": {
            "groups": len(tr_groups),
            "digits": n1,
            "even_groups": sum(1 for g in tr_groups if len(g) % 2 == 0),
            "odd_groups": sum(1 for g in tr_groups if len(g) % 2 == 1),
            "ic1": round(ic1, 4),
        },
        "training_family_sweep": {
            "family_c_candidates_tested": len(cands_c),
            "family_a": res_a,
            "family_b": res_b,
            "family_c": res_c,
            "family_d": res_d,
        },
        "blind_controls_20": res_ctrl20,
        "unbiased_resegmenting_holdout": res_hold,
    }
    txt = json.dumps(out, indent=2) + "\n"
    print(txt, end="")
    if args.out_json:
        p = pathlib.Path(args.out_json)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
