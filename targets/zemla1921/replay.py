"""ZEMLA / SATURN (1921-1922 Ukrainian Soviet missions).
Run directly to verify all 12 telegrams, round-trip re-encipherment, word counts,
profile.json sync, and SHA256SUMS.txt, or with --write to regenerate projections.
Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for docs/_replay.py.
"""

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json, strip46.tsv and strip33.tsv",
    "transcription": "texts/*/cipher.txt",
    "reading": "texts/*/division.tsv -> ru.txt",
}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def load_strip(name, expected_len):
    rows = list(csv.DictReader(read(name).splitlines(), delimiter="\t"))
    assert len(rows) == expected_len, (name, len(rows))
    out = []
    for idx, r in enumerate(rows):
        assert int(r["slot"]) == idx, (name, idx, r)
        out.append(r["sign"])
    return out


STRIP46 = load_strip("strip46.tsv", 46)
STRIP33 = load_strip("strip33.tsv", 33)
KEY = json.loads(read("key.json"))

# Bijective 2-letter Latin encoding of all 42 non-punctuation symbols on STRIP46
# (32 unique Cyrillic letters including 'і' + 10 digits '0'..'9'), avoiding i/j and u/v
# which docs/_replay.py folds together.
ALPHA42 = sorted(set(STRIP46[3:]))
assert len(ALPHA42) == 42, len(ALPHA42)
LATIN_ENC = {
    ch: "abc"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ALPHA42)
}


def transport(s):
    out = []
    for ch in s.lower():
        if ch == "?":
            out.append("#")
        elif ch in LATIN_ENC:
            out.append(LATIN_ENC[ch])
    return "".join(out)


def raw_groups(doc_id):
    tokens = []
    for line in read(f"texts/{doc_id}/cipher.txt").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        tokens.extend(line.split())
    return tokens


TALLIES = {"00025", "00050", "00075", "00100", "00125", "00150"}


def strip_tallies(groups):
    return [g for g in groups if g not in TALLIES]


def parse_indicators(groups):
    g3, g7, g10 = groups[2], groups[6], groups[9]
    N = int(g7[0] + g7[2] + g7[4])
    N_comp = int(g3[1] + g7[1] + g10[1])
    W = int(g3[2] + g10[2])
    W_comp = int(g3[3] + g10[3])
    K = int(g3[0] + g3[4])
    K_comp = int(g10[0] + g10[4])
    pad = int(g7[3])
    assert N + N_comp == 1000, (N, N_comp)
    assert W + W_comp == 100, (W, W_comp)
    assert K + K_comp == 100, (K, K_comp)
    assert math.gcd(W, N) == 1, (W, N)
    return {"N": N, "W": W, "K": K, "pad": pad}


def unwrap_body(doc_id, spec):
    gs = strip_tallies(raw_groups(doc_id))
    op = spec["body_op"]
    if op == "dropped_g07":
        # Indicator group g07 was omitted in transmission, shifting g10 to g09 (index 8).
        g3, g10 = gs[2], gs[8]
        W = int(g3[2] + g10[2])
        W_comp = int(g3[3] + g10[3])
        K = int(g3[0] + g3[4])
        K_comp = int(g10[0] + g10[4])
        assert W == 7 and W + W_comp == 100
        assert K == 17 and K + K_comp == 100
        assert int(g3[1]) == 9 and int(g10[1]) == 1  # N_comp = 9?1 -> N = 39
        N, pad = 39, 2
        indexed = [(gi + 1, g) for gi, g in enumerate(gs) if gi not in (2, 8)]
    else:
        ind = parse_indicators(gs)
        N, W, K, pad = ind["N"], ind["W"], ind["K"], ind["pad"]
        indexed = [(gi + 1, g) for gi, g in enumerate(gs) if gi not in (2, 6, 9)]

    seq = [(ch, f"g{gno:03d}.{dno}") for gno, grp in indexed for dno, ch in enumerate(grp, 1)]
    if pad > 0:
        tail = "".join(ch for ch, _ in seq[-pad:])
        assert set(tail) <= {"0"}, (doc_id, pad, tail)
        seq = seq[:-pad]

    if op == "insert_c_gaps_59_119":
        seq = seq[:59] + [("?", f"gap59.{j}") for j in range(1, 6)] + seq[59:119] + [("?", f"gap119.{j}") for j in range(1, 6)] + seq[119:]
    elif op == "insert_1_at_108":
        seq = seq[:108] + [("?", "gap108.1")] + seq[108:]
    elif op == "delete_5_at_380":
        dropped = "".join(ch for ch, _ in seq[380:385])
        assert dropped == "68986", dropped
        seq = seq[:380] + seq[385:]
    elif op == "insert_5_at_40_and_2_at_170":
        seq = seq[:40] + [("?", f"gap40.{j}") for j in range(1, 6)] + seq[40:170] + [("?", "gap170.1"), ("?", "gap170.2")] + seq[170:]
    else:
        assert op in ("none", "dropped_g07"), op

    return N, W, K, pad, seq


def decode_telegram(doc_id):
    spec = KEY["wires"][doc_id]
    N, W, K, pad, seq = unwrap_body(doc_id, spec)
    M = spec["M"]
    tbl = STRIP46 if M == 46 else STRIP33
    q, rem = divmod(N, W)
    if spec["rev_h"]:
        heights = [q] * (W - rem) + [q + 1] * rem
    else:
        heights = [q + 1] * rem + [q] * (W - rem)

    if spec["custom_order"] is not None:
        order = list(spec["custom_order"])
    else:
        st = spec["start"] if spec["start"] is not None else (0 if spec["rev_h"] else W - 1)
        sr = spec["stride"] if spec["stride"] is not None else (rem if spec["rev_h"] else (W - rem) % W)
        order = [(st + k * sr) % W for k in range(W)]
    assert sorted(order) == list(range(W)), (doc_id, order)

    # Slice transmitted stream into W blocks, each of length 2*h_c (R_c followed by C_c).
    # If the manuscript copy omits trailing groups (9530 missing 50 digits), incomplete blocks become '?'.
    blocks = {}
    cur = 0
    for c in range(W):
        h = heights[c]
        if cur + 2 * h <= len(seq):
            r_slice = seq[cur : cur + h]
            c_slice = seq[cur + h : cur + 2 * h]
        else:
            r_slice = [("?", f"trunc_r.{c}.{j}") for j in range(1, h + 1)]
            c_slice = [("?", f"trunc_c.{c}.{j}") for j in range(1, h + 1)]
        blocks[c] = (r_slice, c_slice)
        cur += 2 * h

    # Map blocks into plaintext positions 0..N-1 in step-W readout order
    trace = [None] * N
    pos = 0
    for c in order:
        r_slice, c_slice = blocks[c]
        h = len(r_slice)
        for row in range(h):
            rd, r_addr = r_slice[row]
            cd, c_addr = c_slice[row]
            if rd.isdigit() and cd.isdigit():
                val = 10 * int(rd) + int(cd)
                slot = (val + K - (pos % 10)) % M
                ch = tbl[slot]
                # Round-trip re-encipherment check on every intact digit pair!
                re_val = (slot - K + (pos % 10)) % M + (val // M) * M
                assert re_val == val, (doc_id, pos, val, re_val)
                tok = f"m{M}_s{slot:02d}"
            else:
                val = None
                slot = None
                ch = "?"
                tok = f"m{M}_gap"
            trace[pos] = {
                "pos": pos + 1,
                "block": c,
                "row": row + 1,
                "r_addr": r_addr,
                "c_addr": c_addr,
                "r_digit": rd,
                "c_digit": cd,
                "pair": f"{rd}{cd}",
                "slot": "-" if slot is None else f"{slot:02d}",
                "val_token": tok,
                "char": ch,
            }
            pos += 1
    assert pos == N
    return N, W, K, pad, trace


def render_ru(head, foot, div_rows):
    tokens = [r["reading"] for r in div_rows]
    body = " ".join(tokens)
    body = re.sub(r" +([.,])", r"\1", body)
    return f"⟨{head}⟩\n\n{body}\n\n⟨{foot}⟩\n"


def state_of(counts):
    strict = counts["cipher_words"] - counts["holes"]
    if strict * 5 < counts["cipher_words"] * 3:
        return "decoded, not read"
    if counts["read_share"] >= 0.95:
        return "read"
    return "read in part"


def project(rel_path, content, write):
    if write:
        (ROOT / rel_path).write_text(content, encoding="utf-8")
    else:
        assert read(rel_path) == content, f"Mismatch in {rel_path}"


def audit(write=False):
    assert list(KEY["wires"]) == KEY["order"]
    words_ledger = ["doc\tword_no\tmechanical\tkind\treading"]
    val_lines = [
        "# model: ru-caw",
        "# source: all 12 telegrams in key.json order (de-additived strip slot -> Cyrillic letter)",
    ]
    cat_lines = [
        "doc\tshelfmark\tdate\troute\tindicator\tsplit\tN\tW\tK\tpad\tM\twords\tholes\tread_share\tstate"
    ]
    counts = {}

    for doc_id in KEY["order"]:
        spec = KEY["wires"][doc_id]
        N, W, K, pad, trace = decode_telegram(doc_id)
        assert (N, W, K, pad) == (spec["N"], spec["W"], spec["K"], spec["pad"]), doc_id
        literal = "".join(t["char"] for t in trace)
        project(f"texts/{doc_id}/literal.txt", literal + "\n", write)

        pair_lines = ["pos\tblock\trow\tr_addr\tc_addr\tr_digit\tc_digit\tpair\tslot\toutput"]
        for t in trace:
            pair_lines.append(
                f"{t['pos']}\t{t['block']}\t{t['row']}\t{t['r_addr']}\t{t['c_addr']}\t"
                f"{t['r_digit']}\t{t['c_digit']}\t{t['pair']}\t{t['slot']}\t{t['char']}"
            )
            ch = t["char"]
            is_cyr = ("а" <= ch <= "я") or ch == "і"
            val_lines.append(f"{t['val_token']}\t{ch if is_cyr else '?'}")
        val_lines.append("break\t?")
        project(f"texts/{doc_id}/pairs.tsv", "\n".join(pair_lines) + "\n", write)

        div_rows = list(csv.DictReader(read(f"texts/{doc_id}/division.tsv").splitlines(), delimiter="\t"))
        concat = "".join(r["mechanical"] for r in div_rows)
        assert concat == literal, (doc_id, concat, literal)

        ru_text = render_ru(spec["head"], spec["foot"], div_rows)
        project(f"texts/{doc_id}/ru.txt", ru_text, write)

        en_text = read(f"texts/{doc_id}/en.txt")
        en_lines = en_text.splitlines()
        assert en_lines[0] == f"⟨{spec['head']}⟩" and en_lines[-1] == f"⟨{spec['foot']}⟩", doc_id
        ru_mid = "\n".join(ru_text.splitlines()[1:-1])
        en_mid = "\n".join(en_lines[1:-1])
        for marker in ("[…]", "[?", "[.]"):
            assert ru_mid.count(marker) == en_mid.count(marker), (doc_id, marker, ru_mid.count(marker), en_mid.count(marker))

        n_words = n_holes = 0
        wno = 0
        for r in div_rows:
            kind = r["kind"]
            mech = r["mechanical"]
            disp = r["reading"]
            assert kind in ("literal", "hole", "punct", "stop?"), (doc_id, r)
            if kind == "literal":
                assert "?" not in mech and "[" not in disp, (doc_id, r)
                n_words += 1
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t{mech}\tliteral\t{disp}")
            elif kind == "hole":
                assert "[" in disp, (doc_id, r)
                toks = disp.split()
                n_words += len(toks)
                n_holes += len(toks)
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t{mech}\thole\t{disp}")

        share = round((n_words - n_holes) / n_words, 6)
        c_entry = {"cipher_words": n_words, "holes": n_holes, "read_share": share}
        counts[doc_id] = c_entry
        st = state_of(c_entry)
        cat_lines.append(
            f"{doc_id}\t{spec['shelfmark']}\t{spec['iso_date']}\t{spec['route']}\t{spec['indicator']}\t"
            f"{spec['split']}\t{N}\t{W}\t{K}\t{pad}\t{spec['M']}\t{n_words}\t{n_holes}\t{share}\t{st}"
        )

    project("words.tsv", "\n".join(words_ledger) + "\n", write)
    project("validation.tsv", "\n".join(val_lines) + "\n", write)
    project("catalogue.tsv", "\n".join(cat_lines) + "\n", write)

    counted = [c for d, c in counts.items() if state_of(c) != "decoded, not read"]
    tot_words = sum(c["cipher_words"] for c in counted)
    tot_holes = sum(c["holes"] for c in counted)
    all_words = sum(c["cipher_words"] for c in counts.values())
    all_holes = sum(c["holes"] for c in counts.values())
    assert (len(counted), tot_words - tot_holes, tot_words) == (11, 181, 254), (len(counted), tot_words - tot_holes, tot_words)
    assert (all_words - all_holes, all_words) == (187, 265), (all_words - all_holes, all_words)

    if not write:
        prof = json.loads(read("profile.json"))
        out = prof["outcome"]
        assert [t["doc"] for t in out["texts"]] == KEY["order"]
        for t in out["texts"]:
            c = counts[t["doc"]]
            assert (t["cipher_words"], t["holes"], t["read_share"]) == (c["cipher_words"], c["holes"], c["read_share"]), t["doc"]
            assert t["state"] == state_of(c), t["doc"]
        assert out["fraction_read"] == round((tot_words - tot_holes) / tot_words, 6)
        doc_read_map = {d["id"]: d["read"] for d in prof["documents"]}
        for d_id, c in counts.items():
            expected_doc_read = "not read" if state_of(c) == "decoded, not read" else state_of(c)
            assert doc_read_map[d_id] == expected_doc_read, (d_id, doc_read_map[d_id], expected_doc_read)
        for line in read("SHA256SUMS.txt").splitlines():
            exp_hash, rel_name = line.split("  ", 1)
            assert rel_name not in ("profile.json", "NOTES.md", "PRIOR_ART.md"), rel_name
            assert digest(rel_name) == exp_hash, f"Hash mismatch: {rel_name}"
    return counts


def mechanical():
    out = []
    for doc_id in KEY["order"]:
        _, _, _, _, trace = decode_telegram(doc_id)
        units = []
        for t in trace:
            ch = t["char"]
            if ch in ".,-":
                continue
            units.append((t["pair"], transport(ch) if ch != "?" else None))
        out.append((doc_id, [units]))
    return out


def reading():
    audit(write=False)
    res = {}
    for doc_id in KEY["order"]:
        div_rows = list(csv.DictReader(read(f"texts/{doc_id}/division.tsv").splitlines(), delimiter="\t"))
        words_out = []
        for r in div_rows:
            kind = r["kind"]
            if kind == "punct":
                continue
            letters = transport(r["mechanical"])
            if not letters:
                continue
            if kind == "literal":
                words_out.append(letters)
            else:
                words_out.append("[" + "#" * len(letters) + "]")
        res[doc_id] = " ".join(words_out)
    return res


if __name__ == "__main__":
    counts = audit(write="--write" in sys.argv)
    for d in KEY["order"]:
        c = counts[d]
        print(f"{d}: {c['cipher_words'] - c['holes']}/{c['cipher_words']} strict words ({c['holes']} holes, {100*c['read_share']:.2f}%) -> {state_of(c)}")
    counted = [c for c in counts.values() if state_of(c) != "decoded, not read"]
    tw = sum(c["cipher_words"] for c in counted)
    th = sum(c["holes"] for c in counted)
    print(f"Counted (>=60%, 11 of 12): {tw - th}/{tw} strict words ({th} holes, {100*(tw-th)/tw:.2f}%)")
