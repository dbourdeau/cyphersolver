#!/usr/bin/env python3
"""Frozen-key post-hoc local alignment. No wording edits or key/mask refits."""
import itertools
import json
import re
import subprocess
from pathlib import Path

import numpy as np

import heldout as h

HERE = Path(__file__).resolve().parent
DATA = h.DATA
MATCH, MISMATCH, OPEN, EXTEND = 2, -2, 5, 1
NEG = -10000
SEEDS = (1402, 1403)
TRIALS = 10000


def local(query, ref):
    """Exact affine-gap local alignment, earliest ending cell on tied maxima.

    Ties: diagonal, insertion, deletion; on gap ties extend rather than reopen.
    I consumes a decoded letter only, D consumes a reference letter only.
    """
    n, m = len(query), len(ref)
    shape = (n+1, m+1)
    H = np.zeros(shape, dtype=np.int16)
    I = np.full(shape, NEG, dtype=np.int16)
    D = I.copy()
    trace = np.zeros(shape, dtype=np.uint8)
    iprev = np.zeros(shape, dtype=bool)
    dprev = iprev.copy()
    best = (0, 0, 0)
    for i in range(1, n+1):
        for j in range(1, m+1):
            a, b = int(H[i-1,j])-OPEN, int(I[i-1,j])-EXTEND
            I[i,j] = max(a,b)
            iprev[i,j] = b >= a
            a, b = int(H[i,j-1])-OPEN, int(D[i,j-1])-EXTEND
            D[i,j] = max(a,b)
            dprev[i,j] = b >= a
            diag = int(H[i-1,j-1]) + (0 if "?" in (query[i-1],ref[j-1])
                                     else MATCH if query[i-1] == ref[j-1] else MISMATCH)
            v = max(0, diag, int(I[i,j]), int(D[i,j]))
            H[i,j] = v
            trace[i,j] = 0 if v == 0 else 1 if v == diag else 2 if v == I[i,j] else 3
            if v > best[0]:
                best = (v, i, j)
    score, i, j = best
    qend, rend = i, j
    ops = []
    state = 0
    while i or j:
        if state == 0:
            state = int(trace[i,j])
        if state == 0:
            break
        if state == 1:
            i -= 1
            j -= 1
            ops.append("U" if "?" in (query[i],ref[j]) else "=" if query[i] == ref[j] else "X")
            state = 0
        elif state == 2:
            extend = iprev[i,j]
            i -= 1
            ops.append("I")
            state = 2 if extend else 0
        else:
            extend = dprev[i,j]
            j -= 1
            ops.append("D")
            state = 3 if extend else 0
    ops = ops[::-1]
    q, r = i, j
    qal, ral, marks, gaps = [], [], [], []
    cigar = []
    for op, group in itertools.groupby(ops):
        count = len(list(group))
        cigar.append(f"{count}{op}")
        if op in "ID":
            gaps.append({"type": op, "length": count,
                         "query_before": q, "reference_before": r})
        for _ in range(count):
            qal.append(query[q] if op != "D" else "-")
            ral.append(ref[r] if op != "I" else "-")
            marks.append("|" if op == "=" else "." if op == "X" else "?" if op == "U" else " ")
            q += op != "D"
            r += op != "I"
    assert (q, r) == (qend, rend)
    matches, mismatches = ops.count("="), ops.count("X")
    assert score == matches*MATCH + mismatches*MISMATCH - sum(
        OPEN+(g["length"]-1)*EXTEND for g in gaps)
    result = {"score": score, "query_length": n,
              "query_span_1based_inclusive": [i+1,qend] if score else None,
              "reference_span_1based_inclusive": [j+1,rend] if score else None,
              "aligned_columns": len(ops), "matches": matches, "substitutions": mismatches,
              "identity_including_gaps": matches/len(ops) if ops else 0,
              "query_coverage": (qend-i)/n,
              "cigar": "".join(cigar), "gaps": gaps,
              "unknown_diagonal_columns": ops.count("U"),
              "observed_query_coverage": sum(c != "?" for c in query[i:qend])/sum(c != "?" for c in query),
              "inserted_letters": ops.count("I"), "deleted_letters": ops.count("D")}
    return result, ("".join(qal), "".join(marks), "".join(ral))


def compile_scorer():
    exe = DATA / "alignment_scorer"
    subprocess.run(["c++", "-O3", "-std=c++17", str(HERE/"smith_waterman.cpp"),
                    "-o", str(exe)], check=True)
    return exe


def fast_scores(exe, ref, queries):
    # Encode each character in one byte; arbitrary stable alphabet, never fold umlauts.
    queries = list(queries)
    width = len(queries[0])
    assert width and all(len(q) == width for q in queries)
    alphabet = sorted(set(ref).union(*map(set, queries)))
    assert len(alphabet) < 256
    codes = {c:i for i,c in enumerate(alphabet)}
    codes["?"] = 255
    ref_file, query_file = DATA/"alignment_ref.bin", DATA/"alignment_queries.bin"
    ref_file.write_bytes(bytes(codes[c] for c in ref))
    query_file.write_bytes(b"".join(bytes(codes[c] for c in q) for q in queries))
    raw = subprocess.check_output([str(exe), str(ref_file), str(query_file), str(width)])
    scores = np.fromstring(raw.decode(), sep=" ", dtype=np.int32)
    assert len(scores) == len(queries)
    return scores


def selftest(exe):
    # Hand-check gap scoring and compare both independent implementations.
    examples = [
        ("AAAAACCCCC", "AAAGGGCCCC", 8),
        ("AAAAACCCCC", "AAAAAGGCCCCC", 14),
        ("CCCCC", "AAAAA", 0),
        ("TTACGTAA", "GGACGTCC", 8),
        ("AAAAA??CCCCC", "AAAAAGGCCCCC", 20),
    ]
    for q,r,expected in examples:
        s,_ = local(q,r)
        assert s["score"] == expected, (q,r,s)
        assert fast_scores(exe,r,[q])[0] == expected
    rng = np.random.default_rng(213)
    alphabet = list("abcö?")
    for n,m,count in ((9,30,13),(20,17,8),(40,11,9)):
        q = ["".join(rng.choice(alphabet,n)) for _ in range(count)]
        r = "".join(rng.choice(alphabet,m))
        assert np.array_equal(fast_scores(exe,r,q), [local(x,r)[0]["score"] for x in q])
    print("Self-tests: hand scores and 30 independent traceback/score comparisons passed", flush=True)


def control_text():
    # Identical extraction to heldout.control(), without truncating the source.
    from html import unescape
    page = (DATA/"koenigskinder.html").read_text(encoding="utf-8")
    blocks = [json.loads(unescape(attr))["body"]["extsrc"]
              for attr in re.findall(r"data-mw='([^']+)'",page)
              if '"name":"poem"' in attr]
    assert len(blocks) == 2
    body = re.sub(r"\{\{(?:Strophe\|[^}]+|PRZU)\}\}", "", "\n".join(blocks))
    assert "{{" not in body
    text = h.norm("Zwei Königskinder "+body)
    old, _ = h.control()
    assert np.array_equal(h.encode(text[:len(old)]), old)
    return text


def locations():
    """Source has prose paragraphs: number punctuation-delimited clauses and words."""
    loc = [("title",1,1)]*len(h.norm("Einheitslied"))
    for v,verse in enumerate((DATA/"verses.txt").read_text().splitlines(),1):
        word = 0
        for c, clause in enumerate(filter(h.norm,re.split(r"[!.,;?]+",verse)),1):
            for token in re.findall(r"[^\W\d_]+",clause.lower()):
                word += 1
                loc.extend([(v,c,word)]*len(token))
    return loc


def decode(g, order, keep_missing=False):
    return "".join("?" if c == -1 else chr(c) for c in g[order] if keep_missing or c != -1)


def summarize(values, score, plus_one):
    tail = int((values >= score).sum())
    return {"trials": len(values), "at_least_observed":tail,
            "mean":float(values.mean()), "maximum":int(values.max()),
            "p":(tail+1)/(len(values)+1) if plus_one else tail/len(values),
            "scores_sha256": h.sha(values.astype("<i4").tobytes())}


def run():
    exe = compile_scorer()
    selftest(exe)
    contents = h.FROZEN.read_bytes()
    assert h.sha(contents) == h.HASH.read_text().split()[0]
    key = json.loads(contents)
    order = np.array(key["plain_to_grid"])
    assert h.sha(bytes(order.tolist())) == key["key_sha256_raw_169_bytes"]
    ref = h.published()
    loc = locations()
    assert len(ref) == len(loc)
    wrong = control_text()
    windows = [(wrong+wrong)[k:k+len(ref)] for k in range(len(wrong))]
    raw = h.split(h.encode(h.cipher_letters()),h.COUNTS)[3:]
    masks = key["test_masks_zero_based"]
    grids = [h.grid(obs,mask) for obs,mask in zip(raw,masks)]
    grids.append(h.grid(raw[2],key["conditional_historical_S6_mask_zero_based"]))
    rng = np.random.default_rng(SEEDS[0])
    uniform = np.stack([rng.permutation(h.AREA) for _ in range(TRIALS)])
    rng = np.random.default_rng(SEEDS[1])
    shuffled = np.stack([rng.permutation(h.N)[order//h.N]*h.N+
                         rng.permutation(h.N)[order%h.N] for _ in range(TRIALS)])
    result = {"frozen_sha256":h.sha(contents), "settings":{
        "match":MATCH,"mismatch":MISMATCH,"gap_open":-OPEN,"gap_extend":-EXTEND,
        "normalization":"heldout.published and cipher_letters; omit absent grid cells, no imputation",
        "random_trials_per_family":TRIALS,"seeds":SEEDS,
        "reference_length":len(ref),"reference_sha256_normalized":h.sha(ref.encode()),
        "wrong_source":h.CONTROL_URL,"wrong_full_length":len(wrong),
        "wrong_normalized_sha256":h.sha(wrong.encode()),
        "wrong_window_length":len(ref),"wrong_window_count":len(windows),
        "diagnostic_unknown_rule":"retain ? at each pre-fixed missing position; 0 for diagonal with ?, never a match; all affine gap costs unchanged"},
        "squares": {}}
    private = DATA/"alignment_1402_private.txt"
    private.write_text("Frozen-key decode and best local alignment. Internal only.\n")
    cases = [(name,g,False) for name,g in zip(("S4","S5","S6","S6_historical"),grids)]
    cases.extend((name,g,True) for name,g in zip(("S6_mask_aware","S6_historical_mask_aware"),grids[2:]))
    for name,g,keep_missing in cases:
        q = decode(g,order,keep_missing)
        stats, lines = local(q,ref)
        start,end = stats["reference_span_1based_inclusive"]
        stats["reference_start_location"] = loc[start-1]
        stats["reference_end_location"] = loc[end-1]
        stats["absent_plain_positions_1based"] = (np.flatnonzero(g[order]==-1)+1).tolist()
        full = "".join("?" if c == -1 else chr(c) for c in g[order])
        with private.open("a") as f:
            print(f"\n{name}:\n{full}\nAlignment input:\n{q}\n"
                  f"Query span {stats['query_span_1based_inclusive']}, reference span {start}–{end}:",
                  file=f)
            for offset in range(0,len(lines[0]),85):
                print(*(s[offset:offset+85] for s in lines), sep="\n",file=f)
                print(file=f)
            for gap in stats["gaps"]:
                a,b,l = gap["query_before"], gap["reference_before"], gap["length"]
                print(gap, (q[a:a+l] if gap["type"]=="I" else ref[b:b+l]),file=f)
        # Every null maximizes over the same entire song, no location restriction.
        score = stats["score"]
        print(name, {k:stats[k] for k in ("score","matches","aligned_columns","cigar")},flush=True)
        assert fast_scores(exe,ref,[q])[0] == score
        for label,orders in (("uniform",uniform),("row_column",shuffled)):
            scores = fast_scores(exe,ref,(decode(g,o,keep_missing) for o in orders))
            stats[label] = summarize(scores,score,True)
            print(label, stats[label],flush=True)
        decoy = fast_scores(exe,q,windows)  # SW is symmetric; batch across windows
        stats["wrong_windows"] = summarize(decoy,score,False)
        stats["wrong_window_zero_score"] = int(decoy[0])
        stats["wrong_full_score"] = int(fast_scores(exe,wrong,[q])[0])
        print("wrong",stats["wrong_windows"],"whole",stats["wrong_full_score"],flush=True)
        result["squares"][name] = stats
        (HERE/"alignment_scores.json").write_bytes(h.json_bytes(result))
    print("Completed all fixed-mask comparisons and both S6 mask-aware diagnostics.",flush=True)


if __name__ == "__main__":
    run()
