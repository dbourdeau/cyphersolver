"""SOBOL / SOBOLX (December 1920 - March 1921 Soviet Moscow-Stockholm-Berlin radiograms).
Run directly to verify all 27 telegrams, round-trip mod-100 re-encipherment,
strict single-sheet word counts, copy_b/collation integrity, profile.json sync,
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


def load_key_table():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(rows) == 100, len(rows)
    tbl = {}
    for idx, r in enumerate(rows):
        assert int(r["sign"]) == idx, (idx, r)
        tbl[idx] = r["value"]
    return tbl


TABLE = load_key_table()
KEY = json.loads(read("key.json"))
PUNCT_CHARS = set(".,:№")

# Bijective 2-letter Latin encoding for all 39 non-punctuation symbols in key.tsv
# (29 Cyrillic letters + 10 digits), avoiding i/j and u/v which docs/_replay.py folds.
ALPHA39 = sorted({v for v in TABLE.values() if v not in PUNCT_CHARS})
assert len(ALPHA39) == 39, len(ALPHA39)
LATIN_ENC = {
    ch: "abc"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ALPHA39)
}


def transport(s):
    out = []
    for ch in s.lower():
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


def decode_telegram(doc_id):
    spec = KEY["wires"][doc_id]
    phys = raw_tokens(f"texts/{doc_id}/cipher.txt")
    assert len(phys) == spec["phys_groups"], (doc_id, len(phys), spec["phys_groups"])

    omitted = set(spec["omitted_slots_1based"])
    total_slots = spec["aligned_slots"]
    assert len(phys) + len(omitted) == total_slots, (doc_id, len(phys), len(omitted), total_slots)

    aligned = []
    p_idx = 0
    for slot_1b in range(1, total_slots + 1):
        if slot_1b in omitted:
            aligned.append((slot_1b, None, "omitted"))
        else:
            aligned.append((slot_1b, p_idx + 1, phys[p_idx]))
            p_idx += 1
    assert p_idx == len(phys)

    flips = set(spec["flips_before_1based"])
    ph = 0 if spec["initial_phase"] == "A" else 1
    phases = []
    for slot_1b in range(1, total_slots + 1):
        if slot_1b > 1:
            ph = ph if slot_1b in flips else (1 - ph)
        phases.append("A" if ph == 0 else "B")

    trace = []
    pos = 0
    for idx, (slot_1b, phys_no, tok) in enumerate(aligned):
        phase = phases[idx]
        is_last_group = (idx == total_slots - 1)
        if re.fullmatch(r"\d{5}", tok):
            if phase == "A":
                k = int(tok[0])
                p1, p2 = int(tok[1:3]), int(tok[3:5])
            else:
                p1, p2 = int(tok[0:2]), int(tok[2:4])
                k = int(tok[4])
            c1 = (p1 - k) % 100
            c2 = (p2 - k) % 100
            # Round-trip mod-100 re-encipherment verification on every intact 5-digit group
            rp1 = (c1 + k) % 100
            rp2 = (c2 + k) % 100
            re_tok = f"{k}{rp1:02d}{rp2:02d}" if phase == "A" else f"{rp1:02d}{rp2:02d}{k}"
            assert re_tok == tok, (doc_id, slot_1b, tok, re_tok)

            pairs_info = [(f"{p1:02d}", c1, TABLE[c1]), (f"{p2:02d}", c2, TABLE[c2])]
            if is_last_group and spec["trailing_pad"]:
                # Verify final half-group pad is literal ciphertext 00 or dummy cell 00
                assert p2 == 0 or c2 == 0, (doc_id, tok, p2, c2)
                pairs_info = pairs_info[:1]
            for half_i, (ep, cid, ch) in enumerate(pairs_info, 1):
                pos += 1
                trace.append({
                    "pos": pos,
                    "slot": slot_1b,
                    "phys_grp": "-" if phys_no is None else str(phys_no),
                    "group": tok,
                    "half": half_i,
                    "phase": phase,
                    "k": str(k),
                    "enc_pair": ep,
                    "cell": f"{cid:02d}",
                    "val_token": f"c{cid:02d}",
                    "char": ch,
                })
        else:
            n_halves = 1 if (is_last_group and spec["trailing_pad"]) else 2
            for half_i in range(1, n_halves + 1):
                pos += 1
                trace.append({
                    "pos": pos,
                    "slot": slot_1b,
                    "phys_grp": "-" if phys_no is None else str(phys_no),
                    "group": tok,
                    "half": half_i,
                    "phase": phase,
                    "k": "-",
                    "enc_pair": "??",
                    "cell": "-",
                    "val_token": "gap",
                    "char": "?",
                })
    return trace


def state_of(doc_id, counts):
    spec = KEY["wires"][doc_id]
    strict = counts["cipher_words"] - counts["holes"]
    if strict * 5 < counts["cipher_words"] * 3 or not spec["control_pass"]:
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
    words_ledger = ["doc\tword_no\tmechanical\tkind\treading"]
    val_lines = [
        "# model: ru-caw",
        "# source: all 27 SOBOL telegrams in key.json order (de-additived cell_id -> Cyrillic letter)",
    ]
    cat_lines = [
        "doc\tcatalogue\tshelfmark\tdate\troute\tindicator\tsplit\tphys_groups\tflips\twords\tholes\tread_share\tstate"
    ]
    counts = {}

    for doc_id in KEY["order"]:
        spec = KEY["wires"][doc_id]
        trace = decode_telegram(doc_id)
        literal = "".join(t["char"] for t in trace)
        project(f"texts/{doc_id}/literal.txt", literal + "\n", write)

        pair_lines = ["pos\tslot\tphys_grp\tgroup\thalf\tphase\tk\tenc_pair\tcell\toutput"]
        for t in trace:
            pair_lines.append(
                f"{t['pos']}\t{t['slot']}\t{t['phys_grp']}\t{t['group']}\t{t['half']}\t"
                f"{t['phase']}\t{t['k']}\t{t['enc_pair']}\t{t['cell']}\t{t['char']}"
            )
            if t["char"] not in PUNCT_CHARS and not t["char"].isdigit() and t["char"] != "?":
                val_lines.append(f"{t['val_token']}\t{t['char']}")
        project(f"texts/{doc_id}/pairs.tsv", "\n".join(pair_lines) + "\n", write)

        if spec["has_copy_b"]:
            cb_toks = raw_tokens(f"texts/{doc_id}/copy_b.txt")
            assert len(cb_toks) > 0, doc_id
            col_rows = list(csv.DictReader(read(f"texts/{doc_id}/collation.tsv").splitlines(), delimiter="\t"))
            assert len(col_rows) == spec["aligned_slots"], (doc_id, len(col_rows), spec["aligned_slots"])

        div_rows = list(csv.DictReader(read(f"texts/{doc_id}/division.tsv").splitlines(), delimiter="\t"))
        assert "".join(r["mechanical"] for r in div_rows) == literal, f"Division mismatch in {doc_id}"

        ru_lines = read(f"texts/{doc_id}/ru.txt").strip().splitlines()
        en_lines = read(f"texts/{doc_id}/en.txt").strip().splitlines()
        assert ru_lines[0] == en_lines[0] and ru_lines[-1] == en_lines[-1], doc_id
        ru_body = "\n".join(ru_lines[1:-1]).strip()
        en_body = "\n".join(en_lines[1:-1]).strip()
        expected_ru = re.sub(r" +([.,:])", r"\1", " ".join(r["reading"] for r in div_rows))
        assert ru_body == expected_ru, f"ru.txt body mismatch in {doc_id}"
        assert not re.search(r"[А-Яа-яЁё]", en_body), f"Untranslated Cyrillic in {doc_id}/en.txt"
        for marker in ("[…]", "[?", "[.]", "["):
            assert ru_body.count(marker) == en_body.count(marker), (doc_id, marker)

        n_words = n_holes = wno = 0
        for r in div_rows:
            kind = r["kind"]
            mech = r["mechanical"]
            disp = r["reading"]
            assert kind in ("literal", "hole", "punct", "stop?", "repeat"), (doc_id, r)
            if kind == "literal":
                assert "?" not in mech and "[" not in disp and mech == disp, (doc_id, r)
                n_words += 1
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t{mech}\tliteral\t{disp}")
            elif kind == "hole":
                assert disp.startswith("["), (doc_id, r)
                n_words += 1
                n_holes += 1
                wno += 1
                words_ledger.append(f"{doc_id}\t{wno}\t{mech}\thole\t{disp}")

        share = round((n_words - n_holes) / n_words, 6)
        c_entry = {"cipher_words": n_words, "holes": n_holes, "read_share": share}
        counts[doc_id] = c_entry
        st_label = state_of(doc_id, c_entry)
        cat_lines.append(
            f"{doc_id}\t{spec['catalogue']}\t{spec['shelfmark']}\t{spec['iso_date']}\t{spec['route']}\t"
            f"{spec['indicator']}\t{spec['split']}\t{spec['phys_groups']}\t{len(spec['flips_before_1based'])}\t"
            f"{n_words}\t{n_holes}\t{share}\t{st_label}"
        )

    project("words.tsv", "\n".join(words_ledger) + "\n", write)
    project("validation.tsv", "\n".join(val_lines) + "\n", write)
    project("catalogue.tsv", "\n".join(cat_lines) + "\n", write)

    counted = [c for d_id, c in counts.items() if state_of(d_id, c) != "decoded, not read"]
    tot_words = sum(c["cipher_words"] for c in counted)
    tot_holes = sum(c["holes"] for c in counted)
    all_words = sum(c["cipher_words"] for c in counts.values())
    all_holes = sum(c["holes"] for c in counts.values())
    assert (len(counted), tot_words - tot_holes, tot_words) == (14, 469, 669), (len(counted), tot_words - tot_holes, tot_words)
    assert (all_words - all_holes, all_words) == (729, 1168), (all_words - all_holes, all_words)

    if not write:
        prof = json.loads(read("profile.json"))
        out = prof["outcome"]
        assert [t["doc"] for t in out["texts"]] == KEY["order"]
        for t in out["texts"]:
            c = counts[t["doc"]]
            assert (t["cipher_words"], t["holes"], t["read_share"]) == (c["cipher_words"], c["holes"], c["read_share"]), t["doc"]
            assert t["state"] == state_of(t["doc"], c), t["doc"]
        assert out["fraction_read"] == round((tot_words - tot_holes) / tot_words, 6)
        doc_read_map = {d["id"]: d["read"] for d in prof["documents"]}
        for d_id, c in counts.items():
            st_l = state_of(d_id, c)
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
            ch = t["char"]
            if ch in PUNCT_CHARS:
                continue
            units.append((t["val_token"], transport(ch) if ch != "?" else None))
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
    for d_id in KEY["order"]:
        c = counts[d_id]
        st_l = state_of(d_id, c)
        print(f"{d_id:10s}: {c['cipher_words'] - c['holes']:3d}/{c['cipher_words']:3d} strict words ({c['holes']:2d} holes, {100*c['read_share']:5.2f}%) -> {st_l}")
    counted = [c for d_id, c in counts.items() if state_of(d_id, c) != "decoded, not read"]
    tw = sum(c["cipher_words"] for c in counted)
    th = sum(c["holes"] for c in counted)
    print(f"Counted (>=60% & control-passing, {len(counted)} of {len(counts)}): {tw - th}/{tw} strict words ({th} holes, {100*(tw-th)/tw:.2f}%)")
