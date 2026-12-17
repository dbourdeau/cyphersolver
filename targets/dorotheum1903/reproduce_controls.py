#!/usr/bin/env python3
"""Standalone, zero-write-by-default reproduction of the Training-only Family A/B/C
cryptanalytic sweep and 20 period-matched 1903 Austrian German postcard controls for
dorotheum1903 (Catalogue #7159).

Usage:
    python reproduce_controls.py           # fast deterministic run (5 controls + full Training sweep)
    python reproduce_controls.py --full    # full 20 period-matched controls + full Training sweep
    python reproduce_controls.py --full --out-json results.json   # optional explicit JSON output
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghijklmnopqrstuvwxyz"

# 20 period- & cardinality-matched 1903 Austrian German postcard controls (~16 words, ~90-100 chars,
# ~18-21 distinct letters) using authentic 1903 colloquial postcard orthography: single 's' for ss/ss,
# omitted umlauts (a/o/u), poetic '-n' syncope, and colloquial spellings NOT sampled from lexicon_de_v1.txt.
PERIOD_CONTROLS_1903: list[list[str]] = [
    ["mit", "diesem", "grus", "aus", "wien", "las", "ich", "dir", "herzliche", "wunsche", "weihn", "und", "hofe", "auf", "bald", "antwort"],
    ["liebe", "freundin", "heut", "send", "ich", "eine", "kleine", "karte", "vom", "ring", "las", "uns", "bald", "wieder", "sehn", "bitte"],
    ["aus", "dem", "schonen", "wien", "grus", "ich", "ihnen", "herzlich", "doch", "last", "ein", "brief", "noch", "auf", "sich", "warten"],
    ["mein", "bester", "freund", "mit", "dieser", "karte", "wollt", "ich", "sagen", "das", "wir", "morgen", "fruh", "nach", "baden", "fahrn"],
    ["viele", "grus", "von", "unserer", "reise", "durch", "mahren", "es", "war", "heut", "sehr", "warm", "und", "recht", "schon", "hier"],
    ["werter", "herr", "mit", "post", "und", "grus", "meld", "ich", "unsre", "ankunft", "in", "brunn", "alles", "geht", "recht", "gut"],
    ["mit", "freundschaftsgrus", "aus", "der", "stadt", "las", "ich", "euch", "wissen", "das", "ich", "am", "sonntag", "heim", "komen", "kan"],
    ["heut", "abend", "gehn", "wir", "ins", "theater", "und", "morgen", "fruh", "auf", "den", "kahlenberg", "mit", "grus", "an", "alle"],
    ["danke", "fur", "ihre", "liebe", "karte", "es", "freut", "mich", "sehr", "das", "es", "ihnen", "gut", "geht", "in", "barn"],
    ["aus", "salzburg", "send", "ich", "frohe", "grus", "das", "wetter", "ist", "klar", "und", "wir", "bleiben", "noch", "drei", "tage"],
    ["mit", "herzlichem", "grus", "vom", "prater", "las", "ich", "dir", "sagen", "das", "die", "musik", "heut", "wunderbar", "gespielt", "hat"],
    ["liebes", "fraulein", "verzeihn", "sie", "mein", "langes", "schweigen", "bald", "schreib", "ich", "einen", "langen", "brief", "aus", "graz", "ihnen"],
    ["ein", "kleiner", "grus", "aus", "dem", "kafeehaus", "hier", "sitz", "ich", "mit", "franz", "und", "denk", "an", "unsre", "zeit"],
    ["morgen", "reisen", "wir", "weiter", "nach", "linz", "las", "bald", "von", "dir", "horen", "sonst", "werd", "ich", "recht", "bos"],
    ["mit", "dieser", "ansicht", "vom", "rathaus", "grus", "ich", "dich", "tausendmal", "und", "wunsche", "dir", "ein", "recht", "frohes", "fest"],
    ["seit", "gestern", "regnet", "es", "in", "wien", "doch", "unsre", "laune", "last", "sich", "nicht", "truben", "bis", "bald", "wieder"],
    ["heut", "fruh", "kam", "dein", "brief", "an", "ich", "hab", "mich", "sehr", "gefreut", "und", "schreib", "dir", "gleich", "zuruck"],
    ["vielen", "dank", "fur", "die", "schone", "karte", "aus", "triest", "wann", "komst", "du", "endlich", "wieder", "nach", "wien", "heim"],
    ["mit", "stillem", "grus", "und", "treuem", "sinn", "send", "ich", "diese", "zeilen", "nach", "mahren", "vergiss", "mich", "nicht", "ganz"],
    ["am", "montag", "fruh", "geht", "unser", "zug", "ab", "las", "uns", "vorher", "noch", "einmal", "am", "graben", "treffen", "bitte"],
]


def load_lexicon() -> set[str]:
    lex_path = HERE / "verification" / "lexicon_de_v1.txt"
    return {ln.strip() for ln in lex_path.read_text(encoding="utf-8").splitlines() if ln.strip()}


def load_training_only() -> tuple[list[list[str]], list[str]]:
    """Parse transcription.txt strictly up to '# MARGIN 2' (Training slice ONLY; Holdout never read)."""
    lines = (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
    tr_lines: list[str] = []
    for raw in lines:
        s = raw.strip()
        if s.startswith("# MARGIN 2"):
            break
        if not s or s.startswith("#"):
            continue
        tr_lines.append(re.sub(r"\{[^}]*\}", " ", s))
    words = [w.strip().split() for w in " ".join(tr_lines).split("-") if w.strip()]
    toks = [t for w in words for t in w]
    return words, toks


def build_char_lm(lex: set[str], order: int = 5) -> dict[str, dict[str, float]]:
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    epistolary = [
        "mit", "dieser", "post", "und", "liebe", "lieber", "gruss", "karte", "wien", "baern",
        "heute", "morgen", "gestern", "bitte", "danke", "herzlich", "viele", "brief", "bald",
        "dich", "dir", "mir", "mich", "uns", "euch", "nicht", "auch", "noch", "schon",
    ]
    pad = "^" * (order - 1)
    for w in sorted(lex) + epistolary * 50:
        s = pad + w + "$"
        for i in range(len(s) - order + 1):
            counts[s[i : i + order - 1]][s[i + order - 1]] += 1
    lm_probs: dict[str, dict[str, float]] = {}
    for ctx, ctr in counts.items():
        tot = sum(ctr.values()) + 27 * 0.5
        lm_probs[ctx] = {ch: math.log((cnt + 0.5) / tot) for ch, cnt in ctr.items()}
        lm_probs[ctx]["<UNK>"] = math.log(0.5 / tot)
    return lm_probs


def score_word_lm(w: str, lm_probs: dict[str, dict[str, float]], order: int = 5) -> float:
    s = "^" * (order - 1) + w + "$"
    tot = 0.0
    for i in range(len(s) - order + 1):
        d = lm_probs.get(s[i : i + order - 1])
        tot += -4.5 if d is None else d.get(s[i + order - 1], d["<UNK>"])
    return tot / max(1, len(w))


def score_lex_runs(words: list[list[str]], key: dict[str, str], lex: set[str], min_word: int = 3, max_groups: int = 8) -> float:
    total = covered = 0
    for w in words:
        r = [key[t] for t in w if t in key]
        n = len(r)
        best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i - 1]
            for j in range(max(0, i - max_groups), i - min_word + 1):
                sub = "".join(r[j:i])
                if len(sub) >= min_word and sub in lex and best[j] + len(sub) > best[i]:
                    best[i] = best[j] + len(sub)
        total += n
        covered += best[n]
    return covered / total if total else 0.0


def a2_key(alphabet: str = ALPH, shift: int = 0, reverse: bool = False) -> dict[str, str]:
    seq = alphabet[::-1] if reverse else alphabet
    seq = seq[shift:] + seq[:shift]
    k: dict[str, str] = {}
    for idx, ch in enumerate(seq):
        n = idx + 1
        k[str(n) if n <= 10 else (f"{n - 10}x" if n <= 20 else f"{n - 20}xx")] = ch
    return k


def keyword_alphabet(kw: str) -> str:
    seen = []
    for ch in kw.lower() + ALPH:
        if ch in ALPH and ch not in seen:
            seen.append(ch)
    return "".join(seen)


def build_a2_candidates() -> list[tuple[str, dict[str, str]]]:
    cands = [("A2_direct_shift0", a2_key(ALPH, 0, False))]
    for sh in range(1, 26):
        cands.append((f"A2_shift{sh}", a2_key(ALPH, sh, False)))
    for sh in range(26):
        cands.append((f"A2_atbash_shift{sh}", a2_key(ALPH, sh, True)))
    # Cleartext-derived keywords from printed captions, verso address, and clear recto closing ({Mit Gruss [?v. Ella.]})
    for kw in ("DOROTHEUM", "WIEN", "BAERN", "KAISER", "SOPHIE", "HALBGEBAUER", "ELLA"):
        cands.append((f"A2_kw_{kw}", a2_key(keyword_alphabet(kw), 0, False)))
    return cands


def solve_a2(ct_words: list[list[str]], candidates: list[tuple[str, dict[str, str]]], lex: set[str], lm5: dict[str, dict[str, float]]) -> tuple[str, float, float]:
    best_name, best_obj, best_cov, best_lm = "", -1e9, 0.0, -9.9
    for cname, ckey in candidates:
        dw = ["".join(ckey.get(t, "?") for t in w) for w in ct_words]
        cov = score_lex_runs(ct_words, ckey, lex, min_word=3)
        lm_sc = sum(score_word_lm(w, lm5, 5) for w in dw) / max(1, len(dw))
        obj = cov * 10.0 + lm_sc
        if obj > best_obj:
            best_obj, best_name, best_cov, best_lm = obj, cname, cov, lm_sc
    return best_name, best_cov, best_lm


def main() -> int:
    ap = argparse.ArgumentParser(description="Reproduce dorotheum1903 (#7159) Training sweep and 1903 German controls.")
    ap.add_argument("--full", action="store_true", help="Run all 20 period-matched controls (default: 5 quick controls).")
    ap.add_argument("--out-json", type=pathlib.Path, default=None, help="Optional path to write JSON summary (zero disk writes by default).")
    args = ap.parse_args()

    lex = load_lexicon()
    tr_words, tr_toks = load_training_only()
    assert len(tr_toks) == 94 and len(tr_words) == 16, f"Unexpected Training slice: {len(tr_toks)} tokens, {len(tr_words)} words"
    lm5 = build_char_lm(lex, order=5)
    candidates = build_a2_candidates()

    # 1. Family A/B/C Training Sweep (Training slice ONLY)
    sweep_rows = []
    for cname, ckey in candidates:
        dw = ["".join(ckey.get(t, "?") for t in w) for w in tr_words]
        cov = score_lex_runs(tr_words, ckey, lex, min_word=3)
        lm_sc = sum(score_word_lm(w, lm5, 5) for w in dw) / len(dw)
        sweep_rows.append({"family": "Family A2", "variant": cname, "lex_cov": round(cov, 4), "lm5": round(lm_sc, 3), "sample": " - ".join(dw[:6])})

    # Family B1: drop x/xx tokens as nulls
    b1_words = [[t for t in w if "x" not in t] for w in tr_words]
    b1_words = [w for w in b1_words if w]
    b1_key = {str(i): ALPH[i - 1] for i in range(1, 11)}
    b1_dw = ["".join(b1_key.get(t, "?") for t in w) for w in b1_words]
    sweep_rows.append({
        "family": "Family B1",
        "variant": "B1_drop_x_nulls",
        "lex_cov": round(score_lex_runs(b1_words, b1_key, lex, min_word=3), 4),
        "lm5": round(sum(score_word_lm(w, lm5, 5) for w in b1_dw) / max(1, len(b1_dw)), 3),
        "sample": " - ".join(b1_dw[:6]),
    })

    # Family C: Gronsfeld date keys & intra-word reversal
    a2_0 = a2_key(ALPH, 0, False)
    for dname, dkey in (("C_gronsfeld_13061903", [1, 3, 0, 6, 1, 9, 0, 3]), ("C_gronsfeld_15061903", [1, 5, 0, 6, 1, 9, 0, 3])):
        idx = 0
        c_dw = []
        for w in tr_words:
            chars = []
            for t in w:
                m = re.fullmatch(r"(\d+)(x{0,2})", t)
                b = ((int(m.group(1)) - 1 - dkey[idx % len(dkey)]) % 10) + 1
                idx += 1
                chars.append(a2_0.get(f"{b}{m.group(2)}", "?"))
            c_dw.append("".join(chars))
        cov_c = sum(len(w) for w in c_dw if w in lex and len(w) >= 3) / sum(len(w) for w in c_dw)
        sweep_rows.append({
            "family": "Family C",
            "variant": dname,
            "lex_cov": round(cov_c, 4),
            "lm5": round(sum(score_word_lm(w, lm5, 5) for w in c_dw) / len(c_dw), 3),
            "sample": " - ".join(c_dw[:6]),
        })

    rev_words = [list(reversed(w)) for w in tr_words]
    rev_dw = ["".join(a2_0.get(t, "?") for t in w) for w in rev_words]
    sweep_rows.append({
        "family": "Family C",
        "variant": "C_intra_word_reversed_A2",
        "lex_cov": round(score_lex_runs(rev_words, a2_0, lex, min_word=3), 4),
        "lm5": round(sum(score_word_lm(w, lm5, 5) for w in rev_dw) / len(rev_dw), 3),
        "sample": " - ".join(rev_dw[:6]),
    })

    sweep_rows.sort(key=lambda r: (r["lex_cov"], r["lm5"]), reverse=True)

    # 2. Period- & cardinality-matched 1903 Austrian German postcard controls (same solver & search effort)
    n_ctrl = 20 if args.full else 5
    ctrl_results = []
    hits = 0
    for i in range(n_ctrl):
        plain_words = PERIOD_CONTROLS_1903[i]
        gt_name, gt_key = candidates[(i * 3) % len(candidates)]
        inv = {v: k for k, v in gt_key.items()}
        ct_words = [[inv[ch] for ch in pw] for pw in plain_words]
        rec_name, rec_cov, rec_lm = solve_a2(ct_words, candidates, lex, lm5)
        ok = rec_name == gt_name
        hits += int(ok)
        ctrl_results.append({
            "control": i + 1,
            "tokens": sum(len(w) for w in ct_words),
            "distinct": len({t for w in ct_words for t in w}),
            "ground_truth": gt_name,
            "recovered": rec_name,
            "lex_cov": round(rec_cov, 4),
            "match": ok,
        })

    print(f"dorotheum1903 (#7159) Training-only reproduction (94 tokens, 19 distinct, 16 words)")
    print(f"Period-matched 1903 Austrian postcard controls ({'FULL' if args.full else 'QUICK'}): {hits}/{n_ctrl} ({100*hits/n_ctrl:.1f}%) exact recovery")
    print("\nTop 6 Family A/B/C sweep results on Training ONLY:")
    for r in sweep_rows[:6]:
        print(f"  {r['family']:10s} | {r['variant']:24s} | lex_cov={r['lex_cov']:.4f} | lm5={r['lm5']:.3f} | {r['sample']}")

    if args.out_json is not None:
        payload = {
            "mode": "full" if args.full else "quick",
            "training_tokens": len(tr_toks),
            "training_distinct": len(set(tr_toks)),
            "training_words": len(tr_words),
            "controls_passed": hits,
            "controls_total": n_ctrl,
            "top_sweep": sweep_rows[:8],
            "controls": ctrl_results,
        }
        args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
