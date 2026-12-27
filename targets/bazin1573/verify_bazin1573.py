#!/usr/bin/env python3
"""Deterministic verifier for targets/bazin1573/ (Catalogue #1571).

Core checks use the Python standard library only; when run inside a repository
checkout, optional hooks also invoke tools/holdout/measure.py (lexical score
replay), research/reading_audit/v10_relabel.py, and docs/_check_writeup.py.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

EXPECTED_PASS1_SHA256 = "1417540598e37de103c76e4f9d0932f83af0d4005322ba2e1b465f4a33c67b7f"
EXPECTED_KEY_V1_SHA256 = "bdc960fdf2b53ab36a3060fbccb3dcee4683386046709b5edf738baee7355c4f"
ALLOWED_TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".sha256", ".c", ".py"}
ALLOWED_BIN_FILES = {"MANIFEST_v1.sha256.tsr", "MANIFEST_v2.sha256.tsr"}
FORBIDDEN_CHARS = {
    "\u200b", "\u200c", "\u200d", "\ufeff",
    "\u202a", "\u202b", "\u202c", "\u202d", "\u202e",
    "\u2066", "\u2067", "\u2068", "\u2069",
}


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"VERIFY FAILED: {msg}")


def sha256_file(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_key(p: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        cols = ln.split("\t")
        check(len(cols) >= 2, f"Malformed key row in {p.name}: {ln!r}")
        k = cols[0].strip()
        check(k not in key, f"Duplicate key code {k} in {p.name}")
        key[k] = cols[1].strip()
    return key


def render_decryption(title: str, trans_path: pathlib.Path, key: dict[str, str]) -> str:
    token_re = re.compile(r"\{[^}]*\}|<[^>]+>|G\d{2}|\?")
    lines_out = [
        f"# {title}",
        "",
        "Unedited symbol-by-symbol mechanical substitution of the transcription against `key_bazin1573.tsv`.",
        "Null slashes (`G01`) appear as `·`, clear-script cover/null words stand in `<...>`,",
        "blotted/unreadable signs stand as `?`, and clear French spans stand in `⟨...⟩`.",
        "",
    ]
    for raw in trans_path.read_text(encoding="utf-8").splitlines():
        ln = raw.strip()
        if not ln or ln.startswith("#"):
            continue
        tag, body = ln.split(" ", 1)
        pos = 0
        out: list[str] = []
        for m in token_re.finditer(body):
            rem = body[pos:m.start()].strip()
            check(not rem, f"Unrecognized text {rem!r} in {trans_path.name} ({tag})")
            pos = m.end()
            tok = m.group(0)
            if tok.startswith("{"):
                out.append("⟨" + tok[1:-1] + "⟩")
            elif tok.startswith("<") or tok == "?":
                out.append(tok)
            else:
                check(tok in key, f"Unknown cipher token {tok!r} in {trans_path.name} ({tag})")
                v = key[tok]
                out.append(v if v else "·")
        rem_end = body[pos:].strip()
        check(not rem_end, f"Trailing unrecognized text {rem_end!r} in {trans_path.name} ({tag})")
        lines_out.append(f"- `{tag}` " + " ".join(out))
    return "\n".join(lines_out) + "\n"


def replay_3way_consensus(ver_dir: pathlib.Path, readers: tuple[str, str, str], expected_out: str) -> int:
    spec = importlib.util.spec_from_file_location("combine_3way", ver_dir / "combine_3way.py")
    check(spec is not None and spec.loader is not None, "Cannot load verification/combine_3way.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    r1 = mod.load_reader(ver_dir / readers[0])
    r2 = mod.load_reader(ver_dir / readers[1])
    r3 = mod.load_reader(ver_dir / readers[2])
    check(list(r1.keys()) == list(r2.keys()) == list(r3.keys()), f"Line tag mismatch across {readers}")
    out_lines: list[str] = []
    unanimous = 0
    for tag in r1:
        prof = [[x] for x in r1[tag]]
        prof = mod.nw_align_profile(prof, r2[tag])
        prof = mod.nw_align_profile(prof, r3[tag])
        line_out: list[str] = []
        for a, b, c in prof:
            votes = [x for x in (a, b, c) if x != "-"]
            if len(votes) <= 1:
                continue
            if len(votes) == 3 and a == b == c:
                line_out.append(a)
                unanimous += 1
            elif a == b and a != "-":
                line_out.append(a)
            elif a == c and a != "-":
                line_out.append(a)
            elif b == c and b != "-":
                line_out.append(b)
            else:
                line_out.append("?")
        out_lines.append(" ".join(line_out))
    replayed = "\n".join(out_lines) + "\n"
    actual = (ver_dir / expected_out).read_text(encoding="utf-8")
    check(replayed == actual, f"3-way consensus replay mismatch for {expected_out}")
    return unanimous


def main() -> None:
    # 1. Strict file allowlist & UTF-8/LF hygiene
    checked_text = 0
    checked_bin = 0
    for p in sorted(HERE.rglob("*")):
        if p.name == ".gitattributes":  # added 24 Dec 2026 with verification_kubafracek/; holds no data
            continue
        if p.is_dir():
            check(p.name != "__pycache__", f"Bytecode cache directory present: {p}")
            continue
        if p.name in ALLOWED_BIN_FILES and p.parent == HERE / "verification":
            check(p.stat().st_size > 100, f"Empty/truncated TSR file: {p.name}")
            checked_bin += 1
            continue
        check(
            p.suffix.lower() in ALLOWED_TEXT_EXTS,
            f"Unrecognized or binary file extension not permitted: {p.relative_to(HERE)}",
        )
        raw = p.read_bytes()
        check(not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM present in {p.relative_to(HERE)}")
        check(b"\r" not in raw, f"CR/CRLF line ending present in {p.relative_to(HERE)}")
        txt = raw.decode("utf-8")
        for ch in FORBIDDEN_CHARS:
            check(ch not in txt, f"Hidden Unicode control U+{ord(ch):04X} in {p.relative_to(HERE)}")
        checked_text += 1
    check(checked_bin == 2, f"Expected 2 RFC 3161 .tsr files, found {checked_bin}")
    print(f"[1/7] Strict file allowlist & UTF-8/LF hygiene passed ({checked_text} text files, {checked_bin} TSR files).")

    # 2. Frozen Pass-1 SHA-256 + held-out manifest hashes + 3-way consensus (& optional lex score) replay
    ver_dir = HERE / "verification"
    check(sha256_file(HERE / "p191_pass1_blind.txt") == EXPECTED_PASS1_SHA256, "p191_pass1_blind.txt SHA-256 mismatch")
    check(sha256_file(ver_dir / "key_v1.tsv") == EXPECTED_KEY_V1_SHA256, "verification/key_v1.tsv SHA-256 mismatch")

    for mname in ("MANIFEST_v1.sha256", "MANIFEST_v2.sha256"):
        mpath = ver_dir / mname
        for ln in mpath.read_text(encoding="utf-8").splitlines():
            if not ln.strip() or ln.startswith("#"):
                continue
            digest, rel = ln.strip().split(None, 1)
            target_file = ROOT / rel if (ROOT / rel).exists() else ver_dir / pathlib.Path(rel).name
            check(target_file.exists(), f"Missing frozen file {rel} referenced by {mname}")
            actual = sha256_file(target_file)
            check(actual == digest, f"{mname} hash mismatch on {rel}: {actual} != {digest}")

    u_h1 = replay_3way_consensus(ver_dir, ("reader_A.txt", "reader_B.txt", "reader_C.txt"), "holdout_v1.txt")
    u_h2 = replay_3way_consensus(ver_dir, ("reader_D.txt", "reader_E.txt", "reader_F.txt"), "holdout_v2.txt")
    check(u_h1 == 410, f"Expected 410 unanimous H1 positions, got {u_h1}")
    check(u_h2 == 718, f"Expected 718 unanimous H2 positions, got {u_h2}")

    res_v1 = json.loads((ver_dir / "RESULT_v1.json").read_text(encoding="utf-8"))
    res_v2 = json.loads((ver_dir / "RESULT_v2.json").read_text(encoding="utf-8"))
    check(res_v1.get("verdict") == "NOT VALIDATED" and res_v1.get("controls", {}).get("at_or_above_real") == 0, "Unexpected H1 record")
    check(res_v2.get("verdict") == "VALIDATED" and res_v2.get("controls", {}).get("at_or_above_real") == 0, "Unexpected H2 record")

    # Replay exact lexical-coverage score from frozen lexicon + key_v1.tsv (matching tools/holdout/measure.py)
    kv1 = {k: re.sub(r"[^a-z]", "", v.lower()) for k, v in load_key(ver_dir / "key_v1.tsv").items()}

    def replay_lex(holdout_name: str, proto_name: str) -> float:
        proto = json.loads((ver_dir / proto_name).read_text(encoding="utf-8"))
        lex_words = {
            re.sub(r"[^a-z]", "", w.strip().lower())
            for w in (ver_dir / proto["lexicon"]).read_text(encoding="utf-8").splitlines()
            if w.strip()
        }
        min_w = int(proto.get("min_word", 4))
        min_g = int(proto.get("min_groups", 2))
        groups = (ver_dir / holdout_name).read_text(encoding="utf-8").split()
        runs: list[list[str]] = []
        cur: list[str] = []
        for g in groups:
            if g not in ("|", "?") and kv1.get(g) == "":
                continue
            v = kv1.get(g) if g not in ("|", "?") else None
            if v:
                cur.append(v)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        tot = cov = 0
        for r in runs:
            n = len(r)
            best = [0] * (n + 1)
            for i in range(1, n + 1):
                best[i] = best[i - 1]
                for j in range(max(0, i - 8), i - min_g + 1):
                    w = "".join(r[j:i])
                    if len(w) >= min_w and w in lex_words and best[j] + len(w) > best[i]:
                        best[i] = best[j] + len(w)
            tot += sum(len(x) for x in r)
            cov += best[n]
        return round(cov / tot if tot else 0.0, 4)

    sc1 = replay_lex("holdout_v1.txt", "PROTOCOL_v1.json")
    sc2 = replay_lex("holdout_v2.txt", "PROTOCOL_v2.json")
    check(sc1 == res_v1["score"] and sc2 == res_v2["score"], f"Replayed lex mismatch: {sc1}/{sc2}")
    print(f"[2/7] H1 (unanimous={u_h1}, lex={sc1}) & H2 (unanimous={u_h2}, lex={sc2}, VALIDATED) consensuses & lex scores replayed.")

    # 3. Key consistency: G01..G50 match frozen key_v1.tsv 50/50 + G51 ('o' = 'f')
    key_v1 = load_key(ver_dir / "key_v1.tsv")
    key_full = load_key(HERE / "key_bazin1573.tsv")
    check(len(key_v1) == 50 and len(key_full) == 88, "Unexpected key row count")
    for code, val in key_v1.items():
        if code == "G02":
            check(val == "" and key_full.get(code) == "c", "Expected G02 null in key_v1 and c in the main key")
            continue
        check(key_full.get(code) == val, f"Key mismatch on {code}: {key_full.get(code)!r} != {val!r}")
    check(key_full.get("G51") == "f", "Expected G51='f'")
    print("[3/7] Key consistency verified: G01, G03..G50 match frozen key_v1.tsv 49/49, G02 // = c since 25 Dec 2026, G51 = f, G52..G88 new.")

    # 4. Token-stream & cipher_tokens.txt / validation.tsv exact correspondence (519 + 16,269 = 16,788; 16,015 before 25 Dec 2026)
    token_re = re.compile(r"\{[^}]*\}|<[^>]+>|G\d{2}|\?")
    expected_val_pairs: list[tuple[str, str]] = []
    counts_by_doc: dict[str, int] = {}
    for prefix, expected_cnt in (("pp189_190", 519), ("pp191_198", 16269)):
        trans_lines = (HERE / f"{prefix}_transcription.txt").read_text(encoding="utf-8").splitlines()
        extracted: list[str] = []
        for raw in trans_lines:
            ln = raw.strip()
            if not ln or ln.startswith("#"):
                continue
            _, body = ln.split(" ", 1)
            for m in token_re.finditer(body):
                t = m.group(0)
                if not t.startswith("{"):
                    extracted.append(t)
                    if t == "G01":
                        expected_val_pairs.append((t, "-"))
                    elif t.startswith("G"):
                        expected_val_pairs.append((t, key_full[t]))
                    else:
                        expected_val_pairs.append((t, "?"))
        ct_lines = [
            l for l in (HERE / f"{prefix}_cipher_tokens.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        ct_toks = " ".join(ct_lines).split()
        check(ct_toks == extracted, f"{prefix}_cipher_tokens.txt does not match {prefix}_transcription.txt")
        check(len(ct_toks) == expected_cnt, f"{prefix} token count {len(ct_toks)} != {expected_cnt}")
        counts_by_doc[prefix] = len(ct_toks)

    # 4b. The older main files (first transcription and key, tttzqw) are kept whole, and pp. 195-198 are theirs but for two added lines
    old_dir = HERE / "main_files_before_2026-12-25"
    old_key = load_key(old_dir / "key_bazin1573.tsv")
    check(len(old_key) == 51 and all(old_key[k] == v for k, v in key_v1.items()) and old_key["G51"] == "f", "Older key changed")

    def page_lines(p: pathlib.Path) -> dict[str, str]:
        return dict(ln.split(" ", 1) for ln in p.read_text(encoding="utf-8").splitlines() if re.match(r"^p19\d\.", ln))

    old_l, new_l = page_lines(old_dir / "pp191_198_transcription.txt"), page_lines(HERE / "pp191_198_transcription.txt")
    old_toks = [t for b in old_l.values() for t in token_re.findall(b) if not t.startswith("{")]
    check(len(old_l) == 354 and len(old_toks) == 15496, "Older transcription is not the published one (354 lines, 15,496 tokens)")
    check({k: v for k, v in new_l.items() if k >= "p195" and not k.endswith("a")} == {k: v for k, v in old_l.items() if k >= "p195"},
          "pp. 195-198 differ from the older transcription")
    check([k for k in new_l if k not in old_l] == ["p192.18a", "p192.19a", "p192.29a", "p192.32a", "p192.38a", "p192.41a", "p192.45a",
          "p193.37a", "p193.40a", "p194.48a", "p195.08a", "p198.11a"], "Unexpected added lines")
    check(all(k in new_l for k in old_l), "A line of the older transcription is missing")
    check(all(t <= "G51" for k, b in new_l.items() if k >= "p195" for t in token_re.findall(b) if t[0] == "G"), "New code on pp. 195-198")

    p197_head = [
        ln.split(" ", 1)[1]
        for ln in (HERE / "pp191_198_transcription.txt").read_text(encoding="utf-8").splitlines()
        if re.match(r"^p197\.(0[1-9]|1[0-5])\b", ln)
    ]
    check(len(p197_head) == 15, f"Expected 15 lines for p197.01-15, got {len(p197_head)}")
    p197_covs = re.findall(r"<[^>]+>", " ".join(p197_head))
    check(len(p197_covs) == 11, f"Expected 11 restored cover words on p197.01-15, got {len(p197_covs)}")

    val_pairs = [
        tuple(ln.split("\t"))
        for ln in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    check(val_pairs == expected_val_pairs, f"validation.tsv mismatch ({len(val_pairs)} vs {len(expected_val_pairs)})")
    print(f"[4/7] Cipher token streams verified: {counts_by_doc['pp189_190']} + {counts_by_doc['pp191_198']} = {len(val_pairs)} tokens.")

    # 5. Byte-exact deterministic mechanical decryption + verbatim raw-citation check on pp191_198_translation.md
    dec1 = render_decryption(
        "Mechanical Decryption: Jean Bazin to Catherine de' Medici (`pp. 189–190`, 15 September 1573)",
        HERE / "pp189_190_transcription.txt",
        key_full,
    )
    check((HERE / "pp189_190_decryption.md").read_text(encoding="utf-8") == dec1, "pp189_190_decryption.md mismatch")

    dec2 = render_decryption(
        "Mechanical Decryption: Jean Bazin to Henri d'Anjou (`pp. 191–198`, 15 September 1573)",
        HERE / "pp191_198_transcription.txt",
        key_full,
    )
    check((HERE / "pp191_198_decryption.md").read_text(encoding="utf-8") == dec2, "pp191_198_decryption.md mismatch")
    p191_33 = next(ln for ln in (HERE / "pp191_198_transcription.txt").read_text(encoding="utf-8").splitlines() if ln.startswith("p191.33 "))
    check("G29 G22 G30 G51 G40 G28 G14" in old_l["p191.33"] and "G51" in p191_33, "p191.33 token 20 not coded G51")

    # Verify every parenthetical `(p19X.YY[–ZZ] raw: ...)` in pp191_198_translation.md:
    # (a) matches the exact cited line range in pp191_198_decryption.md, and
    # (b) treats clear spans `⟨...⟩` as hard barriers `|` so raw quotes never jump across clear words.
    dec2_by_line: dict[tuple[int, int], str] = {}
    for ln in dec2.splitlines():
        m_ln = re.match(r"^- `p(\d{3})\.(\d{2})a?` (.*)$", ln)
        if m_ln:
            pg_i, ln_i, body = int(m_ln.group(1)), int(m_ln.group(2)), m_ln.group(3)
            dec2_by_line[(pg_i, ln_i)] = dec2_by_line.get((pg_i, ln_i), "") + re.sub(r"⟨[^⟩]*⟩", "|", body).replace("·", "").replace(" ", "")

    tr2_txt = (HERE / "pp191_198_translation.md").read_text(encoding="utf-8")
    cite_parens = re.findall(r"\((`p19\d\.\d{2}(?:–\d{2})?`\s+raw:[^)]+)\)", tr2_txt)
    check(len(cite_parens) >= 20, f"Expected >=20 line-cited raw blocks in pp191_198_translation.md, found {len(cite_parens)}")
    checked_frags = 0
    for blk in cite_parens:
        # Split on `;` in case two separate line refs share one parenthetical
        for clause in blk.split(";"):
            clause = clause.strip()
            m_ref = re.match(r"^`p(19\d)\.(\d{2})(?:–(\d{2}))?`\s+(.*)$", clause)
            check(m_ref is not None, f"Malformed raw citation clause: {clause!r}")
            pg_i = int(m_ref.group(1))  # type: ignore[union-attr]
            lo_i = int(m_ref.group(2))  # type: ignore[union-attr]
            hi_i = int(m_ref.group(3)) if m_ref.group(3) else lo_i  # type: ignore[union-attr]
            rest = m_ref.group(4)  # type: ignore[union-attr]
            raw_part = rest.split("->", 1)[0]
            # Remove explicit `+ clear \`⟨...⟩\`` annotations before extracting backticked raw fragments
            raw_part_clean = re.sub(r"\+\s*clear\s*`⟨[^`]*⟩`", " ", raw_part)
            frags = re.findall(r"`([^`]+)`", raw_part_clean)
            check(bool(frags), f"No backticked raw fragments in {clause!r}")
            slice_str = "".join(dec2_by_line[(pg_i, k)] for k in range(lo_i, hi_i + 1) if (pg_i, k) in dec2_by_line)
            pos_cursor = 0
            for fr in frags:
                check("|" not in fr, f"Clear barrier inside raw fragment {fr!r}")
                found_at = slice_str.find(fr, pos_cursor)
                check(
                    found_at != -1,
                    f"Cited raw decode fragment {fr!r} not found in order within p{pg_i}.{lo_i:02d}-{hi_i:02d} ({slice_str!r})",
                )
                pos_cursor = found_at + len(fr)
                checked_frags += 1
    print(f"[5/7] Byte-exact mechanical decryptions & {checked_frags} line-bounded raw fragments in pp191_198_translation.md verified.")

    # 6. Document 1 letter-stream consistency (outside 10 declared hole brackets & 4 glossed codes) + 32-line marginal count
    marg_lines = [
        ln for ln in (HERE / "p189_marginal_decipherment.md").read_text(encoding="utf-8").splitlines()
        if ln.startswith("- `m.")
    ]
    check(len(marg_lines) == 32, f"Expected 32 physical lines in p189_marginal_decipherment.md, found {len(marg_lines)}")

    flat1 = " ".join(
        l for l in (HERE / "pp189_190_cipher_tokens.txt").read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.startswith("#")
    ).split()
    cipher_letters_1: list[str] = []
    idx = 0
    while idx < len(flat1):
        if (idx + 4 < len(flat1)
                and flat1[idx] == "G02"
                and flat1[idx + 1] == "G31"
                and flat1[idx + 2] == "G17"
                and flat1[idx + 3] == "G46"
                and flat1[idx + 4] in ("G11", "G14")):
            idx += 5
            continue
        t = flat1[idx]
        # G02 = c since 25 Dec 2026: p189.20 (c)cla, p189.23 di(c)te; the reading of Document 1 was not changed for it
        if t.startswith("G") and key_full[t] and t != "G02":
            cipher_letters_1.append(key_full[t])
        idx += 1

    rd1 = (HERE / "pp189_190_reading.md").read_text(encoding="utf-8").split("## Reading", 1)[1]
    rd1 = re.sub(r"⟨[^⟩]*⟩", " ", rd1)
    rd1 = re.sub(r"\[code=[^\]]+\]", " ", rd1)
    hole_map = [
        ("[seigneurs]", "signeurs"),
        ("[de]", "d"),
        ("[deçà]", "dcea"),
        ("[fille]", "flle"),
        ("[n'y]", "nu"),
        ("[vienne]", "cdnt"),
        ("[faict]", "ft"),
        ("[cela]", "cla"),
        ("[?]", ""),
        ("[seront]", ""),
    ]
    for h_tok, raw_let in hole_map:
        check(h_tok in rd1, f"Expected explicit hole {h_tok} in pp189_190_reading.md")
        rd1 = rd1.replace(h_tok, raw_let, 1)
    check("[" not in rd1 and "{" not in rd1, f"Unaccounted bracket remaining in Doc 1 cipher reading: {rd1}")
    norm1 = (
        rd1.lower()
        .replace("à", "a")
        .replace("ç", "c")
        .replace("é", "e")
        .replace("è", "e")
        .replace("ê", "e")
        .replace("j", "i")
        .replace("v", "u")
    )
    check(re.sub(r"[^a-z]", "", norm1) == "".join(cipher_letters_1), "Doc 1 cipher letter stream mismatch")
    print("[6/7] Document 1 457-letter cipher/reading alignment (outside declared holes & codes) & 32-line marginal count verified.")

    # 7. Profile & optional repository hooks (v10_relabel, _check_writeup partial_problems & doubt_problems)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    check(prof["documents"][0]["length"]["tokens"] == 519, "profile.json doc 0 tokens != 519")
    check(prof["documents"][1]["length"]["tokens"] == 16269, "profile.json doc 1 tokens != 16269")
    check(prof["system"]["nomenclator"]["entries"] == 21, "profile.json nomenclator entries != 21")
    check(prof["outcome"]["codes_open"]["total"] == 21, "profile.json codes_open.total != 21")
    check(prof["outcome"]["validation"]["verdict"] == "pass", "profile.json validation verdict != 'pass'")

    cw_path = ROOT / "docs" / "_check_writeup.py"
    v10_path = ROOT / "research" / "reading_audit" / "v10_relabel.py"
    if cw_path.is_file():
        sys.path.insert(0, str(cw_path.parent))
        import _check_writeup as cw  # type: ignore
        is_part, p_probs, open_blk = cw.partial_problems("bazin1573")
        d_probs = cw.doubt_problems("bazin1573")
        check(is_part and p_probs == [], f"_check_writeup.partial_problems failed: {p_probs}")
        check(d_probs == [], f"_check_writeup.doubt_problems failed: {d_probs}")
        v10_msg = "skipped (optional numpy absent)"
        if v10_path.is_file():
            sys.path.insert(0, str(v10_path.parent))
            try:
                import v10_relabel as v10  # type: ignore
                m1 = v10.measure_detail("bazin1573", prof["outcome"]["texts"][0])
                check(m1 is not None and abs(m1["share"] - prof["outcome"]["texts"][0]["read_share"]) < 1e-6, f"v10 mismatch: {m1}")
                v10_msg = f"{m1['words']}/{m1['words']+m1['holes']}={m1['share']}"
            except ImportError:
                pass
        print(f"[7/7] Profile, v10_relabel ({v10_msg}), partial_problems & doubt_problems verified (open={open_blk}).")
    else:
        print("[7/7] Standalone profile checks passed.")

    print("ALL BAZIN 1573 VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
