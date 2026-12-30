#!/usr/bin/env python3
"""bonanni1513 — Two cipher letters of Antonio Maria Bonanni from Piacenza to
Ser Giovanni da Poppi in Florence, 7 March and 6 June 1513 (ASF, MAP LXXII, docs. 130 and 140).

Run directly:
  python3 replay.py --check
  python3 replay.py --write

Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for the shared key-replay runner.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORDER = ["doc130", "doc140"]
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "texts/*/transcription.txt (from transcription.tsv)",
    "reading": "texts/*/reading.md (from words.tsv)",
}
EXCLUDED_FROM_SUMS = {"profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"}


def read(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8")


def digest(rel_path: str) -> str:
    data = (ROOT / rel_path).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def load_key():
    rows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    vmap, cmap, bmap, open_set = {}, {}, {}, set()
    for r in rows:
        k, s, v = r["kind"], r["sign"], r["value"]
        if k == "vowel":
            vmap[s] = v
        elif k == "base":
            cmap[s] = v
        elif k in ("bare", "word"):
            bmap[s] = v
        elif k == "open":
            assert v == "", r
            open_set.add(s)
        elif k == "blot":
            assert s == "BLOT" and v == "", r
    assert len(vmap) == 5 and len(cmap) == 13 and len(bmap) == 16 and len(open_set) == 10
    return vmap, cmap, bmap, open_set


VMAP, CMAP, BMAP, OPEN_SET = load_key()


def decode_token_str(tok: str):
    if "^" in tok:
        base, sup = tok.split("^", 1)
        if sup in VMAP and base in CMAP:
            return CMAP[base] + VMAP[sup], True
    if tok in BMAP:
        return BMAP[tok], True
    assert tok in OPEN_SET, f"Unknown token {tok!r}"
    return None, False


def parse_transcription(doc_id: str):
    lines_out = []
    units = []
    for line in read(f"texts/{doc_id}/transcription.txt").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        toks = s.split()
        lines_out.append(toks)
        for t in toks:
            val, ok = decode_token_str(t)
            units.append((t, val if ok else None))
    return lines_out, units


def expected_decryption(lines_toks) -> str:
    out = []
    for toks in lines_toks:
        buf = []
        for t in toks:
            val, ok = decode_token_str(t)
            buf.append(val if ok else f"[{t}]")
        out.append("".join(buf))
    return "\n".join(out) + "\n"


def audit(write: bool = False) -> dict:
    trows = [r for r in csv.DictReader(read("transcription.tsv").splitlines(), delimiter="\t") if r["kind"] == "cipher"]
    wrows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    by_doc_w = collections.defaultdict(list)
    for r in wrows:
        by_doc_w[r["doc"]].append(r)

    counts = {}
    all_holes = []
    for doc_id in ORDER:
        lines_toks, units = parse_transcription(doc_id)
        doc_trows = [r["token"] for r in trows if r["doc"] == doc_id]
        assert [u[0] for u in units] == doc_trows, f"transcription.txt != transcription.tsv on {doc_id}"
        assert read(f"texts/{doc_id}/decryption.txt") == expected_decryption(lines_toks), f"decryption.txt mismatch on {doc_id}"

        pos = 0
        exact_n = 0
        exact_toks = 0
        rd_words = []
        for idx, r in enumerate(by_doc_w[doc_id], 1):
            assert int(r["word_no"]) == idx, (doc_id, idx, r)
            cnt = int(r["token_count"])
            sub = units[pos:pos + cnt]
            pos += cnt
            assert " ".join(u[0] for u in sub) == r["tokens"], (doc_id, idx, sub, r)
            mech = "".join(u[1] if u[1] is not None else "?" for u in sub)
            assert r["mechanical"] == mech, (doc_id, idx, mech, r)
            if r["kind"] == "exact":
                assert "?" not in mech
                assert r["strict_reading"].lower() == mech.lower()
                assert "[" not in r["strict_reading"]
                exact_n += 1
                exact_toks += cnt
            elif r["kind"] == "hole":
                assert "[" in r["strict_reading"] and "]" in r["strict_reading"]
                all_holes.append(r)
            else:
                raise AssertionError(f"Unexpected kind: {r}")
            rd_words.append(r["strict_reading"])
        assert pos == len(units), (doc_id, pos, len(units))

        rd_lines = [
            ln.strip()
            for ln in read(f"texts/{doc_id}/reading.md").splitlines()
            if ln.strip() and not ln.startswith("#") and not ln.startswith("-") and not ln.startswith("<!--") and not ln.startswith("⟨")
        ]
        assert " ".join(rd_lines) == " ".join(rd_words), f"reading.md mismatch on {doc_id}"

        n_tot = len(by_doc_w[doc_id])
        counts[doc_id] = {
            "tokens": len(units),
            "distinct_tokens": len({u[0] for u in units}),
            "valued_tokens": sum(1 for _, v in units if v is not None),
            "exact_word_tokens": exact_toks,
            "cipher_words": n_tot,
            "exact_words": exact_n,
            "holes": n_tot - exact_n,
            "read_share": round(exact_n / n_tot, 6),
            "state": "read in part",
        }

    grows = list(csv.DictReader(read("gaps.tsv").splitlines(), delimiter="\t"))
    assert len(grows) == len(all_holes) == 12
    for gi, (gr, hr) in enumerate(zip(grows, all_holes), 1):
        assert int(gr["hole_no"]) == gi
        assert gr["doc"] == hr["doc"] and int(gr["word_no"]) == int(hr["word_no"])
        assert gr["tokens"] == hr["tokens"] and gr["mechanical"] == hr["mechanical"]
        assert gr["blocker"] in {"no-key-material", "too-short", "illegible", "needs-physical-access"}

    assert (counts["doc130"]["exact_words"], counts["doc130"]["cipher_words"], counts["doc130"]["tokens"]) == (29, 35, 84)
    assert (counts["doc140"]["exact_words"], counts["doc140"]["cipher_words"], counts["doc140"]["tokens"]) == (21, 27, 64)

    if not write:
        if (ROOT / "profile.json").exists():
            prof = json.loads(read("profile.json"))
            out = prof["outcome"]
            assert [t["doc"] for t in out["texts"]] == ORDER
            for t in out["texts"]:
                c = counts[t["doc"]]
                assert (t["cipher_words"], t["holes"], t["read_share"], t["state"]) == (
                    c["cipher_words"], c["holes"], c["read_share"], c["state"]
                ), (t, c)
                assert "reading_review" not in t
            assert out["fraction_read"] == round(50 / 62, 6)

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
    for doc_id in ORDER:
        _, units = parse_transcription(doc_id)
        out.append((doc_id, [units]))
    return out


def reading():
    audit(write=False)
    wrows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    by_doc = collections.defaultdict(list)
    for r in wrows:
        if r["strict_reading"] == "[...]":
            by_doc[r["doc"]].append("[" + "#" * len(r["mechanical"]) + "]")
        else:
            by_doc[r["doc"]].append(r["strict_reading"])
    return {doc_id: " ".join(by_doc[doc_id]) for doc_id in ORDER}


if __name__ == "__main__":
    write_mode = "--write" in sys.argv
    res = audit(write=write_mode)
    tot_ew = sum(c["exact_words"] for c in res.values())
    tot_cw = sum(c["cipher_words"] for c in res.values())
    tot_et = sum(c["exact_word_tokens"] for c in res.values())
    tot_tk = sum(c["tokens"] for c in res.values())
    for d_id in ORDER:
        c = res[d_id]
        print(
            f"{d_id}: strict words {c['exact_words']:2d}/{c['cipher_words']:2d} ({c['read_share']:.1%}) | "
            f"tokens in exact words {c['exact_word_tokens']:2d}/{c['tokens']:2d} | valued tokens {c['valued_tokens']:2d}/{c['tokens']:2d}"
        )
    print(f"bonanni1513 replay check: PASS ({tot_ew}/{tot_cw} strict words = {tot_ew/tot_cw:.1%}; {tot_et}/{tot_tk} signs in exact words = {tot_et/tot_tk:.1%})")
