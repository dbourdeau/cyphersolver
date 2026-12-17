#!/usr/bin/env python3
"""Read-only matched synthetic de-1640s positive-control and Training-slice SA runner for Catalogue #2565 (pentz1630).

Usage (from targets/pentz1630/ inside a cyphersolver repo checkout):
    python reproduce_controls.py --quick
    python reproduce_controls.py --full
    python reproduce_controls.py --full --out-json results.json

Writes nothing to disk by default (stdout summary only). If de-1640s is not prebuilt,
lang/lm.py builds it automatically on first load (or run: python lang/lm.py de-1640s).
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import random
import sys
import time
import numpy as np

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root(explicit: str | None) -> pathlib.Path:
    if explicit:
        p = pathlib.Path(explicit).resolve()
        if (p / "lang" / "lm.py").is_file():
            return p
        raise SystemExit(f"ERROR: --repo-root {p} does not contain lang/lm.py")
    for cand in [HERE, *HERE.parents]:
        if (cand / "lang" / "lm.py").is_file() and (cand / "lang" / "corpora" / "de-dta-1630-1670.txt").is_file():
            return cand
    raise SystemExit(
        "ERROR: Could not locate cyphersolver repository root (lang/lm.py + lang/corpora/de-dta-1630-1670.txt).\n"
        "Run from targets/pentz1630/ inside a repo checkout, or pass --repo-root <path>.\n"
        "To prebuild de-1640s manually from repo root: python lang/lm.py de-1640s"
    )


def load_training_v1() -> tuple[np.ndarray, list[str], dict[str, str]]:
    """Load pre-holdout Training partition (p1_L01..p2_L07) from transcription_v1.txt and protocol/key_v1.tsv."""
    key_v1: dict[str, str] = {}
    for ln in (HERE / "protocol" / "key_v1.tsv").read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            c, v = ln.split("\t", 1)
            key_v1[c.strip()] = v.strip()

    toks: list[str] = []
    for ln in (HERE / "transcription_v1.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        lid, body = ln.split(" ", 1)
        if not (lid.startswith("p1_L") or lid in {f"p2_L0{i}" for i in range(1, 8)}):
            continue
        for tok in body.split():
            if tok.isdigit() and tok in key_v1:
                toks.append(tok)

    vocab = sorted(set(toks))
    tok2id = {t: i for i, t in enumerate(vocab)}
    seq = np.array([tok2id[t] for t in toks], dtype=np.int32)
    return seq, vocab, key_v1


def solve_sa(
    seq_ids: np.ndarray,
    n_syms: int,
    model,
    early_alpha: str,
    allow_homophones: bool,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[list[int], float]:
    rng = random.Random(seed)
    alpha_len = len(early_alpha)
    de_freq_chars = "enisratdhulcgmobwfzkpuyqx"
    char2idx = {c: i for i, c in enumerate(model.alpha)}
    de_freq_idx = [char2idx[c] for c in de_freq_chars if c in char2idx]

    sym_counts = collections.Counter(seq_ids.tolist())
    syms_by_freq = [s for s, _ in sym_counts.most_common()]
    for s in range(n_syms):
        if s not in sym_counts:
            syms_by_freq.append(s)

    best_map: list[int] = []
    best_score = -1e18

    for r in range(restarts):
        if r == 0:
            cur = [0] * n_syms
            for i, s in enumerate(syms_by_freq):
                cur[s] = de_freq_idx[i % len(de_freq_idx)]
        else:
            perm = de_freq_idx[:]
            rng.shuffle(perm)
            cur = perm[:n_syms]
            if allow_homophones and n_syms >= 4:
                cur[-1] = de_freq_idx[0]

        cur_score = float(model.score_idx(np.array(cur, dtype=np.int32)[seq_ids]))
        local_best = cur[:]
        local_best_score = cur_score

        t_start, t_end = 10.0, 0.15
        for step in range(steps):
            temp = t_start * ((t_end / t_start) ** (step / steps))
            if not allow_homophones:
                if rng.random() < 0.72:
                    i, j = rng.sample(range(n_syms), 2)
                    cur[i], cur[j] = cur[j], cur[i]
                    new_score = float(model.score_idx(np.array(cur, dtype=np.int32)[seq_ids]))
                    delta = new_score - cur_score
                    if delta >= 0 or rng.random() < math.exp(delta / temp):
                        cur_score = new_score
                        if cur_score > local_best_score:
                            local_best_score = cur_score
                            local_best = cur[:]
                    else:
                        cur[i], cur[j] = cur[j], cur[i]
                else:
                    used = set(cur)
                    unused = [c for c in range(alpha_len) if c not in used]
                    if unused:
                        i = rng.randrange(n_syms)
                        old = cur[i]
                        cur[i] = rng.choice(unused)
                        new_score = float(model.score_idx(np.array(cur, dtype=np.int32)[seq_ids]))
                        delta = new_score - cur_score
                        if delta >= 0 or rng.random() < math.exp(delta / temp):
                            cur_score = new_score
                            if cur_score > local_best_score:
                                local_best_score = cur_score
                                local_best = cur[:]
                        else:
                            cur[i] = old
            else:
                if rng.random() < 0.55:
                    i, j = rng.sample(range(n_syms), 2)
                    cur[i], cur[j] = cur[j], cur[i]
                    new_score = float(model.score_idx(np.array(cur, dtype=np.int32)[seq_ids]))
                    delta = new_score - cur_score
                    if delta >= 0 or rng.random() < math.exp(delta / temp):
                        cur_score = new_score
                        if cur_score > local_best_score:
                            local_best_score = cur_score
                            local_best = cur[:]
                    else:
                        cur[i], cur[j] = cur[j], cur[i]
                else:
                    i = rng.randrange(n_syms)
                    old = cur[i]
                    cand = rng.randrange(alpha_len)
                    if cand == old:
                        continue
                    cur[i] = cand
                    if len(set(cur)) < n_syms - 1:
                        cur[i] = old
                        continue
                    new_score = float(model.score_idx(np.array(cur, dtype=np.int32)[seq_ids]))
                    delta = new_score - cur_score
                    if delta >= 0 or rng.random() < math.exp(delta / temp):
                        cur_score = new_score
                        if cur_score > local_best_score:
                            local_best_score = cur_score
                            local_best = cur[:]
                    else:
                        cur[i] = old

        if local_best_score > best_score:
            best_score = local_best_score
            best_map = local_best[:]

    return best_map, best_score


def main() -> int:
    ap = argparse.ArgumentParser(description="Reproduce matched de-1640s positive controls and real Training SA recovery.")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="Fast smoke run (4 controls + real Training, <15s)")
    mode.add_argument("--full", action="store_true", help="Full benchmark (20 controls + real Training, <90s; default)")
    ap.add_argument("--repo-root", default=None, help="Optional path to cyphersolver repo root")
    ap.add_argument("--out-json", default=None, help="Optional path to write JSON summary (nothing written by default)")
    args = ap.parse_args()

    is_quick = bool(args.quick)
    restarts = 8 if is_quick else 16
    steps = 2500 if is_quick else 3500
    n_per_regime = 2 if is_quick else 10

    repo_root = find_repo_root(args.repo_root)
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))
    from lang import lm

    t0 = time.time()
    m5 = lm.load("de-1640s", order=5, spaces=False)
    early_alpha = lm.alphabet("early", spaces=False)
    dta = (repo_root / "lang" / "corpora" / "de-dta-1630-1670.txt").read_text(encoding="utf-8", errors="ignore")
    norm_txt = lm.norm(dta, scheme="early", spaces=False)

    rng = random.Random(2565)
    L = 391
    n_total = 2 * n_per_regime
    starts = [50000 + i * 25000 for i in range(n_total)]

    mono_accs: list[float] = []
    homo_accs: list[float] = []
    control_rows: list[dict] = []

    for idx, st in enumerate(starts, start=1):
        pt = norm_txt[st : st + L]
        is_homo = idx > n_per_regime
        used_chars = sorted(set(pt))
        if not is_homo:
            sym_ids = list(range(len(used_chars)))
            rng.shuffle(sym_ids)
            c2s = dict(zip(used_chars, sym_ids))
            seq = np.array([c2s[c] for c in pt], dtype=np.int32)
            pred_map, score = solve_sa(seq, len(used_chars), m5, early_alpha, False, restarts, steps, 2565 + idx)
        else:
            next_id = 0
            c2syms: dict[str, list[int]] = {}
            for c in used_chars:
                if c == "o":
                    c2syms[c] = [next_id, next_id + 1]
                    next_id += 2
                else:
                    c2syms[c] = [next_id]
                    next_id += 1
            seq = np.array([rng.choice(c2syms[c]) for c in pt], dtype=np.int32)
            pred_map, score = solve_sa(seq, next_id, m5, early_alpha, True, restarts, steps, 2565 + idx)

        pred_pt = "".join(early_alpha[pred_map[s]] for s in seq)
        acc = sum(a == b for a, b in zip(pt, pred_pt)) / len(pt)
        if not is_homo:
            mono_accs.append(acc)
        else:
            homo_accs.append(acc)
        kind = "homophonic (+1)" if is_homo else "monoalphabetic"
        control_rows.append({
            "id": idx,
            "regime": kind,
            "tokens": L,
            "types": len(set(seq.tolist())),
            "token_acc": round(acc, 4),
            "pred_lm": round(score / len(pt), 3),
        })

    # Real Training slice (identical SA restarts and steps!)
    tr_seq, tr_vocab, key_v1 = load_training_v1()
    tr_map, tr_score = solve_sa(tr_seq, len(tr_vocab), m5, early_alpha, True, restarts, steps, 2565)
    tr_pred = "".join(early_alpha[tr_map[s]] for s in tr_seq)
    tr_ref = "".join(key_v1[tr_vocab[s]] for s in tr_seq)
    tr_acc = sum(a == b for a, b in zip(tr_ref, tr_pred)) / len(tr_ref)

    dt = time.time() - t0
    mean_mono = sum(mono_accs) / len(mono_accs)
    mean_homo = sum(homo_accs) / len(homo_accs)
    mean_all = (sum(mono_accs) + sum(homo_accs)) / n_total

    summary = {
        "mode": "quick" if is_quick else "full",
        "restarts": restarts,
        "steps": steps,
        "controls_n": n_total,
        "control_length": L,
        "mono_n": len(mono_accs),
        "mono_mean_acc": round(mean_mono, 4),
        "homo_n": len(homo_accs),
        "homo_mean_acc": round(mean_homo, 4),
        "overall_mean_acc": round(mean_all, 4),
        "real_training_tokens": int(len(tr_seq)),
        "real_training_types": int(len(tr_vocab)),
        "real_training_acc_vs_key_v1": round(tr_acc, 4),
        "real_training_lm": round(tr_score / len(tr_seq), 3),
        "elapsed_sec": round(dt, 2),
    }

    print(
        f"reproduce_controls.py ({summary['mode']}, restarts={restarts}, steps={steps}, L={L}): "
        f"mono ({len(mono_accs)}/{len(mono_accs)})={mean_mono:.2%}, "
        f"homophonic+1 ({len(homo_accs)}/{len(homo_accs)})={mean_homo:.2%}, "
        f"overall ({n_total}/{n_total})={mean_all:.2%} | "
        f"real Training ({len(tr_seq)} mapped tokens, {len(tr_vocab)} types)={tr_acc:.2%} vs key_v1 (o5.ns={summary['real_training_lm']:.3f}) "
        f"in {dt:.1f}s"
    )
    if args.out_json:
        pathlib.Path(args.out_json).write_text(
            json.dumps({"summary": summary, "controls": control_rows}, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
