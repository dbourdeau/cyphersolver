#!/usr/bin/env python3
"""kharkov1921 — Collated Polish (CAW-WBH I.301.8.657/1) and American (NARA M316 roll 47)
receptions of catalogue 9594 and catalogue 9593, with Polish companions 657_1_p117 and 10644.

Run directly:
  python3 replay.py --check
  python3 replay.py --write

Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for docs/_replay.py.
"""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv and key.json",
    "transcription": "texts/*/transcription.txt (from collation.tsv for 9594 and 9593)",
    "reading": "texts/*/reading.md (from words.tsv)",
}
EXCLUDED_FROM_SUMS = {"profile.json", "NOTES.md", "PRIOR_ART.md", "README.md", "SHA256SUMS.txt"}


def read(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8")


def digest(rel_path: str) -> str:
    data = (ROOT / rel_path).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def load_key():
    kjson = json.loads(read("key.json"))
    krows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(krows) == 29, len(krows)
    strip = kjson["strip"]
    alpha = kjson["alphabet"]
    assert len(strip) == 29 and len(alpha) == 29
    m29 = {}
    weak_markers = set()
    weak_letters = set()
    for idx, r in enumerate(krows):
        assert int(r["row_r"]) == idx, r
        assert r["strip_pair"] == strip[idx], r
        assert r["letter"] == alpha[idx], r
        m29[r["opening_marker"]] = idx
        if r["marker_strength"] == "weak":
            weak_markers.add(r["opening_marker"])
        if r["letter_strength"] == "weak":
            weak_letters.add(r["letter"])
    assert len(m29) == 29 and not (set(m29) & set(strip))
    assert weak_markers == {"35"}, weak_markers
    assert weak_letters == {"ф", "щ"}, weak_letters
    return kjson, strip, alpha, {p: i for i, p in enumerate(strip)}, m29


KEY_JSON, STRIP, ALPHA, S_IDX, M29 = load_key()

# Bijective 2-letter ASCII transport for docs/_replay.py (avoiding j and v which _replay.py folds)
LATIN_ENC = {
    ch: "abc"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ALPHA)
}


def transport(s: str) -> str:
    out = []
    for ch in s:
        if ch == "?":
            out.append("#")
        elif ch in LATIN_ENC:
            out.append(LATIN_ENC[ch])
    return "".join(out)


def parse_groups(rel_path: str) -> list[str]:
    groups = []
    for line in read(rel_path).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        groups.extend(line.split())
    return groups


def extract_pairs_with_prov(groups: list[str], break_after: set[int] | None = None):
    """Strip-membership-only phase extraction (zero language model, zero marker labels).
    Splits contiguous 6-digit segments at non-6-digit tokens and at archival inline clear punctuation."""
    break_after = break_after or set()
    out, segs, cur = [], [], []
    for gi, g in enumerate(groups, 1):
        if len(g) == 6 and g.isdigit():
            cur.append((gi, g))
            if gi in break_after:
                segs.append(cur)
                cur = []
        else:
            if cur:
                segs.append(cur)
                cur = []
            segs.append([(gi, g)])
    if cur:
        segs.append(cur)

    for seg in segs:
        if len(seg) == 1 and (len(seg[0][1]) != 6 or not seg[0][1].isdigit()):
            gi, g = seg[0]
            out.append((gi, g, f"[{g}]"))
            continue
        ds = "".join(g for _, g in seg)
        g_prov = [(gi, g) for gi, g in seg for _ in range(6)]
        n2 = len(ds) // 2
        c0 = sum(1 for i in range(0, len(ds) - 1, 2) if ds[i:i + 2] in S_IDX)
        c1 = sum(1 for i in range(1, len(ds) - 1, 2) if ds[i:i + 2] in S_IDX)
        if max(c0, c1) / max(1, n2) >= 0.72 or len(ds) < 60:
            ph = 0 if c0 >= c1 else 1
            for i in range(ph, len(ds) - 1, 2):
                gi, g = g_prov[i]
                out.append((gi, g, ds[i:i + 2]))
        else:
            best = (max(c0, c1), 0 if c0 >= c1 else 1, len(ds))
            for ph_i in (0, 1):
                for k in range(12, len(ds) - 12, 6):
                    s1 = sum(1 for i in range(ph_i, k - 1, 2) if ds[i:i + 2] in S_IDX)
                    s2 = sum(1 for i in range(k + (1 - ph_i), len(ds) - 1, 2) if ds[i:i + 2] in S_IDX)
                    if s1 + s2 > best[0]:
                        best = (s1 + s2, ph_i, k)
            if best[2] < len(ds) and (best[0] - max(c0, c1)) / max(1, n2) >= 0.12:
                ph_i, k = best[1], best[2]
                for i in range(ph_i, k - 1, 2):
                    gi, g = g_prov[i]
                    out.append((gi, g, ds[i:i + 2]))
                gi_f, g_f = g_prov[k]
                out.append((gi_f, g_f, "[PHASE_FLIP]"))
                for i in range(k + (1 - ph_i), len(ds) - 1, 2):
                    gi, g = g_prov[i]
                    out.append((gi, g, ds[i:i + 2]))
            else:
                ph = 0 if c0 >= c1 else 1
                for i in range(ph, len(ds) - 1, 2):
                    gi, g = g_prov[i]
                    out.append((gi, g, ds[i:i + 2]))
    return out


def decode_telegram(doc_id: str) -> list[dict]:
    groups = parse_groups(f"texts/{doc_id}/transcription.txt")
    expected_len = KEY_JSON["telegrams"][doc_id]["cipher_groups"]
    assert len(groups) == expected_len, (doc_id, len(groups), expected_len)
    breaks = {int(k) for k in KEY_JSON.get("inline_clear_breaks", {}).get(doc_id, {})}
    pre_fillers = {
        (f["doc"], int(f["group_idx"]), f["pair"])
        for f in KEY_JSON["pre_clear_punctuation_fillers"]
    }
    cur_r = None
    trace = []
    pos = 0
    for gi, raw_g, tok in extract_pairs_with_prov(groups, breaks):
        pos += 1
        if tok == "[PHASE_FLIP]":
            trace.append({
                "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": "PHASE_FLIP",
                "kind": "phase_flip", "row_r": "" if cur_r is None else str(cur_r),
                "slot_id": "gap", "output": "?",
            })
        elif tok.startswith("["):
            trace.append({
                "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": tok,
                "kind": "damaged_group", "row_r": "" if cur_r is None else str(cur_r),
                "slot_id": "gap", "output": "?",
            })
        elif tok in M29:
            cur_r = M29[tok]
            trace.append({
                "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": tok,
                "kind": "marker", "row_r": str(cur_r),
                "slot_id": f"m{cur_r:02d}", "output": "",
            })
        elif tok in S_IDX:
            if cur_r is None:
                trace.append({
                    "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": tok,
                    "kind": "uninit", "row_r": "",
                    "slot_id": "gap", "output": "?",
                })
            else:
                slot = (S_IDX[tok] + cur_r) % 29
                trace.append({
                    "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": tok,
                    "kind": "letter", "row_r": str(cur_r),
                    "slot_id": f"s{slot:02d}", "output": ALPHA[slot],
                })
        elif (doc_id, gi, tok) in pre_fillers:
            trace.append({
                "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": tok,
                "kind": "filler", "row_r": "" if cur_r is None else str(cur_r),
                "slot_id": "null", "output": "",
            })
        else:
            trace.append({
                "pos": pos, "group_idx": gi, "raw_group": raw_g, "pair": tok,
                "kind": "unmapped", "row_r": "" if cur_r is None else str(cur_r),
                "slot_id": "gap", "output": "?",
            })
    return trace


# over 40%, but the text does not build whole sentences (README, read bar of 1 Jan 2027)
HELD = {"657_1_p117"}


def state_of(cipher_words: int, holes: int) -> str:
    exact = cipher_words - holes
    if exact * 5 < cipher_words * 2:
        return "decoded, not read"
    if exact / cipher_words >= 0.75:
        return "read"
    return "read in part"


def project(rel_path: str, content: str, write: bool) -> None:
    if write:
        (ROOT / rel_path).write_bytes(content.encode("utf-8"))
    else:
        assert read(rel_path) == content, f"Projection mismatch in {rel_path}"


def verify_collation() -> None:
    rows = list(csv.DictReader(read("collation.tsv").splitlines(), delimiter="\t"))
    for doc_id, exp_n, exp_a in (("9594", 597, 316), ("9593", 101, 71)):
        sub = [r for r in rows if r["doc"] == doc_id]
        assert len(sub) == exp_n, (doc_id, len(sub), exp_n)
        chosen = []
        a_figs = []
        for idx, r in enumerate(sub, 1):
            assert int(r["seq"]) == idx, (doc_id, idx, r)
            assert r["chosen"] in (r["figure_A"], r["figure_B"]), f"Invented figure in collation.tsv: {r}"
            chosen.append(r["chosen"])
            if r["figure_A"] != "-":
                a_figs.append(r["figure_A"])
        assert chosen == parse_groups(f"texts/{doc_id}/transcription.txt"), f"collation.tsv != transcription.txt for {doc_id}"
        assert len(a_figs) == exp_a and a_figs == parse_groups(f"texts/{doc_id}/witness_A_caw.txt"), f"witness_A mismatch for {doc_id}"
        assert len(parse_groups(f"texts/{doc_id}/witness_B_m316.txt")) == KEY_JSON["telegrams"][doc_id]["american_groups"]


def audit(write: bool = False) -> dict:
    verify_collation()
    order = KEY_JSON["order"]
    word_rows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    by_doc = {}
    for r in word_rows:
        by_doc.setdefault(r["doc"], []).append(r)

    val_lines = [
        "# model: ru-caw",
        "# source: all 4 telegrams in key.json order (collated 9594 and 9593 + 657_1_p117 and 10644; canonical strip slot s00..s28 -> Russian letter)",
    ]
    counts = {}

    for doc_id in order:
        trace = decode_telegram(doc_id)
        pair_lines = ["pos\tgroup_idx\traw_group\tpair\tkind\trow_r\tslot_id\toutput"]
        for t in trace:
            pair_lines.append(
                f"{t['pos']}\t{t['group_idx']}\t{t['raw_group']}\t{t['pair']}\t"
                f"{t['kind']}\t{t['row_r']}\t{t['slot_id']}\t{t['output']}"
            )
            if t["kind"] == "letter":
                val_lines.append(f"{t['slot_id']}\t{t['output']}")
            elif t["kind"] not in ("marker", "filler"):
                val_lines.append("?\t?")
        project(f"texts/{doc_id}/pairs.tsv", "\n".join(pair_lines) + "\n", write)

        non_markers = [t for t in trace if t["kind"] not in ("marker", "filler")]
        doc_words = by_doc[doc_id]
        pos_u = 0
        n_exact = 0
        n_holes = 0
        expected_tokens = []
        for idx, r in enumerate(doc_words, 1):
            assert int(r["word_no"]) == idx, (doc_id, idx, r)
            uc = int(r["unit_count"])
            chunk = non_markers[pos_u:pos_u + uc]
            pos_u += uc
            mech = "".join(u["output"] for u in chunk)
            assert mech == r["mechanical"], (doc_id, idx, mech, r["mechanical"])
            if r["kind"] == "exact":
                assert "?" not in mech, (doc_id, idx, mech)
                assert r["strict_reading"] == mech, (doc_id, idx, r)
                assert "[" not in r["strict_reading"], (doc_id, idx, r)
                n_exact += 1
            elif r["kind"] == "hole":
                assert r["strict_reading"].startswith("[") and r["strict_reading"].endswith("]"), (doc_id, idx, r)
                n_holes += 1
            else:
                raise AssertionError(f"Unknown word kind: {r}")
            expected_tokens.append(r["strict_reading"])
        assert pos_u == len(non_markers), (doc_id, pos_u, len(non_markers))

        rd_lines = [
            ln.strip()
            for ln in read(f"texts/{doc_id}/reading.md").splitlines()
            if ln.strip() and not ln.startswith("#") and not ln.startswith("-") and not ln.startswith("⟨")
        ]
        assert " ".join(rd_lines) == " ".join(expected_tokens), f"reading.md mismatch in {doc_id}"

        tr_text = read(f"texts/{doc_id}/translation_en.md")
        assert not re.search(r"[А-Яа-яЁё]", tr_text), f"Untranslated Cyrillic in {doc_id}/translation_en.md"

        total_w = n_exact + n_holes
        share = round(n_exact / total_w, 6)
        counts[doc_id] = {
            "cipher_words": total_w,
            "exact": n_exact,
            "holes": n_holes,
            "read_share": share,
            "state": "decoded, not read" if doc_id in HELD else state_of(total_w, n_holes),
        }

    project("validation.tsv", "\n".join(val_lines) + "\n", write)

    # Check exact collated counts
    assert (counts["9594"]["exact"], counts["9594"]["cipher_words"]) == (198, 253), counts["9594"]
    assert (counts["657_1_p117"]["exact"], counts["657_1_p117"]["cipher_words"]) == (50, 97), counts["657_1_p117"]
    assert (counts["9593"]["exact"], counts["9593"]["cipher_words"]) == (31, 43), counts["9593"]
    assert (counts["10644"]["exact"], counts["10644"]["cipher_words"]) == (10, 38), counts["10644"]

    # Check gaps.tsv matches all 55 holes of 9594 + 12 holes of 9593 = 67 holes
    gaps_rows = list(csv.DictReader(read("gaps.tsv").splitlines(), delimiter="\t"))
    holes_counted = [r for d in ("9594", "9593") for r in by_doc[d] if r["kind"] == "hole"]
    assert len(gaps_rows) == 67 and len(holes_counted) == 67, (len(gaps_rows), len(holes_counted))
    for gi, (gr, hr) in enumerate(zip(gaps_rows, holes_counted), 1):
        assert int(gr["hole_no"]) == gi
        assert gr["doc"] == hr["doc"]
        assert int(gr["word_no"]) == int(hr["word_no"])
        assert gr["mechanical"] == hr["mechanical"]
        assert gr["strict_reading"] == hr["strict_reading"]
        assert gr["blocker"] in {"illegible", "needs-physical-access", "no-key-material", "too-short"}

    if not write:
        prof = json.loads(read("profile.json"))
        out = prof["outcome"]
        assert [t["doc"] for t in out["texts"]] == order
        for t in out["texts"]:
            c = counts[t["doc"]]
            assert (t["cipher_words"], t["holes"], t["read_share"], t["state"]) == (
                c["cipher_words"], c["holes"], c["read_share"], c["state"]
            ), (t, c)
        counted = [c for c in counts.values() if c["state"] != "decoded, not read"]
        assert len(counted) == 2
        tot_exact = sum(c["exact"] for c in counted)
        tot_words = sum(c["cipher_words"] for c in counted)
        assert (tot_exact, tot_words) == (229, 296)
        assert out["fraction_read"] == round(tot_exact / tot_words, 6)

        doc_read = {d["id"]: d["read"] for d in prof["documents"]}
        for d_id, c in counts.items():
            exp_r = "not read" if c["state"] == "decoded, not read" else c["state"]
            assert doc_read[d_id] == exp_r, (d_id, doc_read[d_id], exp_r)

        if (ROOT / "SHA256SUMS.txt").exists():
            seen = set()
            for line in read("SHA256SUMS.txt").splitlines():
                if not line.strip():
                    continue
                exp_hash, rel_name = line.split("  ", 1)
                assert rel_name not in EXCLUDED_FROM_SUMS, f"Excluded file in SHA256SUMS.txt: {rel_name}"
                assert digest(rel_name) == exp_hash, f"SHA-256 mismatch on {rel_name}"
                seen.add(rel_name)
            for f in sorted(ROOT.rglob("*")):
                if f.is_file() and "__pycache__" not in f.parts:
                    rel = f.relative_to(ROOT).as_posix()
                    if rel not in EXCLUDED_FROM_SUMS:
                        assert rel in seen, f"Unlisted file missing from SHA256SUMS.txt: {rel}"
    else:
        sum_lines = []
        for f in sorted(ROOT.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                rel = f.relative_to(ROOT).as_posix()
                if rel not in EXCLUDED_FROM_SUMS:
                    sum_lines.append(f"{digest(rel)}  {rel}")
        (ROOT / "SHA256SUMS.txt").write_bytes(("\n".join(sum_lines) + "\n").encode("utf-8"))

    return counts


def mechanical():
    out = []
    for doc_id in KEY_JSON["order"]:
        trace = decode_telegram(doc_id)
        units = []
        for t in trace:
            if t["kind"] in ("marker", "filler"):
                continue
            units.append((t["slot_id"], transport(t["output"])))
        out.append((doc_id, [units]))
    return out


def reading():
    audit(write=False)
    word_rows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    by_doc = {}
    for r in word_rows:
        by_doc.setdefault(r["doc"], []).append(r)
    res = {}
    for doc_id in KEY_JSON["order"]:
        toks = []
        for r in by_doc[doc_id]:
            if r["kind"] == "exact":
                toks.append(transport(r["strict_reading"]))
            else:
                parts = ["#" if ch == "?" else "#" * len(transport(ch)) for ch in r["mechanical"]]
                toks.append("[" + "".join(parts) + "]")
        res[doc_id] = " ".join(toks)
    return res


if __name__ == "__main__":
    write_mode = "--write" in sys.argv
    res_counts = audit(write=write_mode)
    for d_id in KEY_JSON["order"]:
        c = res_counts[d_id]
        print(f"{d_id:11s}: {c['exact']:3d}/{c['cipher_words']:3d} ({c['read_share']:.2%}) -> {c['state']}")
    print("kharkov1921 replay check: PASS (counted reading total 229/296 = 77.36%)")
