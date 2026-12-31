#!/usr/bin/env python3
"""zarnica1920no3101 — six Soviet telegrams of May and June 1920 in the syllabic cipher "Zarnica", one key.
9582 is telegram no. 3101 (files in this folder; CAW-WBH I.301.8.653/4). no1 to no9 are the five telegrams in texts/
(CAW-WBH I.301.8.655/5, matched with the Polish Cipher Bureau's 1920 texts in I.301.8.649/6).

Run directly:
  python3 replay.py --check
  python3 replay.py --write

Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for docs/_replay.py.
"""

import collections
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIVE = ["no1", "no2", "no4", "no7", "no9"]   # texts/, groups of four digits
ORDER = ["9582"] + FIVE
ALPHA = "абвгдежзийклмнопрстуфхцчшщыьэюя"
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv (values from the interlinear or from another telegram; 36 and 71 rest on the typed text of no. 3101 and are not used)",
    "transcription": "transcription.txt; texts/*/transcription.txt",
    "reading": "reading.tsv; texts/*/reading.md (from words.tsv)",
}
EXCLUDED_FROM_SUMS = {"profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"}

# Bijective 2-letter ASCII transport for docs/_replay.py (avoiding j and v which _replay.py folds)
LATIN_ENC = {
    ch: "abc"[k // 16] + "abcdefghklmnopqr"[k % 16]
    for k, ch in enumerate(ALPHA)
}


def read(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8")


def digest(rel_path: str) -> str:
    data = (ROOT / rel_path).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def transport(s: str) -> str:
    out = []
    for ch in s:
        if ch == "?":
            out.append("#")
        elif ch in LATIN_ENC:
            out.append(LATIN_ENC[ch])
    return "".join(out)


def load_keys():
    krows = list(csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"))
    assert len(krows) == 100, len(krows)
    strict = {}
    full = {}
    seen_vals = set()
    for idx, r in enumerate(krows):
        p = r["pair"]
        assert p == f"{idx:02d}", r
        src = r["source"]
        val = " " if p == "85" else r["value"]
        if src != "open":
            assert val and val not in seen_vals, f"Duplicate or empty key value at {r}"
            seen_vals.add(val)
            full[p] = val
        else:
            assert p == "37" and r["value"] == "", r
        if src in ("interlinear", "other telegrams"):
            strict[p] = val
    assert len(strict) == 95 and len(full) == 99
    # For no. 3101 every value from another telegram counts, also 46 and 76; its own typed text (36, 71) does not.
    k3101 = {r["pair"]: full[r["pair"]] for r in krows if r["source"] not in ("typed text", "open")}
    assert len(k3101) == 97
    return strict, full, k3101


K_STRICT, K_FULL, K_3101 = load_keys()


def parse_3101():
    """Segments of digit pairs of no. 3101, five-digit groups; group 23098, sent twice running, is used once."""
    segs, prev = [""], None
    for line in read("transcription.txt").splitlines():
        if line.startswith("#"):
            continue
        for t in re.findall(r"<[^>]*>|\S+", line):
            if t[0] == "<":
                if segs[-1]:
                    segs.append("")
            elif not (t == prev == "23098"):
                segs[-1] += re.sub(r"[lf.]", "?", t)
                prev = t
    return [[s[i:i + 2] for i in range(0, len(s), 2)] for s in segs if s]


# word spaces of no. 3101 received with a wrong or broken figure: (segment, pair number) -> pair as received
DAMAGED_SPACES = {(1, 230): "95", (2, 36): "75", (3, 43): "86", (4, 43): "?5"}


def words_3101():
    """The 79 words of reading.tsv, each checked against the figures and the key: [(units, status, reading)]."""
    segs = parse_3101()
    rows = ["".join(K_3101.get(p, f"[{p}]") for p in s) for s in segs]
    assert "\n".join(rows) + "\n" == read("decryption.txt"), "decryption.txt mismatch on 9582"
    used = [set() for _ in segs]
    out = []
    rrows = list(csv.DictReader(read("reading.tsv").splitlines(), delimiter="\t"))
    for idx, r in enumerate(rrows, 1):
        assert int(r["no"]) == idx, r
        s, a, b = int(r["segment"]) - 1, int(r["pairs_from"]) - 1, int(r["pairs_to"])
        pairs = segs[s][a:b]
        used[s].update(range(a, b))
        assert " ".join(pairs) == r["received"], (idx, pairs, r)
        assert "".join(K_3101.get(p, f"[{p}]") for p in pairs) == r["key_output"], (idx, r)
        if r["status"] == "exact":
            # a broken pair at the very end of a segment stands after the word, not in it (words 43 and 68)
            while pairs[-1] not in K_3101:
                pairs = pairs[:-1]
            word = "".join(K_3101[p] for p in pairs)
            assert word == r["reading"].replace(" […]", ""), (idx, word, r)
        else:
            assert r["status"] == "hole" and "[" in r["reading"], (idx, r)
        out.append(([(p, K_3101[p].lower() if p in K_3101 else "?") for p in pairs], r["status"], r["reading"]))
    for s, seg in enumerate(segs):
        for i, p in enumerate(seg):
            assert i in used[s] or p == "85" or DAMAGED_SPACES.get((s + 1, i + 1)) == p, (s + 1, i + 1, p)
    return out


def parse_transcription(doc_id: str):
    text = read(f"texts/{doc_id}/transcription.txt")
    segs = [[]]
    groups = []
    non_space_units = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        for t in re.findall(r"<[^>]*>|\S+", s):
            if t.startswith("<"):
                if segs[-1]:
                    segs.append([])
            else:
                assert len(t) == 4, (doc_id, t)
                groups.append(t)
                segs[-1].append(t)
                for p in (t[:2], t[2:]):
                    if re.fullmatch(r"\d{2}", p):
                        if p == "85":
                            continue
                        elif p in K_STRICT:
                            non_space_units.append((p, K_STRICT[p].lower()))
                        else:
                            non_space_units.append((p, "?"))
                    else:
                        non_space_units.append((p, "?"))
    if not segs[-1]:
        segs.pop()
    return segs, groups, non_space_units


def expected_decryption(segs) -> str:
    lines = []
    for seg in segs:
        buf = []
        for g in seg:
            for p in (g[:2], g[2:]):
                if re.fullmatch(r"\d{2}", p):
                    if p == "85":
                        buf.append(" ")
                    elif p in K_STRICT:
                        buf.append(K_STRICT[p])
                    else:
                        buf.append(f"[{p}]")
                else:
                    buf.append("[..]")
        lines.append("".join(buf))
    return "\n".join(lines) + "\n"


def state_of(cipher_words: int, exact_a: int, read_b: int) -> str:
    if read_b * 5 < cipher_words * 3:
        return "decoded, not read"
    if exact_a / cipher_words >= 0.95:
        return "read"
    return "read in part"


def audit(write: bool = False) -> dict:
    wrows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    by_doc = collections.defaultdict(list)
    for r in wrows:
        by_doc[r["doc"]].append(r)

    counts = {}
    w3101 = words_3101()
    n = sum(st == "exact" for _, st, _ in w3101)
    assert (n, len(w3101)) == (56, 79), (n, len(w3101))
    counts["9582"] = {"cipher_words": 79, "exact_a": n, "holes_a": 79 - n, "share_a": round(n / 79, 6),
                      "read_b": None, "state": "read in part"}
    all_holes = []
    for doc_id in FIVE:
        segs, groups, units = parse_transcription(doc_id)
        exp_dec = expected_decryption(segs)
        assert read(f"texts/{doc_id}/decryption.txt") == exp_dec, f"decryption.txt mismatch on {doc_id}"

        pos = 0
        n_a = 0
        n_b = 0
        rd_tokens = []
        for idx, r in enumerate(by_doc[doc_id], 1):
            assert int(r["word_no"]) == idx, (doc_id, idx, r)
            u_cnt = int(r["unit_count"])
            sub = units[pos:pos + u_cnt]
            pos += u_cnt
            assert " ".join(x[0] for x in sub) == r["pairs"], (doc_id, idx, sub, r)
            mech = "".join(x[1] for x in sub)
            assert r["mechanical"] == mech, (doc_id, idx, mech, r)
            if r["kind"] == "exact":
                assert "?" not in mech, (doc_id, idx, mech)
                assert r["strict_reading"] == mech, (doc_id, idx, r)
                assert "[" not in r["strict_reading"], (doc_id, idx, r)
                assert r["contemp_status"] == "read", (doc_id, idx, r)
                n_a += 1
                n_b += 1
            elif r["kind"] == "hole":
                assert r["strict_reading"].startswith("[") and r["strict_reading"].endswith("]"), (doc_id, idx, r)
                if r["contemp_status"] == "read":
                    n_b += 1
                else:
                    assert r["contemp_status"] == "open", (doc_id, idx, r)
                all_holes.append(r)
            else:
                raise AssertionError(f"Unknown word kind: {r}")
            rd_tokens.append(r["strict_reading"])
        assert pos == len(units), (doc_id, pos, len(units))

        rd_lines = [
            ln.strip()
            for ln in read(f"texts/{doc_id}/reading.md").splitlines()
            if ln.strip() and not ln.startswith("#") and not ln.startswith("-") and not ln.startswith("⟨")
        ]
        assert " ".join(rd_lines) == " ".join(rd_tokens), f"reading.md mismatch on {doc_id}"

        tr_en = read(f"texts/{doc_id}/translation_en.md")
        assert not re.search(r"[А-Яа-яЁё]", tr_en), f"Untranslated Cyrillic in {doc_id}/translation_en.md"

        n_tot = len(by_doc[doc_id])
        counts[doc_id] = {
            "groups": len(groups),
            "distinct_groups": len(set(groups)),
            "cipher_words": n_tot,
            "exact_a": n_a,
            "holes_a": n_tot - n_a,
            "share_a": round(n_a / n_tot, 6),
            "read_b": n_b,
            "holes_b": n_tot - n_b,
            "share_b": round(n_b / n_tot, 6),
            "state": state_of(n_tot, n_a, n_b),
        }

    # Verify gaps.tsv matches all 136 strict holes
    grows = list(csv.DictReader(read("gaps.tsv").splitlines(), delimiter="\t"))
    assert len(grows) == len(all_holes) == 136, (len(grows), len(all_holes))
    for gi, (gr, hr) in enumerate(zip(grows, all_holes), 1):
        assert int(gr["hole_no"]) == gi
        assert gr["doc"] == hr["doc"] and int(gr["word_no"]) == int(hr["word_no"])
        assert gr["pairs"] == hr["pairs"] and gr["mechanical"] == hr["mechanical"]
        assert gr["blocker"] in {"illegible", "no-key-material", "needs-physical-access", "too-short"}

    # Verify conflicts.tsv: every non-strict conflict stays open in (b)!
    crows = list(csv.DictReader(read("conflicts.tsv").splitlines(), delimiter="\t"))
    w_lookup = {(r["doc"], int(r["word_no"])): r for r in wrows}
    for ci, cr in enumerate(crows, 1):
        assert int(cr["conflict_no"]) == ci
        wr = w_lookup[(cr["doc"], int(cr["word_no"]))]
        assert cr["pairs"] == wr["pairs"]
        if wr["kind"] == "hole":
            assert wr["contemp_status"] == "open", f"Conflicting hole must stay open in (b): {cr}"

    assert (counts["no1"]["exact_a"], counts["no1"]["read_b"], counts["no1"]["cipher_words"]) == (40, 40, 55)
    assert (counts["no2"]["exact_a"], counts["no2"]["read_b"], counts["no2"]["cipher_words"]) == (20, 20, 25)
    assert (counts["no4"]["exact_a"], counts["no4"]["read_b"], counts["no4"]["cipher_words"]) == (115, 123, 146)
    assert (counts["no7"]["exact_a"], counts["no7"]["read_b"], counts["no7"]["cipher_words"]) == (23, 23, 24)
    assert (counts["no9"]["exact_a"], counts["no9"]["read_b"], counts["no9"]["cipher_words"]) == (217, 218, 301)

    if not write:
        if (ROOT / "profile.json").exists():
            prof = json.loads(read("profile.json"))
            out = prof["outcome"]
            assert [t["doc"] for t in out["texts"]] == ORDER
            for t in out["texts"]:
                c = counts[t["doc"]]
                assert (t["cipher_words"], t["holes"], t["read_share"], t["state"]) == (
                    c["cipher_words"], c["holes_a"], c["share_a"], c["state"]
                ), (t, c)
            tot_a = sum(c["exact_a"] for c in counts.values())
            tot_w = sum(c["cipher_words"] for c in counts.values())
            assert (tot_a, tot_w) == (471, 630)
            assert out["fraction_read"] == round(tot_a / tot_w, 6)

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
                if f.is_file() and "__pycache__" not in f.parts and f.name not in ("replay.tsv", "replay.json"):
                    rel = f.relative_to(ROOT).as_posix()
                    if rel not in EXCLUDED_FROM_SUMS:
                        assert rel in seen, f"Unlisted file missing from SHA256SUMS.txt: {rel}"
    else:
        sum_lines = []
        for f in sorted(ROOT.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.name not in ("replay.tsv", "replay.json"):
                rel = f.relative_to(ROOT).as_posix()
                if rel not in EXCLUDED_FROM_SUMS:
                    sum_lines.append(f"{digest(rel)}  {rel}")
        (ROOT / "SHA256SUMS.txt").write_bytes(("\n".join(sum_lines) + "\n").encode("utf-8"))

    return counts


def mechanical():
    out = [("9582", [[(p, transport(val)) for units, _, _ in words_3101() for p, val in units]])]
    for doc_id in FIVE:
        _, _, units = parse_transcription(doc_id)
        m_units = [(p, transport(val)) for p, val in units]
        out.append((doc_id, [m_units]))
    return out


def hole(mech: str) -> str:
    return "[" + "".join("#" if ch == "?" else "#" * len(transport(ch)) for ch in mech) + "]"


def reading():
    audit(write=False)
    wrows = list(csv.DictReader(read("words.tsv").splitlines(), delimiter="\t"))
    by_doc = collections.defaultdict(list)
    for r in wrows:
        by_doc[r["doc"]].append(r)
    res = {"9582": " ".join(
        transport("".join(v for _, v in units)) if st == "exact" else hole("".join(v for _, v in units))
        for units, st, _ in words_3101())}
    for doc_id in FIVE:
        toks = []
        for r in by_doc[doc_id]:
            if r["kind"] == "exact":
                toks.append(transport(r["strict_reading"]))
            else:
                toks.append(hole(r["mechanical"]))
        res[doc_id] = " ".join(toks)
    return res


if __name__ == "__main__":
    write_mode = "--write" in sys.argv
    res = audit(write=write_mode)
    for d_id in ORDER:
        c = res[d_id]
        line = f"{d_id:4s}: (a) strict {c['exact_a']:3d}/{c['cipher_words']:3d} ({c['share_a']:.2%})"
        if c["read_b"] is not None:
            line += f" | (b) with the text of the time {c['read_b']:3d}/{c['cipher_words']:3d} ({c['share_b']:.2%})"
        print(line + f" -> {c['state']}")
    print("replay check: PASS (six telegrams, (a) strict 471/630 = 74.76%; the five in texts/: 415/551, (b) 424/551)")
