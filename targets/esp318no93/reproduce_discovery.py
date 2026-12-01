#!/usr/bin/env python3
"""Self-contained reproduction of the initial 28 Nov 2026 annealing stage on BnF Espagnol 318 no. 93
(not independently blind: Paolo Rosson's reading had been public online since 11 Oct 2026).

Reproduces the exact joint sign-and-group simulated annealing run (`probe_wsa.c`, Seed 18 = -3.1679/tok)
from a clean repository checkout:
  1. Compiles `probe_wsa.c` on the fly with `cc -O3`.
  2. Auto-provisions `es-vasto-memorias` and `es-quijote` via `lang.corpora.fetch(...)` if absent on a
     clean checkout, and builds the exact 22-letter Castilian 5-gram table (`es_discovery.lm`), top-45
     letter-pair units, and 622-entry candidate group vocabulary from repository texts.
     - Note on character-LM vs group-list provenance: ZERO target-specific proper names (`faenca`, `rimyno`,
       `rimino`, `sesena`, `cesena`, `uenosa`, `venosa`, `luys`, `soldan`, `portogal`, `gonzalo`, `fernandez`)
       appear in the 622-entry candidate group list (`assert` checked below), and zero sign or group values
       are fixed in the task file. The character 5-gram training stream does include repository sibling
       `targets/esp318/texts/f116_running_reading.md` (whose heading names Gonzalo Fernández de Córdoba and
       Lorenzo Suárez de Figueroa) and corpus occurrences of *Luys* / *Portogal*.
  3. Runs:
     (a) Positive solver control on `codoin_1854b.txt[1000:5000]` (376 words of 1854 Spanish prose from
         Pedro Sainz de Baranda's obituary in the CODOIN front-matter, enciphered into 1,323 tokens with
         52 sign types and 184 code tokens across 44 observed groups), reporting non-null sign accuracy (`100.0%`).
     (b) Multi-start joint sign-and-group annealing (`probe_wsa.c`, `1,200,000 x 3` moves per start) on
         Michael Brackx's `transcription_v3.txt` after positional preprocessing (`gto`/`gt` as signs,
         `{Z, +, %}` stripped, multi-stroke ligatures merged) vs independent shuffled streams (one distinct
         shuffled stream per control start), printing all 50 decoded lines of the best start.

Usage:
  python3 targets/esp318no93/reproduce_discovery.py --quick   # seeds [1, 2, 3, 18] + 4 independent shuffles (~25s)
  python3 targets/esp318no93/reproduce_discovery.py --full    # seeds 1..24 + 8 independent shuffles (~2.5m)
"""
import argparse
import collections
import gzip
import json
import math
import multiprocessing as mp
import random
import re
import struct
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from lang import corpora  # noqa: E402

ALPHA = "abcdefghilmnopqrstuxyz"
K = len(ALPHA)
IX = {c: i for i, c in enumerate(ALPHA)}

FORBIDDEN_TARGET_NAMES = {
    "faenca", "faenza", "rimino", "rimyno", "rimini", "sesena", "cesena",
    "uenosa", "venosa", "luys", "luis", "soldan", "portogal", "portugal",
    "gonzalo", "goncalo", "fernandez",
}

# Exact es_extra list from the archived discovery build (checked against FORBIDDEN_TARGET_NAMES below for group_words)
ARCHIVED_ES_EXTRA = """
alteza altezas uuestras senor senores senoria capitan rey reyes reyna uenecia uenecianos turco francia frances franceses
napoles roma papa embaxador embaxadores cartas carta gente armada gonzalo cordoua garellano gayeta galeras dineros
ducados nueuas paz guerra tregua liga senado dux exercito castillo ciudad italia milan florencia pisa genoua ferrara
mantua marques duque cardenal pontifice cesar boria alexandre iulio maximiliano emperador alemanes espanoles
soldados caualleros infanteria artilleria fortaleza lugar lugares tierra mar pratica tratado concierto despues antes
dixo dize dizen escriuo escriui scriuo hecho fecho hazer fazer haze manera mucho muchos muy bien mas menos agora ansi assi
""".split()


def norm_words(text: str) -> list[str]:
    t = text.lower().replace("ñ", "n").replace("ç", "c").replace("ß", "ss").replace("æ", "ae").replace("œ", "oe")
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = t.translate(str.maketrans("jvkw", "iucu"))
    t = re.sub(r"\[[^\]]*\]", " ", t)
    return [w for w in re.findall(r"[a-z]+", t) if all(c in IX for c in w)]


def build_repo_spanish_lm(work_dir: Path) -> tuple[Path, dict, list[str]]:
    codoin = norm_words((ROOT / "targets/moncada1524/prior/codoin_1854b.txt").read_text(errors="ignore"))
    heldout_control = codoin[1000:5000]
    words_list = list(codoin[6000:]) * 3
    for rel in [
        "targets/vich1511/n45_reading.md",
        "targets/vich1511/n60_reading.md",
        "targets/vich1511/n41_clear.txt",
        "targets/vich1511/n39_clear.txt",
        "targets/esp318/texts/f116_running_reading.md",
        "targets/esp318no95/reading.txt",
        "targets/soria1527/claro.md",
    ]:
        p = ROOT / rel
        if p.exists():
            words_list.extend(norm_words(p.read_text(errors="ignore")) * 8)
    # Provision via lang.corpora.fetch(...) so a fresh checkout without lang/corpora/*.txt works automatically
    words_list.extend(norm_words(Path(corpora.fetch("es-vasto-memorias")).read_text(errors="ignore")))
    words_list.extend(norm_words(Path(corpora.fetch("es-quijote")).read_text(errors="ignore")[:800000]))

    s = "".join(words_list)
    x = [IX[c] for c in s if c in IX]
    n = len(x)
    cnt = [collections.Counter() for _ in range(6)]
    for o in range(1, 6):
        cnt[o] = collections.Counter(tuple(x[i : i + o]) for i in range(n - o + 1))

    lm_path = work_dir / "es_discovery.lm"
    with open(lm_path, "wb") as out:
        p_prev = None
        for o in range(1, 6):
            tab = [0.0] * (K**o)
            ko1 = K ** (o - 1)
            for idx in range(K**o):
                t = []
                v = idx
                for _ in range(o):
                    t.append(v % K)
                    v //= K
                t = tuple(reversed(t))
                c = cnt[o][t]
                if o == 1:
                    p = (c + 1.0) / (n + K)
                else:
                    ctx = cnt[o - 1][t[:-1]]
                    lower = math.exp(p_prev[idx % ko1])
                    p = (c + 3.0 * lower) / (ctx + 3.0)
                tab[idx] = math.log(p)
            out.write(struct.pack(f"{K**o}f", *tab))
            p_prev = tab

    wc = collections.Counter(words_list)
    lex_p = ROOT / "lang/lexicons/es.json.gz"
    if lex_p.exists():
        lex = json.loads(gzip.open(lex_p, "rt", encoding="utf-8").read())
        for w_raw, wt in sorted(lex.items(), key=lambda z: -z[1])[:1200]:
            nw = norm_words(w_raw)
            if len(nw) == 1 and nw[0] not in wc:
                wc[nw[0]] += max(1, int(wt // 500))

    en_stop = {"the", "and", "from", "that", "this", "with", "have", "were", "their", "which", "would", "there"}
    top_ws = [w for w, _ in wc.most_common(650) if len(w) >= 1]
    for ew in ARCHIVED_ES_EXTRA:
        nw = norm_words(ew)
        if len(nw) == 1 and nw[0] not in top_ws:
            top_ws.append(nw[0])

    bg = collections.Counter()
    tg = collections.Counter()
    for w, c in wc.most_common(1000):
        for i in range(len(w) - 1):
            bg[w[i : i + 2]] += c
        for i in range(len(w) - 2):
            tg[w[i : i + 3]] += c

    pairs45 = [b for b, _ in bg.most_common(45)]
    group_cands = list(top_ws[:580])
    for s_unit in pairs45 + [t for t, _ in tg.most_common(35)] + list(ALPHA):
        if s_unit not in group_cands:
            group_cands.append(s_unit)
    group_cands = [w for w in group_cands if w not in en_stop]

    present_target_names = sorted(set(group_cands) & FORBIDDEN_TARGET_NAMES)
    assert not present_target_names, f"Unexpected target name in group_cands: {present_target_names}"
    meta = {
        "n_chars": n,
        "n_words": len(words_list),
        "pairs45": pairs45,
        "group_words": group_cands,
        "group_words_count": len(group_cands),
        "target_names_in_group_words": present_target_names,
    }
    return lm_path, meta, heldout_control


def is_grp(t: str) -> bool:
    return len(t) >= 2 and t.islower() and t.isalpha()


def load_preprocessed_v3_lines() -> list[list[str]]:
    lines = []
    for raw in (HERE / "transcription_v3.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"\bP o Z3\b", "poz", s)
        s = re.sub(r"\bz i 8\b", "zig", s)
        s = re.sub(r"\bf i j\b", "fij", s)
        s = re.sub(r"\bn z\b", "nez", s)
        s = re.sub(r"\bp e t\b", "pet", s)
        s = re.sub(r"\bm f\b", "MF", s)
        s = re.sub(r"\bH o\b", "HO", s)
        s = re.sub(r"\bp t f\b", "PTF", s)
        s = re.sub(r"\bt f\b", "TF", s)
        row = []
        for t in s.split():
            if t in {"Z", "+", "%"}:
                continue
            row.append(t.upper() if t in ("gto", "gt") else t)
        lines.append(row)
    return lines


def build_task_str(toks: list[str], signs: list[str], groups: list[str], group_words: list[str], extra_units: list[str]) -> str:
    S, G = len(signs), len(groups)
    si = {s: i for i, s in enumerate(signs)}
    gi = {g: i for i, g in enumerate(groups)}
    ids = [si[t] if t in si else S + gi[t] for t in toks]
    out = [f"{K} {S} {G} {len(group_words)} {len(ids)}", " ".join(map(str, ids))]
    for w in group_words:
        out.append(f"{len(w)} " + " ".join(str(IX[c]) for c in w))
    for u in extra_units:
        out.append(f"UNIT {len(u)} " + " ".join(str(IX[c]) for c in u))
    return "\n".join(out) + "\n"


def _run_one(args):
    solver_bin, lm_file, task_file, iters, restarts, seed = args
    cmd = [str(solver_bin), str(lm_file), str(task_file), str(iters), str(restarts), str(seed), "-12.0", "1.0", "0", "0"]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    m = re.search(r"BEST (\S+) PER_TOK (\S+)", out)
    pt = float(m.group(2))
    sm = list(map(int, out.split("\nSM")[1].split("\n")[0].split()))
    gw = list(map(int, out.split("\nGW")[1].split("\n")[0].split()))
    return (pt, seed, sm, gw)


def unit_str(u_idx: int, extra_units: list[str]) -> str:
    return ALPHA[u_idx] if u_idx < K else extra_units[u_idx - K]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Fast verification (seeds 1,2,3,18 + 4 independent shuffles)")
    ap.add_argument("--full", action="store_true", help="Full 24 real starts (1..24) + 8 independent shuffles")
    args = ap.parse_args()
    real_seeds = list(range(1, 25)) if args.full else [1, 2, 3, 18]
    shuf_seeds = list(range(501, 509)) if args.full else [501, 502, 503, 504]
    iters = 1200000
    restarts = 3

    with tempfile.TemporaryDirectory(prefix="esp318no93_disc_") as td:
        work = Path(td)
        solver_bin = work / "probe_wsa"
        subprocess.run(["cc", "-O3", str(HERE / "probe_wsa.c"), "-lm", "-o", str(solver_bin)], check=True)
        lm_path, meta, heldout_words = build_repo_spanish_lm(work)
        group_words = meta["group_words"]
        extra_units = meta["pairs45"]

        # 1. Positive solver control on codoin_1854b[1000:5000] (1854 Spanish prose, 376 words consumed)
        rng = random.Random(777)
        w_slice = heldout_words[:750]
        wc = collections.Counter(w_slice)
        code_ws = [w for w, _ in wc.most_common(75)]
        code_map = {w: f"grp{chr(97 + i // 26)}{chr(97 + i % 26)}" for i, w in enumerate(code_ws)}
        pairs8 = extra_units[:8]
        lc = collections.Counter(c for w in w_slice if w not in code_map for c in w)
        own, s_idx = {}, 0
        for c, cnt_c in lc.most_common():
            m = max(1, round(38 * cnt_c / sum(lc.values())))
            own[c] = [f"S{s_idx + i}" for i in range(m)]
            s_idx += m
        for b in pairs8:
            own[b] = [f"B_{b}"]
        ctrl_toks, ctrl_truth = [], []
        words_used = 0
        for w in w_slice:
            if len(ctrl_toks) >= 1322:
                break
            words_used += 1
            if w in code_map and rng.random() < 0.96:
                ctrl_toks.append(code_map[w])
                ctrl_truth.append(("G", w))
            else:
                i = 0
                while i < len(w):
                    if w[i : i + 2] in pairs8 and rng.random() < 0.7:
                        ctrl_toks.append(own[w[i : i + 2]][0])
                        ctrl_truth.append(("S", w[i : i + 2]))
                        i += 2
                    else:
                        ctrl_toks.append(rng.choice(own[w[i]]))
                        ctrl_truth.append(("S", w[i]))
                        i += 1
        c_signs = sorted({t for t in ctrl_toks if not is_grp(t)})
        c_groups = sorted({t for t in ctrl_toks if is_grp(t)})
        ctrl_task = work / "ctrl_task.txt"
        ctrl_task.write_text(build_task_str(ctrl_toks, c_signs, c_groups, group_words, extra_units), encoding="utf-8")

        # 2. Target (preprocessed transcription_v3.txt) vs independent shuffled streams
        lines = load_preprocessed_v3_lines()
        toks = [t for r in lines for t in r]
        signs = sorted({t for t in toks if not is_grp(t)})
        groups = sorted({t for t in toks if is_grp(t)})
        real_task = work / "real_task.txt"
        real_task.write_text(build_task_str(toks, signs, groups, group_words, extra_units), encoding="utf-8")

        shuf_tasks = []
        for idx, sd in enumerate(shuf_seeds):
            rng_s = random.Random(42 + idx)
            sgns = [t for t in toks if not is_grp(t)]
            grps = [t for t in toks if is_grp(t)]
            rng_s.shuffle(sgns)
            rng_s.shuffle(grps)
            it_s, it_g = iter(sgns), iter(grps)
            shuf_toks = [next(it_g) if is_grp(t) else next(it_s) for t in toks]
            st_path = work / f"shuf_task_{sd}.txt"
            st_path.write_text(build_task_str(shuf_toks, signs, groups, group_words, extra_units), encoding="utf-8")
            shuf_tasks.append((st_path, sd))

        n_workers = min(8, mp.cpu_count() or 4)
        with mp.Pool(n_workers) as pool:
            ctrl_res = sorted(
                pool.map(_run_one, [(solver_bin, lm_path, ctrl_task, 400000, 2, sd + 1) for sd in range(4)]),
                key=lambda z: -z[0],
            )
            real_res = sorted(
                pool.map(_run_one, [(solver_bin, lm_path, real_task, iters, restarts, sd) for sd in real_seeds]),
                key=lambda z: -z[0],
            )
            shuf_res = sorted(
                pool.map(_run_one, [(solver_bin, lm_path, st_path, iters, restarts, sd) for st_path, sd in shuf_tasks]),
                key=lambda z: -z[0],
            )

        best_c_sm = ctrl_res[0][2]
        sign_pairs = [(t, tr[1]) for t, tr in zip(ctrl_toks, ctrl_truth) if tr[0] == "S"]
        ctrl_acc = sum(1 for t, ch in sign_pairs if unit_str(best_c_sm[c_signs.index(t)], extra_units) == ch) / len(sign_pairs)

        r_scores = [round(x[0], 4) for x in real_res]
        s_scores = [round(x[0], 4) for x in shuf_res]
        sc = collections.Counter(t for t in toks if not is_grp(t))
        top_k = min(6, len(real_res))
        pairs, agree_acc = 0, 0.0
        for i in range(top_k):
            for j in range(i + 1, top_k):
                w_ag = sum(
                    sc[signs[q]]
                    for q in range(len(signs))
                    if unit_str(real_res[i][2][q], extra_units) == unit_str(real_res[j][2][q], extra_units)
                )
                agree_acc += w_ag / sum(sc.values())
                pairs += 1
        agree = agree_acc / max(1, pairs)

        bsm, bgw = real_res[0][2], real_res[0][3]
        si = {s: i for i, s in enumerate(signs)}
        gi = {g: i for i, g in enumerate(groups)}
        full_50_lines = {}
        for lno, row in enumerate(lines, 1):
            parts = []
            for t in row:
                if t in si:
                    parts.append(unit_str(bsm[si[t]], extra_units))
                else:
                    w = bgw[gi[t]]
                    parts.append(f" [{group_words[w] if w < len(group_words) else '?' + t}] ")
            full_50_lines[f"L{lno:02d}"] = re.sub(r" +", " ", "".join(parts)).strip()

        summary = {
            "candidate_group_words_count": meta["group_words_count"],
            "target_names_in_group_words": meta["target_names_in_group_words"],
            "control_codoin_1854_prose": {
                "source_words_consumed": words_used,
                "tokens": len(ctrl_toks),
                "signs": len(c_signs),
                "code_tokens": sum(1 for t in ctrl_toks if is_grp(t)),
                "observed_groups": len(c_groups),
                "best_score_per_tok": round(ctrl_res[0][0], 4),
                "sign_token_accuracy": round(ctrl_acc, 4),
            },
            "esp318no93_discovery": {
                "tokens": len(toks),
                "signs": len(signs),
                "code_tokens": sum(1 for t in toks if is_grp(t)),
                "observed_groups": len(groups),
                "best_seed": real_res[0][1],
                "real_scores_per_tok": r_scores,
                "independent_shuffled_scores_per_tok": s_scores,
                "gap_best_real_minus_best_shuf": round(r_scores[0] - s_scores[0], 4),
                "top_k_token_weighted_sign_agreement": round(agree, 4),
                "best_start_full_50_lines": full_50_lines,
            },
        }
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
