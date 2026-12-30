"""proletarij1921 (Table 13130, May-June 1921 Odessa-Moscow-Sevastopol radiograms, Cat. 12057).
Run directly to verify all telegrams, strict word counts, profile.json sync,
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
    return s.lower().replace("ё", "е").replace("э", "е").replace("й", "и").replace("ъ", "ь")


def load_key_table():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(rows) == 100, len(rows)
    prim = {}
    all_vals = {}
    for idx, r in enumerate(rows):
        assert int(r["cell"]) == idx, (idx, r)
        c = f"{idx:02d}"
        prim[c] = r["primary"]
        all_vals[c] = [v for v in r["all_bureau_values"].split("|") if v]
    return prim, all_vals


PRIMARY, ALL_VALS = load_key_table()
KEY = json.loads(read("key.json"))

# Bijective 2-letter Latin encoding for 30 normalized Russian letters (excluding i/j and u/v folding)
ALPHA30 = sorted({ch for vs in ALL_VALS.values() for v in vs for ch in norm_ru(v) if ch.isalpha()})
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


POLYPHONY = {}
for _c, _vs in ALL_VALS.items():
    _p = PRIMARY[_c]
    if not _p:
        continue
    _tp = transport(_p)
    _alts = [transport(_v) for _v in _vs if _v != _p and len(transport(_v)) == len(_tp)]
    if _alts:
        POLYPHONY[f"c{_c}"] = _alts


def raw_tokens(rel_path):
    toks = []
    for line in read(rel_path).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        toks.extend(line.split())
    return toks


def unpack_token(tok):
    if tok.startswith("LACUNA_") or len(tok) != 5:
        return [(None, 1)]
    p1_i, p1_j = KEY["pair1"]
    p2_i, p2_j = KEY["pair2"]
    c1 = tok[p1_i] + tok[p1_j]
    c2 = tok[p2_i] + tok[p2_j]
    return [(c1 if c1.isdigit() else None, 1), (c2 if c2.isdigit() else None, 2)]


def decode_telegram(doc_id):
    spec = KEY["wires"][doc_id]
    toks = raw_tokens(f"texts/{doc_id}/cipher.txt")
    assert len(toks) == spec["total_tokens"], (doc_id, len(toks), spec["total_tokens"])
    ind_n = spec["indicator_count"]
    assert toks[:ind_n] == spec["indicator_tokens"], (doc_id, toks[:ind_n], spec["indicator_tokens"])
    body = toks[ind_n:]

    trace = []
    pos = 0
    for g_idx, tok in enumerate(body, 1):
        for cell, half_i in unpack_token(tok):
            pos += 1
            val = PRIMARY.get(cell, "") if cell is not None else ""
            if not val:
                trace.append({
                    "pos": pos,
                    "group_idx": g_idx,
                    "group": tok,
                    "half": half_i,
                    "cell": cell or "-",
                    "val_token": f"c{cell}" if cell is not None else "gap",
                    "output": "?",
                })
            else:
                trace.append({
                    "pos": pos,
                    "group_idx": g_idx,
                    "group": tok,
                    "half": half_i,
                    "cell": cell,
                    "val_token": f"c{cell}",
                    "output": val,
                })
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
        "# source: all telegrams in key.json order (extracted table cell -> Bureau primary value)",
    ]
    cat_lines = ["doc\tcatalogue\tshelfmark\tdate\troute\tindicator\tgroups\twords\tholes\tread_share\tstate"]
    counts = {}

    for doc_id in KEY["order"]:
        spec = KEY["wires"][doc_id]
        trace = decode_telegram(doc_id)
        literal = "".join(t["output"] for t in trace)
        project(f"texts/{doc_id}/literal.txt", literal + "\n", write)

        pair_lines = ["pos\tgroup_idx\tgroup\thalf\tcell\toutput"]
        for t in trace:
            pair_lines.append(f"{t['pos']}\t{t['group_idx']}\t{t['group']}\t{t['half']}\t{t['cell']}\t{t['output']}")
            val_lines.append(f"{t['val_token']}\t{t['output']}")
        project(f"texts/{doc_id}/pairs.tsv", "\n".join(pair_lines) + "\n", write)

        div_rows = list(csv.DictReader(read(f"texts/{doc_id}/division.tsv").splitlines(), delimiter="\t"))
        assert "".join(r["mechanical"] for r in div_rows) == literal, f"Division mismatch in {doc_id}"

        ru_lines = [l for l in read(f"texts/{doc_id}/ru.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
        en_lines = [l for l in read(f"texts/{doc_id}/en.txt").splitlines() if l.strip() and not l.lstrip().startswith("#")]
        assert ru_lines[0] == en_lines[0] and ru_lines[-1] == en_lines[-1], doc_id
        ru_body = "\n".join(ru_lines[1:-1]).strip()
        en_body = "\n".join(en_lines[1:-1]).strip()
        expected_ru = " ".join(r["reading"] for r in div_rows)
        assert ru_body == expected_ru, f"ru.txt body mismatch in {doc_id}:\nGOT: {ru_body}\nEXP: {expected_ru}"
        assert not re.search(r"[А-Яа-яЁё]", en_body), f"Untranslated Cyrillic in {doc_id}/en.txt"
        for marker in ("[…]", "[?", "[06]"):
            assert ru_body.count(marker) == en_body.count(marker), (doc_id, marker, ru_body.count(marker), en_body.count(marker))

        # Check every literal row matches Bureau key (allowing declared Bureau polyphony)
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
                # Verify norm_ru(disp letters) can be produced by Bureau cell values of chunk
                target_norm = "".join(c for c in norm_ru(disp) if c.isalpha())
                poss = [""]
                for t in chunk:
                    vs = [norm_ru(v) for v in ALL_VALS[t["cell"]]]
                    poss = [a + b for a in poss for b in vs]
                assert target_norm in poss, (doc_id, disp, target_norm, poss[:10])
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
            f"{doc_id}\t{spec['catalogue']}\t{spec['shelfmark']}\t{spec['iso_date']}\t{spec['route']}\t"
            f"{spec['indicator']}\t{spec['total_tokens']}\t{n_words}\t{n_holes}\t{share}\t{st_label}"
        )

    project("words.tsv", "\n".join(words_ledger) + "\n", write)
    project("validation.tsv", "\n".join(val_lines) + "\n", write)
    project("catalogue.tsv", "\n".join(cat_lines) + "\n", write)

    counted = [c for c in counts.values() if state_of(c) != "decoded, not read"]
    tot_words = sum(c["cipher_words"] for c in counted)
    tot_holes = sum(c["holes"] for c in counted)
    assert (len(counted), tot_words - tot_holes, tot_words) == (2, 30, 43), (len(counted), tot_words - tot_holes, tot_words)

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
                units.append((t["val_token"], None))
            else:
                units.append((t["val_token"], transport(t["output"])))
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
                # Emit exact-length '#' mask matching each mechanical cell's transport length (or 1 '#' per '?' cell)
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
        print(f"{d_id:10s}: {c['cipher_words'] - c['holes']:3d}/{c['cipher_words']:3d} strict words ({c['holes']:2d} holes, {100*c['read_share']:5.2f}%) -> {st_l}")
    counted = [c for c in counts.values() if state_of(c) != "decoded, not read"]
    tw = sum(c["cipher_words"] for c in counted)
    th = sum(c["holes"] for c in counted)
    print(f"Counted (>=60%, {len(counted)} of {len(counts)}): {tw - th}/{tw} strict words ({th} holes, {100*(tw-th)/tw:.2f}%)")
