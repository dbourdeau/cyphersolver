#!/usr/bin/env python3
"""Reproducible stdlib-only verification suite for targets/ibarra1560 (Catalogue #1333).

Verifies (using explicit runtime checks unaffected by PYTHONOPTIMIZE/-O):
1. Frozen blind Pass-1 transcription SHA-256 (f5e62e935517727202d4126066bde696a9425918bfbc398e9a61778aadfc870a),
   exact 72-line tag sequence (103r.01..34, 103v.01..31, 104r.01..07), Pass-1 digit '3' count (337), and exact
   linewise character Levenshtein edit distance (105 edits across 47/72 lines) to ff103r_104r_transcription.txt.
2. Exact 72-line lossless concatenation identity between ff103r_104r_cipher_tokens.txt (3,346 tokens, 57 distinct
   symbols, 359 separator '3' tokens; no 2-digit code split across a line break) and ff103r_104r_transcription.txt.
3. Complete 57/57 symbol coverage and exact token-count match of key_ibarra1560.tsv on the adopted Pass-2 stream,
   plus strict whole-file validation and deterministic reproduction of all 72 tagged body lines of
   ff103r_104r_decryption.md (preserving trailing spaces and rejecting indented or stray lines).
4. Retrospective coverage on the Pass-2 token stream of the 45-symbol alphabetic + separator + core function-word
   subset (3,262 / 3,346 tokens = 97.49%).
5. Windowed 4-gram overlap of that 45-symbol subset decode against the contemporary chancery decipherment
   (ff101r_102v_contemporary_decipherment.md) versus 1,000 random symbol-value permutations.
6. Strict ASCII-letter validation, exact inventory of all 19 bracketed word forms in ff103r_104r_reading.md
   (4 manuscript encoder slips + 15 stem inflections), exact 4,071-letter order-preserving recovery of
   ff103r_104r_decryption.md upon reversing those 19 markers, required presence of profile.json, and live
   verification of repository v10_relabel (858/877 = 0.978) whenever run inside the repository checkout.
"""
import collections
import hashlib
import json
import math
import pathlib
import random
import re
import sys
import unicodedata

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent
EXPECTED_PASS1_SHA256 = "f5e62e935517727202d4126066bde696a9425918bfbc398e9a61778aadfc870a"
EXPECTED_TAGS = (
    [f"103r.{i:02d}" for i in range(1, 35)]
    + [f"103v.{i:02d}" for i in range(1, 32)]
    + [f"104r.{i:02d}" for i in range(1, 8)]
)
EXPECTED_HOLE_COUNTS = {
    "desid[e]raria": 1,
    "inte[r]uenga": 1,
    "sig[n]or": 1,
    "si[nc]ero": 1,
    "quest[a]": 3,
    "quest[e]": 4,
    "quest[i]": 2,
    "quell[i]": 3,
    "ch[i]": 3,
}
PERMITTED_READING_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ \n.,;:'—")


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def read_lf_text(path: pathlib.Path, allow_tab: bool = True) -> str:
    raw_bytes = path.read_bytes()
    require(not raw_bytes.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM rejected in {path.name}")
    raw_text = raw_bytes.decode("utf-8")
    permitted_ctrl = {"\n", "\t"} if allow_tab else {"\n"}
    bad_ctrl = sorted(
        {
            repr(ch)
            for ch in raw_text
            if (unicodedata.category(ch)[0] == "C" or ch in ("\u2028", "\u2029")) and ch not in permitted_ctrl
        }
    )
    require(not bad_ctrl, f"Control/separator character(s) rejected in {path.name}: {bad_ctrl}")
    return raw_text


def read_lf_lines(path: pathlib.Path, allow_tab: bool = True):
    raw_text = read_lf_text(path, allow_tab=allow_tab)
    require(raw_text.endswith("\n"), f"Missing trailing LF in {path.name}")
    return raw_text[:-1].split("\n")


def load_tagged_lines(path: pathlib.Path):
    out = []
    for raw in read_lf_lines(path, allow_tab=True):
        if raw.startswith("#"):
            continue
        require(raw != "" and raw == raw.lstrip(), f"Blank or indented line rejected in {path.name}: {raw!r}")
        if "\t" in raw:
            parts = raw.split("\t")
        else:
            parts = raw.split(" ", 1)
        require(
            len(parts) == 2 and parts[0] and parts[1] == parts[1].strip(" \t") and "\t" not in parts[1],
            f"Malformed line in {path.name}: {raw!r}",
        )
        require(
            all(0x20 <= ord(ch) <= 0x7E for ch in parts[0] + parts[1]),
            f"Non-ASCII payload/tag character rejected in {path.name}: {raw!r}",
        )
        out.append((parts[0], parts[1]))
    return out


def levenshtein(a: str, b: str) -> int:
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
        prev = cur
    return prev[-1]


def windowed_ngram_hits(a: str, b: str, k: int = 4, n_windows: int = 24) -> int:
    """Count shared character k-grams within corresponding positional windows (plus +/-1 adjacent window)."""
    if len(a) < k or len(b) < k:
        return 0
    b_sets = []
    for w in range(n_windows):
        j0 = (w * len(b)) // n_windows
        j1 = ((w + 1) * len(b)) // n_windows + k - 1
        sub = b[j0:j1]
        b_sets.append({sub[idx:idx + k] for idx in range(max(0, len(sub) - k + 1))})
    hits = 0
    for w in range(n_windows):
        i0 = (w * len(a)) // n_windows
        i1 = ((w + 1) * len(a)) // n_windows
        allowed = set(b_sets[w])
        if w > 0:
            allowed |= b_sets[w - 1]
        if w + 1 < n_windows:
            allowed |= b_sets[w + 1]
        sub_a = a[i0:i1 + k - 1]
        for idx in range(max(0, len(sub_a) - k + 1)):
            if sub_a[idx:idx + k] in allowed:
                hits += 1
    return hits


def reverse_reading_markers(reading_body: str) -> str:
    """Reverse the 4 declared encoder-slip restorations and 15 stem-inflection brackets back to raw ASCII lemma letters."""
    s = reading_body
    replacements = [
        ("desid[e]raria", "desidraria"),
        ("inte[r]uenga", "inteuenga"),
        ("Sig[n]or", "sigor"),
        ("si[nc]ero", "siuero"),
        ("quest[a]", "questo"),
        ("quest[e]", "questo"),
        ("quest[i]", "questo"),
        ("quell[i]", "quello"),
        ("ch[i]", "che"),
    ]
    for src, dst in replacements:
        s = s.replace(src, dst)
    require("[" not in s and "]" not in s, f"Unreversed bracket marker remains in reading body: {s!r}")
    illegal = sorted({ch for ch in s if ch not in PERMITTED_READING_CHARS})
    require(not illegal, f"Disallowed non-ASCII or unexpected characters in reading body: {illegal!r}")
    return "".join(ch for ch in s.lower() if "a" <= ch <= "z")


def main() -> int:
    p1_file = HERE / "pass1_blind_transcription.txt"
    p2_file = HERE / "ff103r_104r_transcription.txt"
    tok_file = HERE / "ff103r_104r_cipher_tokens.txt"
    key_file = HERE / "key_ibarra1560.tsv"
    dec_file = HERE / "ff103r_104r_decryption.md"
    read_file = HERE / "ff103r_104r_reading.md"
    cont_file = HERE / "ff101r_102v_contemporary_decipherment.md"
    prof_file = HERE / "profile.json"

    for req_file in (p1_file, p2_file, tok_file, key_file, dec_file, read_file, cont_file, prof_file):
        require(req_file.is_file(), f"Required target file missing: {req_file.name}")

    prof = json.loads(read_lf_text(prof_file, allow_tab=False))
    require(prof.get("target") == "ibarra1560", f"Unexpected profile target: {prof.get('target')!r}")

    # 1. Pass-1 SHA-256, exact 72-line tag check, and Pass-1 -> Pass-2 edit count
    p1_sha = hashlib.sha256(p1_file.read_bytes()).hexdigest()
    require(p1_sha == EXPECTED_PASS1_SHA256, f"Pass-1 SHA-256 mismatch: {p1_sha}")

    p1_lines = load_tagged_lines(p1_file)
    p2_lines = load_tagged_lines(p2_file)
    tok_lines = load_tagged_lines(tok_file)
    require(len(p1_lines) == 72, f"Expected 72 Pass-1 lines, got {len(p1_lines)}")
    require(len(p2_lines) == 72, f"Expected 72 Pass-2 lines, got {len(p2_lines)}")
    require(len(tok_lines) == 72, f"Expected 72 token lines, got {len(tok_lines)}")
    require([t for t, _ in p1_lines] == EXPECTED_TAGS, "Pass-1 line tags do not match EXPECTED_TAGS")
    require([t for t, _ in p2_lines] == EXPECTED_TAGS, "Pass-2 line tags do not match EXPECTED_TAGS")
    require([t for t, _ in tok_lines] == EXPECTED_TAGS, "Token line tags do not match EXPECTED_TAGS")

    p1_threes = sum(s1.count("3") for _, s1 in p1_lines)
    require(p1_threes == 337, f"Expected 337 occurrences of '3' in Pass 1, got {p1_threes}")

    total_edit_chars = 0
    changed_lines = 0
    p1_total_chars = 0
    p2_total_chars = 0
    for idx in range(72):
        c1 = p1_lines[idx][1].replace(" ", "")
        c2 = p2_lines[idx][1].replace(" ", "")
        p1_total_chars += len(c1)
        p2_total_chars += len(c2)
        d = levenshtein(c1, c2)
        if d > 0:
            changed_lines += 1
            total_edit_chars += d
    require(total_edit_chars == 105 and changed_lines == 47, f"Unexpected edit stats: {(total_edit_chars, changed_lines)}")

    # 2. Lossless concatenation identity: tokens -> transcription (and no cross-line 2-digit split)
    all_tokens = []
    for idx in range(72):
        t2, s2 = p2_lines[idx]
        _, st = tok_lines[idx]
        toks = st.split()
        recon = "".join(toks)
        require(recon == s2, f"Concatenation mismatch on {t2}: {recon} vs {s2}")
        all_tokens.extend(toks)
    require(len(all_tokens) == 3346, f"Expected 3346 tokens, got {len(all_tokens)}")

    # 3. Key table completeness, exact counts, and exact whole-file reproduction of ff103r_104r_decryption.md
    key_rows = {}
    dec_map = {}
    for idx, line in enumerate(read_lf_lines(key_file)):
        if idx == 0:
            require(line == "code\tcategory\tvalue\tcount_ff103r_104r\tnote", f"Bad TSV header: {line!r}")
            continue
        require(line != "", "Unexpected empty line in key_ibarra1560.tsv")
        parts = line.split("\t", 4)
        require(len(parts) == 5, f"Malformed TSV row: {line!r}")
        code, cat, val, cnt_s, _ = parts
        require(code not in key_rows, f"Duplicate code in TSV: {code}")
        key_rows[code] = (cat, val, int(cnt_s))
        if code == "3":
            dec_map[code] = " "
        elif cat in ("word", "word_stem", "nomenclator"):
            dec_map[code] = "{" + val + "}"
        else:
            dec_map[code] = val

    require(len(key_rows) == 57, f"Expected 57 key rows, got {len(key_rows)}")
    obs_counts = collections.Counter(all_tokens)
    require(set(obs_counts.keys()) == set(key_rows.keys()), f"Key symbol set mismatch: {set(obs_counts) ^ set(key_rows)}")
    for code, (_, _, expected_cnt) in key_rows.items():
        require(obs_counts[code] == expected_cnt, f"Count mismatch for {code}: {obs_counts[code]} vs {expected_cnt}")

    expected_md_parts = [
        "# Mechanical Decryption — Ambrosiana F 100 inf., n. 49, ff. 103r–104r\n\n",
        "Unedited sign-by-sign output of `key_ibarra1560.tsv` applied to `ff103r_104r_cipher_tokens.txt` "
        "(`3,346` tokens, `0` unkeyed tokens). Brace-delimited `{...}` items mark multi-letter word, stem, and "
        "nomenclator codes; single-digit separator `3` renders as a space; silent `h` omission, single-consonant "
        "geminates, vernacular / Hispano-Lombard forms (`me a dito`, `cosi adonca`, `si troba`, `puoca`), and the "
        "four encoder slips (`desidraria` on `103r.02`, `inteuenga` on `103r.32`, `sigor` on `103v.11`, `siuero` "
        "on `104r.05-06`) stand untouched.\n\n",
    ]
    mech_letters_buf = []
    cur_folio = None
    for tag, st in tok_lines:
        folio = tag.split(".")[0]
        if folio != cur_folio:
            if cur_folio is not None:
                expected_md_parts.append("\n")
            expected_md_parts.append(f"## f. {folio}\n\n")
            cur_folio = folio
        expected_dec = "".join(dec_map[tok] for tok in st.split())
        expected_md_parts.append(f"`{tag}` {expected_dec}\n\n")
        mech_letters_buf.append("".join(ch for ch in expected_dec.lower() if "a" <= ch <= "z"))

    expected_full_dec_md = "".join(expected_md_parts)
    require(
        dec_file.read_bytes() == expected_full_dec_md.encode("utf-8"),
        "ff103r_104r_decryption.md bytes do not match exact expected UTF-8 LF document byte-for-byte",
    )
    mech_letters = "".join(mech_letters_buf)
    require(len(mech_letters) == 4071, f"Expected 4071 mechanical letters, got {len(mech_letters)}")

    # 4. Retrospective 45-symbol alphabetic + separator + core function-word subset coverage on Pass 2
    retro_core = {
        c for c, (cat, _, _) in key_rows.items()
        if cat in ("separator", "vowel_1d", "vowel", "consonant") or c in ("01", "75", "85", "95")
    }
    require(len(retro_core) == 45, f"Expected 45 retro_core symbols, got {len(retro_core)}")
    retro_covered = sum(1 for tok in all_tokens if tok in retro_core)
    retro_share = retro_covered / len(all_tokens)
    require(retro_covered == 3262, f"Expected 3262 retrospective core tokens, got {retro_covered}")

    # 5. Permutation control: 45-symbol subset decode vs contemporary chancery decipherment (ff. 101r-102v)
    cont_body = []
    for lineno, raw in enumerate(read_lf_lines(cont_file), 1):
        if "`" in raw and re.search(r"\d{3}[rv]\.\d{2}", raw):
            m = re.match(r"^`(\d{3}[rv]\.\d{2})` (.*)$", raw)
            require(m is not None, f"Malformed tagged line at contemporary:{lineno}: {raw!r}")
            cleaned = re.sub(r"`?<del:[^>]*>`?", "", m.group(2))
            cont_body.append(cleaned)
    require(len(cont_body) == 77, f"Expected 77 contemporary decipherment lines, got {len(cont_body)}")
    cont_letters = re.sub(r"[^a-z]", "", "".join(cont_body).lower().replace("v", "u"))

    non_sep_codes = [c for c in sorted(retro_core) if c != "3"]
    true_vals = [key_rows[c][1].lower().replace("v", "u") for c in non_sep_codes]
    true_map = dict(zip(non_sep_codes, true_vals))

    def render_letters(mapping):
        return "".join(mapping[tok] for tok in all_tokens if tok in mapping)

    true_stream = render_letters(true_map)
    true_hits = windowed_ngram_hits(true_stream, cont_letters, k=4)

    rng = random.Random(15600405)
    shuf_scores = []
    n_shuf = 1000
    for _ in range(n_shuf):
        perm = list(true_vals)
        rng.shuffle(perm)
        pm = dict(zip(non_sep_codes, perm))
        shuf_scores.append(windowed_ngram_hits(render_letters(pm), cont_letters, k=4))

    mean_shuf = sum(shuf_scores) / n_shuf
    var_shuf = sum((x - mean_shuf) ** 2 for x in shuf_scores) / n_shuf
    sd_shuf = math.sqrt(var_shuf)
    max_shuf = max(shuf_scores)
    z_score = (true_hits - mean_shuf) / sd_shuf
    p_emp = (sum(1 for x in shuf_scores if x >= true_hits) + 1) / (n_shuf + 1)
    require(
        true_hits == 2152 and max_shuf < 400 and z_score > 40.0,
        f"Unexpected control stats: true={true_hits}, max_shuf={max_shuf}, z={z_score:.2f}",
    )

    # 6. Strict ASCII check, exact bracketed-marker inventory, and 4,071-letter recovery in ff103r_104r_reading.md
    read_txt = read_lf_text(read_file, allow_tab=False)
    m_sec = re.search(r"^## Reading\n+(.*)\Z", read_txt, re.S | re.M)
    require(m_sec is not None, "Missing ## Reading section in ff103r_104r_reading.md")
    r_body = m_sec.group(1)

    recovered_mech = reverse_reading_markers(r_body)
    require(
        recovered_mech == mech_letters,
        "Reversing reading.md markers did not recover the exact 4,071 mechanical letters!",
    )

    word_tokens = re.findall(r"[A-Za-z'\[\]]+", r_body)
    hole_words = [w for w in word_tokens if "[" in w or "]" in w]
    obs_holes = dict(collections.Counter(w.lower() for w in hole_words))
    require(
        obs_holes == EXPECTED_HOLE_COUNTS,
        f"Bracketed marker inventory mismatch:\n  got: {obs_holes}\n  exp: {EXPECTED_HOLE_COUNTS}",
    )
    require(len(hole_words) == 19, f"Expected 19 hole words, got {len(hole_words)}")
    sure_share = (len(word_tokens) - len(hole_words)) / len(word_tokens)
    require(len(word_tokens) == 875 and sure_share >= 0.95, f"Unexpected word count/share: {len(word_tokens)}, {sure_share}")

    # Checkout mode detection independent of profile.json: if inside a cyphersolver repo checkout, require v10_relabel!
    repo_root = HERE.parents[1]
    in_repo_checkout = (repo_root / "profile.schema.json").is_file() and (repo_root / "docs" / "_check_profile.py").is_file()
    v10_note = "standalone mode (outside repository root)"
    if in_repo_checkout:
        v10_path = repo_root / "research" / "reading_audit" / "v10_relabel.py"
        require(v10_path.is_file(), f"In repository checkout but missing scorer: {v10_path}")
        sys.path.insert(0, str(v10_path.parent))
        sys.path.insert(0, str(repo_root / "docs"))
        import v10_relabel as v10  # type: ignore
        md = v10.measure_detail(HERE.name, prof["outcome"]["texts"][0])
        require(
            md["words"] == 858 and md["holes"] == 19 and abs(md["share"] - 0.978) < 1e-6,
            f"v10_relabel mismatch: {md}",
        )
        v10_note = f"live v10_relabel={md['words']}/{md['words']+md['holes']} ({md['share']:.3f})"

    print("=== ibarra1560 verification passed ===")
    print(f"1. Pass-1 blind SHA-256 : {p1_sha} (verified; 72 exact tags, {p1_threes} raw '3' chars)")
    print(f"   Pass-1 -> Pass-2 diff: {total_edit_chars} char edits across {changed_lines}/72 lines "
          f"({p1_total_chars} -> {p2_total_chars} raw chars; {100*(1 - total_edit_chars/p2_total_chars):.2f}% Pass-1 identity)")
    print(f"2. Token stream identity: 72/72 lines concatenate byte-for-byte to ff103r_104r_transcription.txt "
          f"({len(all_tokens)} tokens, {len(obs_counts)} distinct symbols, {obs_counts['3']} '3' separators)")
    print(f"3. Mechanical decryption: 72/72 tagged body lines in ff103r_104r_decryption.md reproduced identically (4,071 letters, 0 unkeyed)")
    print(f"4. Retrospective 45-sym : {retro_covered}/{len(all_tokens)} Pass-2 tokens ({100*retro_share:.2f}%) covered by 45-symbol alphabetic+function core")
    print(f"5. Permutation control  : true windowed 4-gram hits = {true_hits}/{len(true_stream)-3} ({100*true_hits/(len(true_stream)-3):.1f}%) "
          f"vs {n_shuf} shuffles mean={mean_shuf:.1f}, SD={sd_shuf:.2f}, max={max_shuf}, z=+{z_score:.2f}, p={p_emp:.6f}")
    print(f"6. Reading & alignment  : 4,071/4,071 mechanical letters recovered in order; {len(word_tokens)-len(hole_words)}/{len(word_tokens)} = "
          f"{sure_share:.4f} regex ({len(hole_words)} verified markers: 4 slips + 15 inflections; {v10_note})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
