#!/usr/bin/env python3
"""Self-contained stdlib-only mechanical and statistical verifier for targets/sforza1454 (catalogue 2945).

Checks:
1. Exact token counts, category totals, and programmatic Pass-1 vs Pass-2 position comparison
   across pass1_blind_transcription.txt (2,197 cipher positions), c201r_c201v_transcription.txt
   (2,198 cipher positions: 1,731 recto + 467 verso; 0 Pass-1 cipher positions dropped, +1 net
   on v.14 where Pass-1 clear `ad` became cipher `n28`), c201r_c201v_cipher_tokens.txt, and
   key_sforza1454.tsv (75 active key rows + `?` = 76 distinct token types).
2. Zero-edit line-by-line reproduction of c201r_c201v_decryption.md (all 85 lines r.01..v.33)
   plus exact literal replay of stageA_solver_key.txt on pass1_blind_transcription.txt.
3. Block-interleaved exhaustive `re.fullmatch` alignment between c201r_c201v_decryption.md and
   c201r_c201v_reading.md (preserving every alternating clear/cipher boundary; built-in mutation
   self-tests confirm both trailing truncation `altri -> alt` and clear-block relocation past
   `se non` fail immediately; exact 442/547 = 0.808 sure-word count and 83-span breakdown).
4. Non-tautological verification of 12 manuscript mid-word numeric-null witnesses across all 10
   mid-word-attested two-digit figures (12, 13, 15, 16, 18, 20, 24, 26, 28, 29 = 39 tokens),
   distinguishing them from the 6 boundary-only provisional figures (14, 17, 19, 23, 45, 46 = 12 tokens).
5. Leak-free 5-gram Italian statistical controls (1,000 shuffled keys + 1,000 shuffled streams)
   requiring a repository checkout (`targets/*/profile.json`, 336 distinct non-target Italian
   files, `sforza1454` excluded; pass `--skip-lm` when running standalone outside the repository),
   evaluating full c. 201r-v, post-Pass-2 c. 201v, and pre-Pass-2 stageA_solver_key.txt on Pass-1
   c. 201v, plus LM-floor and stream-shuffle rejection of constant-key ('e', 'a') controls.
"""
import collections
import json
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

ALPHA = "abcdefghilmnopqrstuxz"
AI = {c: i for i, c in enumerate(ALPHA)}
A = len(ALPHA)


def norm_it21(s: str) -> str:
    s = s.lower().replace("j", "i").replace("v", "u").replace("k", "c").replace("y", "i")
    return "".join(c for c in s if c in AI)


class JM5GramLM:
    """Jelinek-Mercer interpolated 5-gram character LM on the 21-letter Renaissance Italian alphabet."""

    def __init__(self, text: str):
        idx = [AI[c] for c in text]
        n = len(idx)
        self.c1 = [0] * A
        self.c2 = collections.Counter()
        self.c3 = collections.Counter()
        self.c4 = collections.Counter()
        self.c5 = collections.Counter()
        for i, x in enumerate(idx):
            self.c1[x] += 1
            if i >= 1:
                self.c2[(idx[i - 1], x)] += 1
            if i >= 2:
                self.c3[(idx[i - 2], idx[i - 1], x)] += 1
            if i >= 3:
                self.c4[(idx[i - 3], idx[i - 2], idx[i - 1], x)] += 1
            if i >= 4:
                self.c5[(idx[i - 4], idx[i - 3], idx[i - 2], idx[i - 1], x)] += 1
        self.n = n
        self.p1 = [(self.c1[x] + 1.0) / (n + A) for x in range(A)]
        self._cache: dict[tuple[int, int, int, int, int], float] = {}

    def logp_char(self, h4, h3, h2, h1, x) -> float:
        key = (h4, h3, h2, h1, x)
        v = self._cache.get(key)
        if v is not None:
            return v
        p = 0.05 * (1.0 / A) + 0.10 * self.p1[x]
        d1 = self.c1[h1]
        p2 = self.c2.get((h1, x), 0) / d1 if d1 else self.p1[x]
        p = 0.80 * p2 + 0.20 * p
        d2 = self.c2.get((h2, h1), 0)
        p3 = self.c3.get((h2, h1, x), 0) / d2 if d2 else p
        p = 0.75 * p3 + 0.25 * p
        d3 = self.c3.get((h3, h2, h1), 0)
        p4 = self.c4.get((h3, h2, h1, x), 0) / d3 if d3 else p
        p = 0.70 * p4 + 0.30 * p
        d4 = self.c4.get((h4, h3, h2, h1), 0)
        p5 = self.c5.get((h4, h3, h2, h1, x), 0) / d4 if d4 else p
        p = 0.65 * p5 + 0.35 * p
        v = math.log(p)
        self._cache[key] = v
        return v

    def score_per_char(self, plain_21: str) -> float:
        idx = [AI[c] for c in plain_21]
        if len(idx) < 5:
            return -5.0
        tot = 0.0
        for i in range(4, len(idx)):
            tot += self.logp_char(idx[i - 4], idx[i - 3], idx[i - 2], idx[i - 1], idx[i])
        return tot / (len(idx) - 4)


def load_leakfree_italian_corpus() -> tuple[str, int]:
    """Load distinct Italian reading files from other targets in the repo, strictly excluding sforza1454."""
    chunks = []
    seen_files: set[pathlib.Path] = set()
    targets_dir = ROOT / "targets"
    if targets_dir.is_dir():
        for prof_p in sorted(targets_dir.glob("*/profile.json")):
            if prof_p.parent.name == "sforza1454":
                continue
            try:
                prof = json.loads(prof_p.read_text(encoding="utf-8"))
            except Exception:
                continue
            year = 1600
            for d in prof.get("documents") or []:
                if isinstance(d.get("year"), int):
                    year = min(year, d["year"])
            for t in (prof.get("outcome") or {}).get("texts") or []:
                if t.get("language") != "it" or t.get("state") not in (None, "read", "read in part"):
                    continue
                rf = t.get("reading") or t.get("decryption")
                if isinstance(rf, list):
                    rf = rf[0] if rf else None
                if not rf:
                    continue
                fp = (prof_p.parent / str(rf)).resolve()
                if not fp.is_file() or fp in seen_files:
                    continue
                raw = re.sub(r"\[[^\]]*\]|\{[^}]*\}|<[^>]*>", " ", fp.read_text(encoding="utf-8", errors="ignore"))
                cleaned = norm_it21(raw)
                if len(cleaned) >= 200:
                    seen_files.add(fp)
                    w = 5 if year <= 1500 else 1
                    chunks.append(cleaned * w)
    if not chunks:
        raise RuntimeError(
            "Check 5 statistical suite requires a cyphersolver repository checkout with non-target Italian files "
            "under targets/*/profile.json (or pass --skip-lm to run standalone mechanical Checks 1-4 only)."
        )
    return "".join(chunks), len(seen_files)


PASS1_RENAME = {
    "o-": "a1", "Y": "a2", "7": "a3", "c": "a4",
    "-o": "f1", "r": "b1", "I=": "c1", "q": "d1", "n": "o4",
    "x": "e1", "v": "e2", "v.": "e3", "V8": "e4", "~o": "e5",
    "o+": "g1", "H": "g2", "w": "h1", "co": "con",
    "8": "i1", "^": "i2", "-p-": "i3", "f": "i4",
    "h": "l1", "A\\": "l2", "h+": "l3",
    "oo": "m1", "a0": "n1",
    "=": "o1", "C": "o2", "X0": "o3",
    "p-": "p1", "<>": "per",
    "T": "qu1", "V8=": "que1",
    "T_": "r1", "+": "r2",
    "-b": "s1", "y": "t1",
    "-c": "u1", "d+": "u2", "V": "u3",
    "-|": "x1", "q+": "z1",
    "q/": "ll", "Z_": "rr", "z": "ss", "tt": "tt",
    "P+": "et", "L": "como",
    "+o": "sav", "56": "fio", "55": "ven",
    "o#": "ent1", "9": "ent2",
    "#": "nul1", "/": "nul2", "<": "nul3", "p": "nul4",
    "?": "?",
}


def _map_p1_token(t: str) -> str:
    if len(t) == 2 and t[0] in "1234" and t[1].isdigit():
        return f"n{t}"
    return PASS1_RENAME[t]


def check_pass1_preservation(per_line_ctoks: dict[str, list[str]]) -> tuple[int, int, int, int]:
    """Verify position-by-position against pass1_blind_transcription.txt (140 recto + 36 verso = 176 edits, 0 drops)."""
    p1_lines = [
        ln for ln in (HERE / "pass1_blind_transcription.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    assert len(p1_lines) == 85
    p1_total = 0
    r_edits = 0
    v_edits = 0
    for ln in p1_lines:
        parts = [p.strip() for p in ln.split("|")]
        lid = parts[0]
        p1_toks = []
        for seg in parts[1:]:
            if seg.startswith("CIPHER:"):
                p1_toks.extend(seg[7:].strip().split())
        p1_total += len(p1_toks)
        p2_toks = per_line_ctoks.get(lid, [])
        if lid == "v.14":
            assert len(p1_toks) == 20 and len(p2_toks) == 21
            # Pass 1 had 6 tokens before clear 'ad' and 14 after; Pass 2 inserts 'n28' at index 6
            p1_mapped = [_map_p1_token(x) for x in p1_toks[:6]] + ["<CLEAR_AD>"] + [_map_p1_token(x) for x in p1_toks[6:]]
            line_ed = sum(1 for a, b in zip(p1_mapped, p2_toks) if a != b)
            v_edits += line_ed
        else:
            assert len(p1_toks) == len(p2_toks), f"Pass-1/Pass-2 length mismatch on {lid}: {len(p1_toks)} vs {len(p2_toks)}"
            p1_mapped = [_map_p1_token(x) for x in p1_toks]
            line_ed = sum(1 for a, b in zip(p1_mapped, p2_toks) if a != b)
            if lid.startswith("r."):
                r_edits += line_ed
            else:
                v_edits += line_ed
    assert p1_total == 2197
    assert r_edits == 140 and v_edits == 36, f"Edit count drift: recto={r_edits} (expected 140), verso={v_edits} (expected 36)"
    return p1_total, sum(len(v) for v in per_line_ctoks.values()), r_edits, v_edits


def check_stageA_replay():
    """Verify exact literal replay of saved pre-Pass-2 stageA_solver_key.txt on pass1_blind_transcription.txt."""
    sa_map = {}
    for ln in (HERE / "stageA_solver_key.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("KEY\t"):
            _, tok, ch, _ = ln.split("\t")
            sa_map[tok] = "" if ch == "_" else ch

    p1_lines = {}
    for ln in (HERE / "pass1_blind_transcription.txt").read_text(encoding="utf-8").splitlines():
        if re.match(r"^[rv]\.\d+\s*\|", ln):
            parts = [p.strip() for p in ln.split("|")]
            ctoks = []
            for seg in parts[1:]:
                if seg.startswith("CIPHER:"):
                    ctoks.extend(seg[7:].strip().split())
            p1_lines[parts[0]] = ctoks

    def dec_raw(toks):
        out = []
        for t in toks:
            if len(t) == 2 and t[0] in "1234" and t[1].isdigit():
                continue
            out.append(sa_map.get(t, ""))
        return "".join(out)

    v06_07 = dec_raw(p1_lines["v.06"] + p1_lines["v.07"])
    v11_12 = dec_raw(p1_lines["v.11"] + p1_lines["v.12"])
    v18 = dec_raw(p1_lines["v.18"])
    assert v06_07.startswith("nondemenoadestononuolemo"), f"Stage-A v.06-07 mismatch: {v06_07!r}"
    assert v11_12 == "autadminusunterzodesaualece", f"Stage-A v.11-12 mismatch: {v11_12!r}"
    assert v18 == "inmanolocoltelodascanarce", f"Stage-A v.18 mismatch: {v18!r}"

    v_p1_all = []
    for lid in sorted(k for k in p1_lines if k.startswith("v.")):
        v_p1_all.extend(p1_lines[lid])
    return sa_map, v_p1_all


def check_key_and_decryption():
    key_rows = {}
    tsv_lines = (HERE / "key_sforza1454.tsv").read_text(encoding="utf-8").splitlines()
    assert tsv_lines[0] == "token\tkind\tvalue\tcount_recto\tcount_verso\tcount_total\tglyph_description"
    for ln in tsv_lines[1:]:
        if not ln.strip():
            continue
        tok, kind, val, cr, cv, ct, desc = ln.split("\t")
        key_rows[tok] = {
            "kind": kind,
            "val": val,
            "cr": int(cr),
            "cv": int(cv),
            "ct": int(ct),
            "desc": desc,
        }

    by_kind = collections.Counter(v["kind"] for v in key_rows.values())
    assert len(key_rows) == 75
    assert by_kind == {"letter": 39, "null": 20, "nomenclator": 5, "double": 4, "word": 4, "digraph": 2, "trigraph": 1}
    assert len({v["val"] for v in key_rows.values() if v["kind"] == "letter"}) == 20
    num_null_toks = sum(v["ct"] for k, v in key_rows.items() if v["kind"] == "null" and k.startswith("n") and k[1:].isdigit())
    gr_null_toks = sum(v["ct"] for k, v in key_rows.items() if v["kind"] == "null" and not (k.startswith("n") and k[1:].isdigit()))
    assert num_null_toks == 51 and gr_null_toks == 16 and (num_null_toks + gr_null_toks) == 67

    trans_lines = [
        ln for ln in (HERE / "c201r_c201v_transcription.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    ctok_lines = [
        ln for ln in (HERE / "c201r_c201v_cipher_tokens.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    dec_lines = [
        ln for ln in (HERE / "c201r_c201v_decryption.md").read_text(encoding="utf-8").splitlines()
        if re.match(r"^[rv]\.\d+:\s", ln)
    ]
    assert len(trans_lines) == 85 and len(dec_lines) == 85

    rc = collections.Counter()
    vc = collections.Counter()
    extracted_ctok = []
    rebuilt_dec = []
    r_stream = []
    v_stream = []
    per_line_ctoks: dict[str, list[str]] = {}

    span_re = re.compile(r"⟨[^⟩]*⟩|\S+")
    for tln in trans_lines:
        lid, rest = tln.split(" ", 1)
        items = span_re.findall(rest)
        line_ctoks = []
        out_segs = []
        cur_cipher = []
        for it in items:
            if it.startswith("⟨") and it.endswith("⟩"):
                if cur_cipher:
                    out_segs.append("".join(cur_cipher))
                    cur_cipher = []
                out_segs.append(it)
            else:
                line_ctoks.append(it)
                if lid.startswith("r."):
                    rc[it] += 1
                    r_stream.append(it)
                else:
                    vc[it] += 1
                    v_stream.append(it)
                if it == "?":
                    cur_cipher.append("[?]")
                else:
                    assert it in key_rows, f"Unknown cipher token {it!r} on {lid}"
                    cur_cipher.append(key_rows[it]["val"])
        if cur_cipher:
            out_segs.append("".join(cur_cipher))
        if line_ctoks:
            extracted_ctok.append(f"{lid} {' '.join(line_ctoks)}")
            per_line_ctoks[lid] = line_ctoks
        rebuilt_dec.append(f"{lid}: {' '.join(out_segs)}")

    assert extracted_ctok == ctok_lines
    for a, b in zip(rebuilt_dec, dec_lines):
        assert a == b, f"Decryption mismatch:\n  rebuilt: {a}\n  file:    {b}"

    tot_c = rc + vc
    assert sum(rc.values()) == 1731 and sum(vc.values()) == 467 and sum(tot_c.values()) == 2198
    assert tot_c["?"] == 9
    for tok, info in key_rows.items():
        assert rc[tok] == info["cr"] and vc[tok] == info["cv"] and tot_c[tok] == info["ct"]
    assert set(tot_c.keys()) - {"?"} == set(key_rows.keys())
    return key_rows, per_line_ctoks, r_stream, v_stream


def _parse_alternating_blocks(s: str) -> list[tuple[str, str]]:
    """Parse text into coalesced alternating ('clear' | 'cipher', content) blocks."""
    raw_tokens = re.split(r"(⟨[^⟩]*⟩)", s)
    blocks: list[tuple[str, str]] = []
    for tok in raw_tokens:
        if not tok:
            continue
        if tok.startswith("⟨") and tok.endswith("⟩"):
            inner = tok[1:-1].strip()
            if blocks and blocks[-1][0] == "clear":
                prev = blocks[-1][1]
                joined = (prev[:-1] + inner) if prev.endswith("-") else (prev + " " + inner)
                blocks[-1] = ("clear", joined)
            else:
                blocks.append(("clear", inner))
        else:
            # Ignore pure whitespace/punctuation separators between adjacent clear spans
            has_content = bool(re.search(r"[A-Za-z\?]", re.sub(r"\[c\.\s*201[rv]\]", "", tok)))
            if not has_content:
                continue
            if blocks and blocks[-1][0] == "cipher":
                blocks[-1] = ("cipher", blocks[-1][1] + " " + tok)
            else:
                blocks.append(("cipher", tok))
    return blocks


def _fullmatch_reading_to_decryption(reading_txt: str, dec_lines_raw: list[str]) -> dict:
    """Exhaustively align every alternating clear and cipher block between decryption.md and reading.md."""
    assert "{" not in reading_txt and "}" not in reading_txt, "Signed braces prohibited in reading.md"
    body = re.sub(r"<!--.*?-->", " ", reading_txt, flags=re.S).split("## Reading", 1)[1]
    dec_joined = "\n".join(ln.split(": ", 1)[1] for ln in dec_lines_raw)

    dec_blocks = _parse_alternating_blocks(dec_joined)
    rd_blocks = _parse_alternating_blocks(body)
    if len(dec_blocks) != len(rd_blocks):
        raise AssertionError(f"Interleaved clear/cipher block count mismatch: dec={len(dec_blocks)} vs rd={len(rd_blocks)}")

    sure_words = 0
    hole_words = 0
    total_spans = 0
    nom_spans = 0
    nom_words = 0
    sized_spans = 0
    sized_words = 0
    other_spans = 0
    other_words = 0

    word_re = re.compile(r"[^\W\d_]+")
    sized_re = re.compile(r"^\[\.{3}\s+(\d+)\]$")
    nom_sentinel = {
        "[?Duca de Sauoia]": "1",
        "[?Fiorentini]": "2",
        "[?Venetiani]": "3",
    }

    for idx, ((dk, dv), (rk, rv)) in enumerate(zip(dec_blocks, rd_blocks)):
        if dk != rk:
            raise AssertionError(f"Block {idx} kind mismatch: dec={dk} vs rd={rk}")
        if dk == "clear":
            dn = re.sub(r"\s+", " ", dv).strip()
            rn = re.sub(r"\s+", " ", rv).strip()
            if dn != rn:
                raise AssertionError(f"Clear block {idx} mismatch:\n  dec: {dn}\n  rd:  {rn}")
        else:
            dec_marked = dv
            for k_lbl, s_dig in nom_sentinel.items():
                dec_marked = dec_marked.replace(k_lbl, s_dig)
            dec_marked = dec_marked.replace("[ent1]", "4").replace("[ent2]", "4").replace("[?]", "5")
            if "[" in dec_marked or "]" in dec_marked:
                raise AssertionError(f"Unexpected bracket in decryption block {idx}: {dec_marked}")
            dec_chars = re.sub(r"[^a-z1-5]", "", dec_marked.lower().replace("v", "u"))

            rd_clean = re.sub(r"\[c\.\s*201[rv]\]", " ", rv)
            parts = re.split(r"(\[(?:\?[^\]]*|\.{3}\s+\d+)\])", rd_clean)
            regex_pieces = []
            for part in parts:
                if not part:
                    continue
                if part.startswith("[") and part.endswith("]"):
                    total_spans += 1
                    m_sz = sized_re.match(part)
                    if m_sz:
                        nw = int(m_sz.group(1))
                        sized_spans += 1
                        sized_words += nw
                        pat_piece = "[a-z45]+?"
                    elif part in nom_sentinel:
                        w = word_re.findall(part)
                        nw = max(1, len(w))
                        nom_spans += 1
                        nom_words += nw
                        pat_piece = nom_sentinel[part]
                    else:
                        w = word_re.findall(part)
                        nw = max(1, len(w))
                        other_spans += 1
                        other_words += nw
                        pat_piece = "[a-z45]+?"
                    hole_words += nw
                    if pat_piece in ("1", "2", "3") or not regex_pieces or regex_pieces[-1] != pat_piece:
                        regex_pieces.append(pat_piece)
                else:
                    ws = word_re.findall(part)
                    for w in ws:
                        if not re.fullmatch(r"[A-Za-z]+", w):
                            raise AssertionError(f"Non-ASCII letter in sure cipher word {w!r}")
                    sure_words += len(ws)
                    lit = re.sub(r"[^a-z]", "", part.lower().replace("v", "u"))
                    if lit:
                        regex_pieces.append(re.escape(lit))
            pattern = "^" + "".join(regex_pieces) + "$"
            if not re.fullmatch(pattern, dec_chars):
                raise AssertionError(f"Cipher block {idx} exhaustive fullmatch FAILED")

    # 9 named contextual nomenclator brackets (`sav` x5, `fio` x2, `ven` x2) + 5 open nomenclator `[?]` (`ent1` x4, `ent2` x1)
    # = 14 nomenclator spans (24 words), 6 sized spans (17 words), and 63 residual single-bracket holes (64 words) = 83 spans (105 words).
    nomenclator_total_spans = nom_spans + 5
    nomenclator_total_words = nom_words + 5
    non_nom_other_spans = other_spans - 5
    non_nom_other_words = other_words - 5
    assert (total_spans, nomenclator_total_spans, nomenclator_total_words, sized_spans, sized_words, non_nom_other_spans, non_nom_other_words) == (
        83, 14, 24, 6, 17, 63, 64
    ), (
        f"Unexpected span breakdown: total={total_spans}, nom=({nomenclator_total_spans},{nomenclator_total_words}), "
        f"sized=({sized_spans},{sized_words}), other=({non_nom_other_spans},{non_nom_other_words})"
    )

    share = round(1.0 - hole_words / (sure_words + hole_words), 3)
    return {"words": sure_words, "holes": hole_words, "doubtful": 0, "share": share, "blocks": len(dec_blocks)}


def check_reading_alignment_and_score():
    reading_txt = (HERE / "c201r_c201v_reading.md").read_text(encoding="utf-8")
    dec_lines_raw = [
        ln for ln in (HERE / "c201r_c201v_decryption.md").read_text(encoding="utf-8").splitlines()
        if re.match(r"^[rv]\.\d+:\s", ln)
    ]
    res = _fullmatch_reading_to_decryption(reading_txt, dec_lines_raw)

    # Built-in mutation self-test 1: truncating final cipher word `altri` -> `alt` MUST fail!
    mut1 = reading_txt.replace("elatione de altri.", "elatione de alt.")
    assert mut1 != reading_txt
    try:
        _fullmatch_reading_to_decryption(mut1, dec_lines_raw)
    except AssertionError:
        pass
    else:
        raise AssertionError("Self-test 1 failed to reject trailing truncation (`altri` -> `alt`)!")

    # Built-in mutation self-test 2: relocating opening clear block past cipher `se non` MUST fail!
    mut2 = re.sub(r"(\[c\.\s*201r\]\s*)(⟨[^⟩]*⟩)\s*se non", r"\1se non \2", reading_txt, count=1)
    assert mut2 != reading_txt
    try:
        _fullmatch_reading_to_decryption(mut2, dec_lines_raw)
    except AssertionError:
        pass
    else:
        raise AssertionError("Self-test 2 failed to reject relocating opening clear passage past `se non`!")

    # Built-in mutation self-test 3: non-ASCII suffix (`signali` -> `signalié`) MUST fail!
    mut3 = reading_txt.replace("a signali e", "a signalié e", 1)
    assert mut3 != reading_txt
    try:
        _fullmatch_reading_to_decryption(mut3, dec_lines_raw)
    except AssertionError:
        pass
    else:
        raise AssertionError("Self-test 3 failed to reject non-ASCII sure word (`signalié`)!")

    # Built-in mutation self-test 4: swapping `[?questo]` and `[?Fiorentini]` MUST fail!
    mut4 = reading_txt.replace("[?questo]", "__TMP__", 1).replace("[?Fiorentini]", "[?questo]", 1).replace("__TMP__", "[?Fiorentini]", 1)
    assert mut4 != reading_txt
    try:
        _fullmatch_reading_to_decryption(mut4, dec_lines_raw)
    except AssertionError:
        pass
    else:
        raise AssertionError("Self-test 4 failed to reject swapping `[?questo]` with `[?Fiorentini]`!")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    assert res["words"] == 442 and res["holes"] == 105 and res["share"] == 0.808
    assert res["share"] == prof["outcome"]["fraction_read"]

    try:
        import numpy  # noqa: F401
        v10_path = ROOT / "research" / "reading_audit"
        if (v10_path / "v10_relabel.py").is_file():
            sys.path.insert(0, str(v10_path))
            sys.path.insert(0, str(ROOT / "docs"))
            import v10_relabel as v10  # type: ignore
            m = v10.measure_text(reading_txt, v10.declaration(reading_txt))
            assert m["words"] == res["words"] and m["holes"] == res["holes"] and m["share"] == res["share"]
    except ImportError:
        pass
    return res


def check_midword_nulls(key_rows, per_line_ctoks: dict[str, list[str]]):
    """Verify 12 concrete mid-word numeric-null witnesses across all 10 mid-word-attested figures."""
    witnesses = [
        ("r.02 no<20>n", per_line_ctoks["r.02"], ["n1", "o2", "n20", "n1"], {"n20"}, "non"),
        ("r.05 a<13>ltra", per_line_ctoks["r.05"], ["a2", "n13", "l1", "t1", "r1", "a1"], {"n13"}, "altra"),
        ("r.05 n<16>on", per_line_ctoks["r.05"], ["n1", "n16", "o3", "n1"], {"n16"}, "non"),
        ("r.10 laqua<13>le", per_line_ctoks["r.10"], ["l1", "a1", "qu1", "a2", "n13", "l1", "e3"], {"n13"}, "laquale"),
        ("r.16 o<29>b<15>ligarano", per_line_ctoks["r.16"], ["o3", "n29", "b1", "n15", "l1", "i2", "g2", "a1", "r1", "a2", "n1", "o1"], {"n29", "n15"}, "obligarano"),
        ("r.16 al<16>tri", per_line_ctoks["r.16"], ["a1", "l1", "n16", "t1", "r1", "i3"], {"n16"}, "altri"),
        ("r.19 i<24>n", per_line_ctoks["r.19"], ["i1", "n24", "n1"], {"n24"}, "in"),
        ("r.29 no<26>n", per_line_ctoks["r.29"], ["n1", "o2", "n26", "n1"], {"n26"}, "non"),
        ("r.51 c<29>he", per_line_ctoks["r.51"], ["c1", "n29", "h1", "e2"], {"n29"}, "che"),
        ("v.06-07 n<12>ondemeno", per_line_ctoks["v.06"] + per_line_ctoks["v.07"], ["n1", "n12", "o1", "n1", "d1", "e1", "m1", "e2", "n1", "o2"], {"n12"}, "nondemeno"),
        ("v.07 no<15><18><12>n", per_line_ctoks["v.07"], ["n1", "o2", "n15", "n18", "n12", "n1"], {"n15", "n18", "n12"}, "non"),
        ("v.14 tene<28><15>ndo", per_line_ctoks["v.14"], ["t1", "e1", "n1", "e1", "n28", "n15", "n1", "d1", "o2"], {"n28", "n15"}, "tenendo"),
    ]
    figures_attested = set()
    for label, line_toks, pat, num_set, expected_word in witnesses:
        k = len(pat)
        for i in range(len(line_toks) - k + 1):
            if line_toks[i : i + k] == pat:
                flanking = []
                for t in pat:
                    if t in num_set:
                        figures_attested.add(t)
                    else:
                        assert key_rows[t]["kind"] in ("letter", "digraph")
                        flanking.append(key_rows[t]["val"])
                assert "".join(flanking) == expected_word, f"{label}: flanking gave {''.join(flanking)!r}"
                break
        else:
            raise AssertionError(f"Mid-word null witness not found on its manuscript line: {label}")

    expected_mid = {"n12", "n13", "n15", "n16", "n18", "n20", "n24", "n26", "n28", "n29"}
    expected_bnd = {"n14", "n17", "n19", "n23", "n45", "n46"}
    assert figures_attested == expected_mid
    mid_toks = sum(key_rows[t]["ct"] for t in expected_mid)
    bnd_toks = sum(key_rows[t]["ct"] for t in expected_bnd)
    assert mid_toks == 39 and bnd_toks == 12
    return len(witnesses), len(figures_attested), mid_toks, len(expected_bnd), bnd_toks


def run_permutation_suite(lm: JM5GramLM, stream: list[str], key_map: dict[str, str], n_trials: int = 1000, seed: int = 1454):
    phonetic_toks = sorted(t for t, v in key_map.items() if v and not v.startswith("["))
    f_stream = [t for t in stream if t in key_map and key_map[t] and not key_map[t].startswith("[")]

    def decode_21(toks, kmap):
        return norm_it21("".join(kmap[t] for t in toks))

    real_plain = decode_21(f_stream, key_map)
    real_score = lm.score_per_char(real_plain)

    rng = random.Random(seed)
    vals = [key_map[t] for t in phonetic_toks]
    key_scores = []
    for _ in range(n_trials):
        s_vals = vals[:]
        rng.shuffle(s_vals)
        s_map = dict(zip(phonetic_toks, s_vals))
        key_scores.append(lm.score_per_char(decode_21(f_stream, s_map)))

    stream_scores = []
    for _ in range(n_trials):
        s_toks = f_stream[:]
        rng.shuffle(s_toks)
        stream_scores.append(lm.score_per_char(decode_21(s_toks, key_map)))

    def stats(arr):
        m = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - m) ** 2 for x in arr) / len(arr))
        z = (real_score - m) / sd if sd > 1e-12 else 0.0
        p = (sum(1 for x in arr if x >= real_score) + 1) / (len(arr) + 1)
        return m, sd, max(arr), z, p

    return {
        "tokens": len(f_stream),
        "chars": len(real_plain),
        "score": real_score,
        "shuffled_keys": stats(key_scores),
        "shuffled_streams": stats(stream_scores),
    }


def passes_statistical_gate(res: dict, min_score: float = -3.10, min_zk: float = 3.0, min_zs: float = 8.0) -> bool:
    kz, kp = res["shuffled_keys"][3], res["shuffled_keys"][4]
    sz = res["shuffled_streams"][3]
    return res["score"] >= min_score and kz >= min_zk and sz >= min_zs and kp <= 0.005


def main():
    const_char = "e" if "--test-constant-e" in sys.argv else ("a" if "--test-constant-a" in sys.argv else None)
    skip_lm = "--skip-lm" in sys.argv

    key_rows, per_line_ctoks, r_stream, v_stream = check_key_and_decryption()
    p1_tot, p2_tot, r_ed, v_ed = check_pass1_preservation(per_line_ctoks)
    # Built-in mutation self-test 5: moving r.50 `nul1` to end of line MUST fail Pass-1 preservation!
    bad_ctoks = dict(per_line_ctoks)
    r50 = bad_ctoks["r.50"][:]
    r50.remove("nul1")
    r50.append("nul1")
    bad_ctoks["r.50"] = r50
    try:
        check_pass1_preservation(bad_ctoks)
    except AssertionError:
        pass
    else:
        raise AssertionError("Self-test 5 failed to reject relocating `nul1` on r.50!")

    sa_map, v_p1_raw_stream = check_stageA_replay()
    m_v10 = check_reading_alignment_and_score()
    n_wit, n_mid_figs, mid_toks, n_bnd_figs, bnd_toks = check_midword_nulls(key_rows, per_line_ctoks)

    if skip_lm and const_char is None:
        print("=== targets/sforza1454 mechanical verification (--skip-lm) ===")
        print(f"1. Key & Pass-1->Pass-2 check: {p1_tot} Pass-1 -> {p2_tot} Pass-2 tokens ({r_ed}+{v_ed}={r_ed+v_ed} edits, 0 Pass-1 drops, +1 at v.14); 75 key rows + `?` — OK")
        print("2. Literal decryption (85/85 lines) & stageA_solver_key.txt exact replay — OK")
        print(f"3. Interleaved block fullmatch ({m_v10['blocks']} blocks, 5 mutation self-tests): {m_v10['words']}/{m_v10['words']+m_v10['holes']} = {m_v10['share']:.3f} — OK")
        print(f"4. Numeric nulls: {n_wit} mid-word witnesses across {n_mid_figs} figures ({mid_toks} tokens) + {n_bnd_figs} provisional boundary figures ({bnd_toks} tokens) — OK")
        print("OVERALL VERDICT: PASS (mechanical checks)")
        return

    corpus_txt, n_distinct_files = load_leakfree_italian_corpus()
    lm = JM5GramLM(corpus_txt)
    base_map = {t: info["val"] for t, info in key_rows.items()}

    if const_char is not None:
        test_map = {t: (const_char if v and not v.startswith("[") else v) for t, v in base_map.items()}
        res = run_permutation_suite(lm, r_stream + v_stream, test_map, n_trials=200, seed=1454)
        ok = passes_statistical_gate(res)
        print(
            f"Constant-{const_char!r} negative control: score={res['score']:.4f} (min -3.10), "
            f"z_keys={res['shuffled_keys'][3]:+.2f}, z_streams={res['shuffled_streams'][3]:+.2f} -> "
            f"{'UNEXPECTED PASS' if ok else 'REJECTED'}"
        )
        sys.exit(0 if ok else 1)

    for bad_ch in ("e", "a"):
        bad_map = {t: (bad_ch if v and not v.startswith("[") else v) for t, v in base_map.items()}
        bad_res = run_permutation_suite(lm, r_stream + v_stream, bad_map, n_trials=100, seed=99)
        assert not passes_statistical_gate(bad_res), f"Constant-{bad_ch!r} key unexpectedly passed gate!"

    recto_only_map = {t: info["val"] for t, info in key_rows.items() if info["cr"] > 0}
    v_covered = sum(1 for t in v_stream if t in recto_only_map)
    v_phon = [t for t in v_stream if base_map.get(t) and not base_map[t].startswith("[")]
    v_phon_cov = sum(1 for t in v_phon if t in recto_only_map)

    full_res = run_permutation_suite(lm, r_stream + v_stream, base_map, n_trials=1000, seed=1454)
    v_cross_res = run_permutation_suite(lm, v_stream, recto_only_map, n_trials=1000, seed=201)
    v_stageA_res = run_permutation_suite(lm, v_p1_raw_stream, sa_map, n_trials=1000, seed=404)

    print("=== targets/sforza1454 mechanical & statistical verification ===")
    print(f"1. Key & Pass-1->Pass-2 check: {p1_tot} Pass-1 -> {p2_tot} Pass-2 tokens ({r_ed}+{v_ed}={r_ed+v_ed} edits, 0 Pass-1 drops, +1 at v.14); 75 active key rows + `?` — OK")
    print("2. Literal decryption (85/85 lines) & pre-Pass-2 stageA_solver_key.txt replay — OK")
    print(f"3. Interleaved clear+cipher fullmatch ({m_v10['blocks']} blocks, 5 mutation self-tests, 83 hole spans): {m_v10['words']} sure / {m_v10['holes']} holes = {m_v10['share']:.3f} — OK")
    print(f"4. Numeric nulls: {n_wit} mid-word witnesses across {n_mid_figs} figures ({mid_toks} tokens) + {n_bnd_figs} provisional boundary figures ({bnd_toks} tokens) — OK")
    print(f"5. Leak-free 5-gram Italian LM ({len(corpus_txt):,} weighted chars from {n_distinct_files} distinct non-target Italian files, sforza1454 excluded):")
    km, ksd, kmax, kz, kp = full_res["shuffled_keys"]
    sm, ssd, _, sz, _ = full_res["shuffled_streams"]
    print(f"   - Full c. 201r-v ({full_res['tokens']} phonetic tokens, {full_res['chars']} chars): "
          f"score={full_res['score']:.4f} | vs 1000 shuffled keys mean={km:.4f} sd={ksd:.4f} max={kmax:.4f} z={kz:+.2f} p={kp:.4f} "
          f"| vs 1000 shuffled streams mean={sm:.4f} sd={ssd:.4f} z={sz:+.2f}")
    vkm, vksd, vkmax, vkz, vkp = v_cross_res["shuffled_keys"]
    _, _, _, vsz, _ = v_cross_res["shuffled_streams"]
    print(f"   - Post-Pass-2 c. 201v using final recto-attested signs ({v_covered}/{len(v_stream)} = {100*v_covered/len(v_stream):.1f}% all, {v_phon_cov}/{len(v_phon)} = 100.0% phonetic): "
          f"score={v_cross_res['score']:.4f} | vs 1000 shuffled keys mean={vkm:.4f} sd={vksd:.4f} max={vkmax:.4f} z={vkz:+.2f} p={vkp:.4f} "
          f"| vs 1000 shuffled streams z={vsz:+.2f}")
    skm, sksd, skmax, skz, skp = v_stageA_res["shuffled_keys"]
    _, _, _, ssz, _ = v_stageA_res["shuffled_streams"]
    print(f"   - Pre-Pass-2 stageA_solver_key.txt replayed on raw Pass-1 c. 201v ({v_stageA_res['tokens']} tokens): "
          f"score={v_stageA_res['score']:.4f} | vs 1000 shuffled keys mean={skm:.4f} sd={sksd:.4f} max={skmax:.4f} z={skz:+.2f} p={skp:.4f} "
          f"| vs 1000 shuffled streams z={ssz:+.2f}")
    print("   - Negative controls (constant-'e', constant-'a'): REJECTED by LM floor & stream-shuffle gate — OK")

    if not (
        passes_statistical_gate(full_res, min_score=-2.40, min_zk=6.0, min_zs=30.0)
        and passes_statistical_gate(v_cross_res, min_score=-2.40, min_zk=5.0, min_zs=15.0)
        and passes_statistical_gate(v_stageA_res, min_score=-3.10, min_zk=3.0, min_zs=8.0)
    ):
        print("FAIL: statistical gate not met")
        sys.exit(1)
    print("OVERALL VERDICT: PASS")


if __name__ == "__main__":
    main()
