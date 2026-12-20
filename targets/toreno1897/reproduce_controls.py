#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe, zero-write-by-default control reproduction script for toreno1897.
Reproduces:
1. 45-doc IC3 vs IC_2dig diagnostics and 00 run-end padding (106 end / 0 mid).
2. 20 shuffled-key lex controls (--full) vs true key.
3. Independent verification of all 5 Weyler Mi mando en Cuba vol. III memoir cribs (#5418, #5406, #5407, #5410, #5327).
4. 26-shift negative screen on the 4 unlabeled Madrid/Washington diplomatic wires (#5409, #5411, #5423, #5425).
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
    "5324": "M", "5325": "T", "5329": "M", "5330": "L", "5331": "G",
    "5334": "D", "5336": "B", "5337": "R", "5341": "Z", "5342": "Z",
    "5343": "D", "5344": "M", "5346": "R", "5347": "S", "5393": "K",
    "5394": "Z", "5395": "R", "5396": "X", "5397": "Z", "5399": "B",
    "5400": "L", "5401": "P", "5402": "U", "5403": "T", "5404": "T",
    "5405": "P", "5408": "U", "5416": "D", "5419": "P", "5420": "U",
    "5421": "S", "5422": "F", "5427": "T", "5428": "U", "5429": "P",
    "5430": "R", "5432": "B", "5433": "B", "5434": "F", "5435": "R",
}

WEYLER_CRIBS = [
    [
        "5418",
        "E",
        [
            "644018823414721529944512865114378372234028229479201431112035241663455237945864199725763983723700"
        ]
    ],
    [
        "5406",
        "R",
        [
            "151646324428686633126100",
            "485275319081466794497077627512325749261145636"
        ]
    ],
    [
        "5407",
        "R",
        [
            "881621113375154796664900",
            "286847147341"
        ]
    ],
    [
        "5410",
        "X",
        [
            "463512666819702122281855299220243795334872117513473187142422776387352166374670101855",
            "284847246366865062751280363537467062921519132946241855637222118047",
            "769586463555878643501925665379",
            "551323482418351222375010139586211847862213553672501175875554921277241976791770953671723022112880968747182193797172226263795512802946196625354257485576942795535",
            "507636704723572267795418112698724713501175188629667413924295109113814822894687574579377055927664354519802891246272439265219547558024863672224763955500",
            "801144921435476638299275356225705500",
            "632450622211959165806268224750281235778062467211929165501957131800"
        ]
    ],
    [
        "5327",
        "S",
        [
            "235526863119555886686322129750521713946980334124203137728815553153226472887450238016228795555200",
            "448694282924658052"
        ]
    ]
]

DIPLOMATIC_NEG = {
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
    "5423": [
        "223533412770",
        "529537960",
        "366360017068",
        "487816390",
        "697729740"
    ],
    "5425": [
        "127962571721466949290",
        "331527906701172100",
        "494727916829",
        "4976471967511796655618461780139118?3",
        "322275982293",
        "186024878146172113244698174510330"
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
            toks = re.findall(r"[0-9]{3}", part)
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

    triplets, pairs2, end00, mid00 = [], [], 0, 0
    for doc_id in sorted(CLAVE_BY_DOC):
        for r in load_runs(doc_id):
            triplets.extend(r)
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

    # 3. Verify all runs of the 5 Weyler memoir cribs (exact locked v1 transcriptions)
    crib_out = {}
    for cid, cl, run_list in WEYLER_CRIBS:
        sh = IDX[cl]
        dec_runs = []
        for digits in run_list:
            ps = [digits[j:j + 2] for j in range(0, len(digits) - 1, 2)]
            if ps and ps[-1] == "00":
                ps = ps[:-1]
            dec_runs.append("".join(ALPHA[(base[p] + sh) % 26] if p in base else "?" for p in ps))
        crib_out[f"{cid}_{cl}"] = dec_runs

    # 4. 26-shift negative screen on the 4 diplomatic wires (exact locked v1 transcriptions)
    neg_out = {}
    all_neg_pairs = []
    all_neg_run_pairs = []
    for uid, run_list in DIPLOMATIC_NEG.items():
        run_pairs = []
        for digits in run_list:
            ps = [digits[j:j + 2] for j in range(0, len(digits) - 1, 2)]
            if ps and ps[-1] == "00":
                ps = ps[:-1]
            valid = [p for p in ps if p in base]
            if valid:
                run_pairs.append(valid)
                all_neg_pairs.extend(valid)
                all_neg_run_pairs.append(valid)
        best_lex = max(
            lex_cov([[ALPHA[(base[p] + sh) % 26].lower().replace("ñ", "n") for p in rp] for rp in run_pairs])
            for sh in range(26)
        )
        neg_out[uid] = round(best_lex, 4)
    pooled_neg_max_lex = max(
        lex_cov([[ALPHA[(base[p] + sh) % 26].lower().replace("ñ", "n") for p in rp] for rp in all_neg_run_pairs])
        for sh in range(26)
    )

    res = {
        "docs_decoded": len(CLAVE_BY_DOC),
        "triplets": len(triplets),
        "pairs2": len(pairs2),
        "ic3_pooled": round(ic(triplets), 5),
        "ic2_pooled": round(ic(pairs2), 5),
        "pad00_at_end": end00,
        "pad00_mid": mid00,
        "true_lex_coverage": round(true_cov, 4),
        "controls_n": n_ctrl,
        "controls_mean": round(statistics.mean(ctrl_covs), 4),
        "controls_max": round(max(ctrl_covs), 4),
        "weyler_cribs": crib_out,
        "diplomatic_neg_pairs": len(all_neg_pairs),
        "diplomatic_neg_ic2": round(ic(all_neg_pairs), 5),
        "diplomatic_neg_pooled_max_lex": round(pooled_neg_max_lex, 4),
        "diplomatic_neg_max_lex": neg_out,
    }
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if args.out_json:
        pathlib.Path(args.out_json).write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
