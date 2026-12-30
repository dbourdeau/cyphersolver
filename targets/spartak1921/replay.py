"""spartak1921 (1921 SPARTAK Persian Red Army cipher, CAW-WBH I.301.8.660/8 pp. 55-78).
Run directly to verify all 7 telegrams, strict written-cell word counts, profile.json sync,
and SHA256SUMS.txt, or with --write to regenerate derived projections.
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
    "transcription": "texts/*/cipher.txt",
    "reading": "texts/*/division.tsv -> ru.txt",
}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def norm_ru(s):
    # The 1921 SPARTAK table omits й, ё, and ъ (encoding й as и and ё as е);
    # э is intentionally NOT folded to е so orthographic етого / екземплярах stay holes.
    return s.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь")


def load_key_grid():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(rows) == 100, len(rows)
    grid = [["" for _ in range(10)] for _ in range(10)]
    n_written = 0
    for r in rows:
        ri = int(r["row"]) - 1
        ci = int(r["col"]) - 1
        assert r["cell_id"] == f"r{ri}c{ci}", r
        val = r["value"]
        grid[ri][ci] = val
        if val:
            n_written += 1
    assert n_written == 87, n_written
    return grid


GRID = load_key_grid()
KEY = json.loads(read("key.json"))

# Bijective 2-letter Latin transport for the 30 Cyrillic letters in the 87 written cells
# (excluding i/j and u/v which docs/_replay.py folds).
ALPHA30 = sorted({ch for row in GRID for v in row for ch in norm_ru(v) if ch.isalpha()})
LATIN_ENC = {
    ch: "abc"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ALPHA30)
}


def transport(s):
    out = []
    for ch in norm_ru(s):
        if ch == "?":
            out.append("#")
        elif ch in LATIN_ENC:
            out.append(LATIN_ENC[ch])
    return "".join(out)


def raw_tokens(rel_path):
    toks = []
    for line in read(rel_path).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        toks.extend(line.split())
    return toks


def build_pair_map(row_key, col_key):
    assert len(row_key) == 10 and set(row_key) == set("0123456789"), row_key
    assert len(col_key) == 10 and set(col_key) == set("0123456789"), col_key
    val_map, cid_map = {}, {}
    for r in range(10):
        for c in range(10):
            p = row_key[r] + col_key[c]
            val_map[p] = GRID[r][c]
            cid_map[p] = f"r{r}c{c}"
    return val_map, cid_map


def decode_telegram(doc_id):
    spec = KEY["wires"][doc_id]
    toks = raw_tokens(f"texts/{doc_id}/cipher.txt")
    assert len(toks) == spec["total_tokens"], (doc_id, len(toks), spec["total_tokens"])
    hdr_n = spec["header_groups"]
    assert toks[:hdr_n] == spec["header_tokens"], (doc_id, toks[:hdr_n], spec["header_tokens"])
    body = toks[hdr_n:]

    val_map, cid_map = build_pair_map(spec["row_key"], spec["col_key"])
    trace = []
    pos = 0
    for seg in spec["segments"]:
        s, e = seg["start"], seg["end"]
        if seg["kind"] == "gap":
            pos += 1
            trace.append({
                "pos": pos, "seg_tokens": " ".join(body[s:e]), "pair": "--",
                "cell_id": "gap", "output": "?",
            })
            continue
        raw_d = "".join(body[s:e])
        assert raw_d.isdigit(), (doc_id, s, e, raw_d)
        pz = seg.get("pad_right_zeros", 0)
        if pz:
            assert raw_d.endswith("0" * pz), (doc_id, raw_d, pz)
            raw_d = raw_d[:-pz]
        sl = seg.get("skip_left", 0)
        sr = seg.get("skip_right", 0)
        if seg.get("gap_left"):
            pos += 1
            trace.append({"pos": pos, "seg_tokens": body[s], "pair": f"<{raw_d[:sl]}>", "cell_id": "gap", "output": "?"})
        core = raw_d[sl: len(raw_d) - sr if sr else len(raw_d)]
        assert len(core) % 2 == 0, (doc_id, len(core), core)
        for i in range(0, len(core), 2):
            p = core[i:i + 2]
            cid = cid_map[p]
            val = val_map[p]
            pos += 1
            trace.append({
                "pos": pos, "seg_tokens": f"b{s}..b{e-1}", "pair": p,
                "cell_id": cid, "output": val if val else "?",
            })
        if seg.get("gap_right"):
            pos += 1
            trace.append({"pos": pos, "seg_tokens": body[e - 1], "pair": f"<{raw_d[-sr:]}>", "cell_id": "gap", "output": "?"})
    return trace


def state_of(counts):
    strict = counts["cipher_words"] - counts["holes"]
    if strict * 5 < counts["cipher_words"] * 3:
        return "decoded, not read"
    if counts["read_share"] >= 0.95:
        return "read"
    return "read in part"


def project(rel_path, content, write):
    if write:
        (ROOT / rel_path).write_bytes(content.encode("utf-8"))
    else:
        assert read(rel_path) == content, f"Mismatch in {rel_path}"


def audit(write=False):
    assert list(KEY["wires"]) == KEY["order"]
    words_ledger = ["doc\tword_no\tcells\tmechanical\tkind\treading"]
    val_lines = [
        "# model: ru-caw",
        "# source: all 7 telegrams in key.json order (canonical 10x10 table cell rRcC -> Bureau written value)",
    ]
    cat_lines = ["doc\tshelfmark\tdate\troute\trow_key\tcol_key\ttokens\twords\tholes\tread_share\tstate"]
    counts = {}

    for doc_id in KEY["order"]:
        spec = KEY["wires"][doc_id]
        trace = decode_telegram(doc_id)
        literal = "".join(t["output"] for t in trace)
        project(f"texts/{doc_id}/literal.txt", literal + "\n", write)

        pair_lines = ["pos\tseg_tokens\tpair\tcell_id\toutput"]
        for t in trace:
            pair_lines.append(f"{t['pos']}\t{t['seg_tokens']}\t{t['pair']}\t{t['cell_id']}\t{t['output']}")
            if t["output"] != "?":
                val_lines.append(f"{t['cell_id']}\t{t['output']}")
        project(f"texts/{doc_id}/pairs.tsv", "\n".join(pair_lines) + "\n", write)

        div_rows = list(csv.DictReader(read(f"texts/{doc_id}/division.tsv").splitlines(), delimiter="\t"))
        assert "".join(r["mechanical"] for r in div_rows) == literal, f"Division mismatch in {doc_id}"

        ru_lines = [l for l in read(f"texts/{doc_id}/ru.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
        en_lines = [l for l in read(f"texts/{doc_id}/en.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
        assert ru_lines[0] == en_lines[0] and ru_lines[-1] == en_lines[-1], doc_id
        ru_body = "\n".join(ru_lines[1:-1]).strip()
        en_body = "\n".join(en_lines[1:-1]).strip()
        expected_ru = " ".join(r["reading"] for r in div_rows)
        assert ru_body == expected_ru, f"ru.txt mismatch in {doc_id}:\nGOT: {ru_body}\nEXP: {expected_ru}"
        assert not re.search(r"[А-Яа-яЁё]", en_body), f"Untranslated Cyrillic in {doc_id}/en.txt"
        for marker in ("[…]", "[?"):
            assert ru_body.count(marker) == en_body.count(marker), (doc_id, marker, ru_body.count(marker), en_body.count(marker))

        idx = 0
        n_words = n_holes = wno = 0
        for r in div_rows:
            nc = int(r["cells"])
            chunk = trace[idx:idx + nc]
            idx += nc
            kind = r["kind"]
            mech = r["mechanical"]
            disp = r["reading"]
            assert kind in ("literal", "hole", "clear", "missing"), (doc_id, r)
            if kind == "clear":
                assert nc == 0 and mech == ""
                continue
            if kind == "missing":
                assert nc == 0 and mech == "" and disp.startswith("[")
                n_words += 1
                n_holes += 1
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t0\t(missing)\thole\t{disp}")
                continue
            assert "".join(t["output"] for t in chunk) == mech, (doc_id, r)
            if kind == "literal":
                assert "?" not in mech and "[" not in disp, (doc_id, r)
                target_norm = "".join(c for c in norm_ru(disp) if c.isalpha())
                assert target_norm == mech, (doc_id, disp, target_norm, mech)
                n_words += 1
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t{nc}\t{mech}\tliteral\t{disp}")
            elif kind == "hole":
                assert disp.startswith("["), (doc_id, r)
                n_words += 1
                n_holes += 1
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t{nc}\t{mech}\thole\t{disp}")
        assert idx == len(trace), (doc_id, idx, len(trace))

        share = round((n_words - n_holes) / n_words, 6)
        c_entry = {"cipher_words": n_words, "holes": n_holes, "read_share": share}
        counts[doc_id] = c_entry
        st_label = state_of(c_entry)
        cat_lines.append(
            f"{doc_id}\t{spec['shelfmark']}\t{spec['iso_date']}\t{spec['route']}\t"
            f"{spec['row_key']}\t{spec['col_key']}\t{spec['total_tokens']}\t"
            f"{n_words}\t{n_holes}\t{share}\t{st_label}"
        )

    project("words.tsv", "\n".join(words_ledger) + "\n", write)
    project("validation.tsv", "\n".join(val_lines) + "\n", write)
    project("catalogue.tsv", "\n".join(cat_lines) + "\n", write)

    counted = [c for c in counts.values() if state_of(c) != "decoded, not read"]
    tot_words = sum(c["cipher_words"] for c in counted)
    tot_holes = sum(c["holes"] for c in counted)
    all_words = sum(c["cipher_words"] for c in counts.values())
    all_holes = sum(c["holes"] for c in counts.values())
    assert (len(counted), tot_words - tot_holes, tot_words) == (2, 45, 66), (len(counted), tot_words - tot_holes, tot_words)
    assert (all_words - all_holes, all_words) == (120, 245), (all_words - all_holes, all_words)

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
            st_l = state_of(c)
            expected_doc_read = "not read" if st_l == "decoded, not read" else st_l
            assert doc_read_map[d_id] == expected_doc_read, (d_id, doc_read_map[d_id], expected_doc_read)
        if (ROOT / "SHA256SUMS.txt").exists():
            for line in read("SHA256SUMS.txt").splitlines():
                exp_hash, rel_name = line.split("  ", 1)
                assert rel_name not in ("profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"), rel_name
                assert digest(rel_name) == exp_hash, f"Hash mismatch: {rel_name}"
    return counts


def mechanical():
    out = []
    for doc_id in KEY["order"]:
        trace = decode_telegram(doc_id)
        units = []
        for t in trace:
            if t["output"] == "?":
                units.append((t["cell_id"], None))
            else:
                units.append((t["cell_id"], transport(t["output"])))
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
            if kind in ("clear", "missing"):
                continue
            if kind == "literal":
                letters = transport("".join(c for c in r["reading"] if c.isalpha()))
                words_out.append(letters)
            else:
                mech = r["mechanical"]
                parts = []
                for ch in mech:
                    if ch == "?":
                        parts.append("#")
                    else:
                        parts.append("#" * len(transport(ch)))
                words_out.append("[" + "".join(parts) + "]")
        res[doc_id] = " ".join(words_out)
    return res


if __name__ == "__main__":
    counts = audit(write="--write" in sys.argv)
    for d_id in KEY["order"]:
        c = counts[d_id]
        st_l = state_of(c)
        print(f"{d_id:6s}: {c['cipher_words'] - c['holes']:3d}/{c['cipher_words']:3d} strict words ({c['holes']:2d} holes, {100*c['read_share']:5.2f}%) -> {st_l}")
    counted = [c for c in counts.values() if state_of(c) != "decoded, not read"]
    tw = sum(c["cipher_words"] for c in counted)
    th = sum(c["holes"] for c in counted)
    aw = sum(c["cipher_words"] for c in counts.values())
    ah = sum(c["holes"] for c in counts.values())
    print(f"Counted (>=60%, {len(counted)} of {len(counts)}): {tw - th}/{tw} strict words ({th} holes, {100*(tw-th)/tw:.2f}%)")
    print(f"All 7 wires combined: {aw - ah}/{aw} strict words ({ah} holes, {100*(aw-ah)/aw:.2f}%)")
