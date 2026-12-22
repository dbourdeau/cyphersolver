#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe, zero-write-by-default control reproduction script for toreno1897.
Reproduces:
1. 51-doc IC_group vs IC_2dig diagnostics and 00 run-end padding (0 mid-run).
2. 20 shuffled-key lex controls (--full) vs true key.
3. Independent verification of all 5 Weyler Mi mando en Cuba vol. III telegrams (#5327, #5406, #5407, #5410, #5418).
4. 26-shift x 2-offset negative screen across all 21 excluded January 1897 Toreno entries.
"""
import argparse
import collections
import json
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVXYZ"
IDX = {c: i for i, c in enumerate(ALPHA)}

CLAVE_BY_DOC = {
    "5318": "R", "5319": "D", "5321": "R", "5322": "R", "5323": "A",
    "5324": "M", "5325": "T", "5327": "S", "5329": "M", "5330": "L",
    "5331": "G", "5334": "D", "5336": "B", "5337": "R", "5341": "Z",
    "5342": "Z", "5343": "D", "5344": "M", "5346": "R", "5347": "S",
    "5393": "K", "5394": "Z", "5395": "R", "5396": "X", "5397": "Z",
    "5399": "B", "5400": "L", "5401": "P", "5402": "U", "5403": "T",
    "5404": "T", "5405": "P", "5406": "R", "5407": "R", "5408": "U",
    "5410": "X", "5413": "S", "5416": "D", "5418": "E", "5419": "P",
    "5420": "U", "5421": "S", "5422": "F", "5427": "T", "5428": "U",
    "5429": "P", "5430": "R", "5432": "B", "5433": "B", "5434": "F",
    "5435": "R",
}

WEYLER_DOCS = [("5418", "E"), ("5406", "R"), ("5407", "R"), ("5410", "X"), ("5327", "S")]

NEGATIVE_SCREEN = {
    "5320": [
        "236126"
    ],
    "5326": [
        "294336412462531272347172"
    ],
    "5328": [
        "2613211134126"
    ],
    "5332": [
        "321412"
    ],
    "5333": [
        "32613211"
    ],
    "5335": [
        "2825113336"
    ],
    "5338": [
        "40411053"
    ],
    "5339": [
        "68411019",
        "18924453",
        "1715312311171200",
        "134221103155534012321570573641688700"
    ],
    "5340": [
        "406310311312444221151847924419253815",
        "13428140536812291500",
        "56384400",
        "6854224115556833732312185881277566414280",
        "705732271200",
        "1757834092688799",
        "1521133144101200"
    ],
    "5345": [
        "142019424671609257187314"
    ],
    "5409": [
        "658773403521",
        "192254096251"
    ],
    "5411": [
        "295165556129433052863380718229410",
        "643810333247136631692410741343043837",
        "129565554601218113414826716100",
        "15276640539?375668181721189410330",
        "102249291614684265553419471900"
    ],
    "5412": [
        "239128410901935"
    ],
    "5414": [
        "86262362281112"
    ],
    "5415": [
        "167169984741486366997070"
    ],
    "5417": [
        "1741471370125523115473332751"
    ],
    "5423": [
        "223533412770",
        "529537960",
        "366360017068",
        "487816390",
        "697729740"
    ],
    "5424": [
        "365036673663364736683648"
    ],
    "5425": [
        "127962571721466949290",
        "331527906701172100",
        "494727916829",
        "4976471967511796655618461780139118?3",
        "322275982293",
        "186024878146172113244698174510330"
    ],
    "5426": [
        "74341400001400"
    ],
    "5431": [
        "32258132113232124"
    ]
}


def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = collections.Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def load_runs(doc_id):
    p = HERE / "transcriptions" / f"{doc_id}.txt"
    runs, cur = [], []
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"\{[^}]*\}", line)
        for i, part in enumerate(parts):
            toks = re.findall(r"[0-9]{3,4}", part)
            if toks:
                cur.extend(toks)
            if i < len(parts) - 1 and cur:
                runs.append(cur)
                cur = []
    if cur:
        runs.append(cur)
    return runs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="Run 20 matched synthetic controls")
    ap.add_argument("--out-json", type=str, default="", help="Optional JSON output path")
    args = ap.parse_args()

    base = {}
    for line in (HERE / "keys" / "master_base.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        c, b = line.split("\t")[:2]
        base[c.strip()] = int(b.strip())

    groups, pairs2, end00, mid00 = [], [], 0, 0
    for doc_id in sorted(CLAVE_BY_DOC):
        for r in load_runs(doc_id):
            groups.extend(r)
            s = "".join(r)
            ps = [s[j:j + 2] for j in range(0, len(s) - 1, 2)]
            for idx, pr in enumerate(ps):
                if pr == "00":
                    if idx == len(ps) - 1:
                        end00 += 1
                    else:
                        mid00 += 1
                else:
                    pairs2.append(pr)

    lex = set((HERE / "verification" / "lexicon_es.txt").read_text(encoding="utf-8").splitlines())

    def lex_cov(streams_ch):
        tot = cov = 0
        for r in streams_ch:
            n = len(r)
            best = [0] * (n + 1)
            for i in range(1, n + 1):
                best[i] = best[i - 1]
                for j in range(max(0, i - 8), i - 3):
                    w = "".join(r[j:i])
                    if w in lex and best[j] + len(w) > best[i]:
                        best[i] = best[j] + len(w)
            tot += n
            cov += best[n]
        return cov / tot if tot else 0.0

    all_streams = []
    for doc_id, cl in sorted(CLAVE_BY_DOC.items()):
        sh = IDX[cl]
        for r in load_runs(doc_id):
            s = "".join(r)
            ps = [s[j:j + 2] for j in range(0, len(s) - 1, 2)]
            if ps and ps[-1] == "00":
                ps = ps[:-1]
            all_streams.append((sh, [p for p in ps if p in base]))

    true_cov = lex_cov([
        [ALPHA[(base[p] + sh) % 26].lower().replace("ñ", "n") for p in ps]
        for sh, ps in all_streams
    ])

    rng = random.Random(20261220)
    codes = sorted(base.keys())
    vals = [base[c] for c in codes]
    n_ctrl = 20 if args.full else 5
    ctrl_covs = []
    for _ in range(n_ctrl):
        shuf = vals[:]
        rng.shuffle(shuf)
        smap = dict(zip(codes, shuf))
        ctrl_covs.append(lex_cov([
            [ALPHA[(smap[p] + sh) % 26].lower().replace("ñ", "n") for p in ps]
            for sh, ps in all_streams
        ]))

    # 3. Verify all 14 runs of the 5 Weyler memoir telegrams from transcriptions/*.txt
    crib_out = {}
    for cid, cl in WEYLER_DOCS:
        sh = IDX[cl]
        dec_runs = []
        for r in load_runs(cid):
            s = "".join(r)
            ps = [s[j:j + 2] for j in range(0, len(s) - 1, 2)]
            if ps and ps[-1] == "00":
                ps = ps[:-1]
            dec_runs.append("".join(ALPHA[(base[p] + sh) % 26] if p in base else "?" for p in ps))
        crib_out[f"{cid}_{cl}"] = dec_runs

    # 4. 26-shift x 2-offset negative screen across all 21 excluded January 1897 Toreno entries
    # Preserve invalid 00..09 / ? pairs as "?" in the character stream so they stay in the denominator and prevent gluing.
    neg_out = {}
    for uid, run_list in NEGATIVE_SCREEN.items():
        best_lex = -1.0
        best_sample = ""
        mid_low = {}
        for off in (0, 1):
            run_pairs, ml, tp = [], 0, 0
            for digits in run_list:
                sub = digits[off:]
                ps = [sub[j:j + 2] for j in range(0, len(sub) - 1, 2)]
                ml += sum(1 for idx, pr in enumerate(ps) if pr < "10" and not (pr == "00" and idx == len(ps) - 1))
                tp += len(ps)
                if ps and ps[-1] == "00":
                    ps = ps[:-1]
                if ps:
                    run_pairs.append(ps)
            mid_low[f"off{off}"] = f"{ml}/{tp}"
            if run_pairs:
                for sh in range(26):
                    streams = [
                        [ALPHA[(base[p] + sh) % 26].lower().replace("ñ", "n") if p in base else "?" for p in rp]
                        for rp in run_pairs
                    ]
                    sc = lex_cov(streams)
                    if sc > best_lex:
                        best_lex = sc
                        best_sample = f"off{off}:{ALPHA[sh]}:{''.join(streams[0])[:24]}"
        neg_out[uid] = {
            "digits": sum(len(x) for x in run_list),
            "mid_00_09": mid_low,
            "best_26sh_lex": round(max(0.0, best_lex), 4),
            "best_sample": best_sample,
        }

    res = {
        "docs_decoded": len(CLAVE_BY_DOC),
        "groups": len(groups),
        "pairs2": len(pairs2),
        "ic_group_pooled": round(ic(groups), 5),
        "ic2_pooled": round(ic(pairs2), 5),
        "pad00_at_end": end00,
        "pad00_mid": mid00,
        "true_lex_coverage": round(true_cov, 4),
        "controls_n": n_ctrl,
        "controls_mean": round(statistics.mean(ctrl_covs), 4),
        "controls_max": round(max(ctrl_covs), 4),
        "weyler_cribs": crib_out,
        "negative_screen_21": neg_out,
    }
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if args.out_json:
        pathlib.Path(args.out_json).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
