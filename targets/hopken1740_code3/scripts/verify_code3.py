#!/usr/bin/env python3
"""
Deterministic master verifier for Hopken & Carlson Code 3 (1000-2999),
Riksarkivet R0003582 (catalogue 1771) — complete 63-page bare October 1740 Secret Riksdag Relation (416R-447R).
Relative-path only (no hardcoded local paths). Deterministic across PYTHONHASHSEED and python3 -O.

Checks:
  1. Verifies all 25 frozen SHA-256 checksums: key_frozen_1741.tsv, key.tsv, key_raw_em_v4.tsv,
     all 13 glossed TSV files (12 EM inputs + 1 6-line excerpt file), and all 9 untouched blind_pass_*.txt files (416-447).
  2. Dual independent blind held-out DP tests (key_frozen_1741.tsv unchanged, 500 sorted shuffles, seed=42):
       (a) June 1740 dispatch (R0003582 images 365R-367L, different year, same volume)
       (b) Sept-Dec 1742 dispatch (R0003637 images 476-563, 5 batches, different year & different volume!)
  3. Enforces automated blind_pass_* vs transcription_* digit diff: 100% of post-decode digit edits retain '?'.
  4. Handles NNNN000 enciphered numerals cleanly (group NNNN + clear 000), checks exact cipher & digit-preserving
     clear-text equality, requires exact decryption_*.txt rebuild, and runs a 3-point non-assert tamper self-test.
  5. Reports strict word-level counts leading with VERBATIM ONLY (both raw tokens and rejoined hyphenated words,
     both with and without ?-flagged digits), plus untouched raw EM (key_raw_em_v4.tsv) comparison and cross-chunk
     guess contradiction audit.
"""
import argparse
import collections
import hashlib
import os
import random
import re
import sys

TRANS = str.maketrans({
    "å": "a", "ä": "a", "à": "a", "â": "a",
    "ö": "o", "ô": "o",
    "é": "e", "è": "e", "ê": "e", "ë": "e",
    "î": "i", "ï": "i", "j": "i",
    "ü": "u", "û": "u", "ù": "u",
    "w": "v", "ç": "c",
})

# Exact verified (line_id, number) literal clear-text calendar years / quantities (never global suppression)
CLEAR_YEARS = {
    ("417L_16", "1738"),
    ("419L_12", "1738"),
    ("420L_05", "1742"),
    ("431R_03", "1737"),
    ("432L_05", "1738"),
    ("435L_09", "1738"),
    ("442R_01", "1734"),
    ("442R_04", "1737"),
    ("443L_08", "2000"),
    ("447R_07", "1740"),
}

FROZEN_SHA256 = {
    "key_frozen_1741.tsv": "8066f561c98069e6ffc08eec91c3bef91ff0e313abeabded0e496516013bf7ae",
    "heldout_1740_365_367.tsv": "17a3b125896424cd133c188a4b269afc00e05719b9e98562f95bb874b2ceef68",
    "train_A_493_495.tsv": "d78e8b8f149a2c5be387b215ee4f9a797d98e7a7117203cb450332461afbf391",
    "train_B_496_497.tsv": "3fb3c5c667685a3d1e2d6f5ff1fa30dd7f5237dac0fbabfccc5f1eb8abde64ac",
    "train_C_498_499.tsv": "a4e08d0aaf9f7010eea9910d9668f5928d34e5b9b9f8d0641a0de37e988c750f",
    "train_D_500_502.tsv": "e4ef180f1ede170ba4cb5cab86c3b68e4a5ae666a04c310e1380faabec7db0bc",
    "train_jul1740_B.tsv": "be65a0ef04ee2c53a4a26ae6479fe78baac35b8214080f3b88325c73bd147f21",
    "train_jul1740_remaining.tsv": "67ca02ec3238ad4655a06bb1051dc6513f15bd4444dfbbaaa72f4cea7d10729e",
    "gloss_369_374_excerpts.tsv": "1619c4ac8c220519c432d6b9cfa6201bcc33710ba70fe9f44bac177064b493b7",
    "train_1742_A.tsv": "542c0f25197f39031a3611d2b56fa152908a9538aef29eaab761b9f5ab044aa9",
    "train_1742_B.tsv": "11e61356d1fe7223a8fc6774142df7fca3d2494798dd8f0e1aabdd4404a20e13",
    "train_1742_C.tsv": "ff93052a4298c89b8aaba4329a9d9ec6990e660ce2d5e62e86b12cfa4af0eb35",
    "train_1742_D.tsv": "9ced0f6ad056dd12dc49d2f169dd3368ac3fef778e57d20d3eda1e5860a59194",
    "train_1742_E.tsv": "e7e74b7cffcdfc950a551b6e84c1331d7c0490ae3a601c25564810aa25bb3edd",
    "key.tsv": "86272e0d70dc4d21e04be7b6504e76c7e1143cdd0706dca63a0ca3084755f339",
    "key_raw_em_v4.tsv": "f6daf660de6221838cc08acfbc218d6c7ad1826a89b7d467d7b8d5bec8b1bd18",
    "blind_pass_416_417.txt": "2c93000c7622649a11570b35581c7df0fe959fd0dc6c6452c05a82ef2b991ef2",
    "blind_pass_418_421.txt": "52feb504618eec4ffce271d8db1157c98e0479cdb79fc33355c341bc623bc524",
    "blind_pass_422_425.txt": "7e6d77f20c7ae6f0d568b68348816718968f1d9d0a26d4b3e88cb319d246fbe3",
    "blind_pass_426_429.txt": "9d37051344a3251e063623ac24a2d972f926ecaada46d3f6e6b7eb3b67b8c678",
    "blind_pass_430_433.txt": "430c95db9c8d6c65e7146ff087efe1e2666330bed4495f5d896a5df84fbc6b1d",
    "blind_pass_434_437.txt": "6fc3b897d34c7bf716bd105b67ac994883cce5fcfaca1ee81b243d6644520b33",
    "blind_pass_438_441.txt": "9f2b943ba35a8267f8a36ef000b3d6557dbe911f9bbc3d85af55fdafcf87b0e2",
    "blind_pass_442_445.txt": "f81dff0b9abb6333d9bad3d075654aace05222d1d02e65a6daa45b9a4e8546f9",
    "blind_pass_446_447.txt": "681fc96518d69c93ce9cdf29b5001d25f339b880f8cba653708704d92d09ec1a",
}

CHUNKS = [
    "416_417",
    "418_421",
    "422_425",
    "426_429",
    "430_433",
    "434_437",
    "438_441",
    "442_445",
    "446_447",
]

GRP_PAT = re.compile(r"(?<!\d)([12]\d{3})([°\"'\?]*)(?=(?:000(?!\d))|(?!\d))")


def norm_chars(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower().translate(TRANS))


def norm_clear(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower().translate(TRANS))


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_key(path: str) -> dict[str, str]:
    key = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n\r")
            if not line or line.startswith("#") or line.startswith("group\t"):
                continue
            p = line.split("\t")
            key[p[0]] = p[1]
    return key


def expand_abbr_heldout(s: str) -> str:
    s = s.lower()
    s = re.sub(r"\beders\s+k(?:ongl)?\.?\s*m(?:aj)?\.?:?t:?s?\b", "eders kongl majt", s)
    s = re.sub(r"\be\.?\s*k\.?\s*m\.?:?t:?s?\b", "eders kongl majt", s)
    s = re.sub(r"\bk(?:ongl)?\.?\s*m(?:aj)?\.?:?t:?s?\b", "kongl majt", s)
    s = re.sub(r"\bott(?:om)?\.?:?\s*p(?:ort)?\.?:?s?\b", "ottom porten", s)
    s = re.sub(r"\bst\.?\s*vizir", "storvizir", s)
    s = re.sub(r"\bamb(?:r|r:s|rs|ass)?\.?\b", "ambassadeur", s)
    return s


def load_heldout_blocks(paths, max_block_groups: int = 40):
    raw = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            for i, line in enumerate(f):
                line = line.rstrip("\n\r")
                if not line or line.startswith("#"):
                    continue
                p = line.split("\t")
                if i == 0 and p[0].lower() == "loc":
                    continue
                if len(p) < 3:
                    continue
                groups = re.findall(r"\b[12]\d{3}\b", p[2])
                text = norm_chars(expand_abbr_heldout(p[1]))
                if groups and text:
                    raw.append((p[0], text, groups))
    blocks = []
    cur_t, cur_g = [], []
    prev_p = None
    for loc, text, groups in raw:
        m = re.match(r"^(\d+[LR])_(\d+)([ab])?$", loc)
        parsed = (m.group(1), int(m.group(2)), m.group(3) or "") if m else None
        can_merge = False
        if cur_g and prev_p and parsed:
            if prev_p[0] == parsed[0] and parsed[1] == prev_p[1] + 1 and prev_p[2] != "a" and parsed[2] != "b":
                if len(cur_g) + len(groups) <= max_block_groups:
                    can_merge = True
        if not can_merge and cur_g:
            blocks.append(("".join(cur_t), list(cur_g)))
            cur_t, cur_g = [], []
        cur_t.append(text)
        cur_g.extend(groups)
        prev_p = parsed
    if cur_g:
        blocks.append(("".join(cur_t), list(cur_g)))
    return blocks


def score_heldout(blocks, key):
    total = known = hits = 0
    for text, groups in blocks:
        T = len(text)
        total += len(groups)
        known += sum(1 for g in groups if g in key)
        NEG = -10**9
        dp = [NEG] * (T + 1)
        dp[0] = 0.0
        for g in groups:
            ndp = [NEG] * (T + 1)
            val = key.get(g)
            vnorm = norm_chars(val) if val else None
            vl = len(vnorm) if vnorm else 0
            for t in range(T + 1):
                cur = dp[t]
                if cur <= NEG / 2:
                    continue
                if vnorm and vl > 0 and t + vl <= T and text[t:t + vl] == vnorm:
                    cand = cur + 1.0
                    if cand > ndp[t + vl]:
                        ndp[t + vl] = cand
                for L in range(1, min(12, T - t) + 1):
                    cand = cur - 0.0001 * L
                    if cand > ndp[t + L]:
                        ndp[t + L] = cand
            dp = ndp
        best = dp[T] if dp[T] > NEG / 2 else max(dp)
        hits += max(0, int(round(best))) if best > NEG / 2 else 0
    return total, known, hits


def run_heldout_eval(label: str, paths, frozen_key: dict[str, str], shuffles: int, seed: int):
    blocks = load_heldout_blocks(paths)
    tot, known, real_hits = score_heldout(blocks, frozen_key)
    rng = random.Random(seed)
    keys_sorted = sorted(frozen_key.keys())
    vals_sorted = [frozen_key[k] for k in keys_sorted]
    shuf_scores = []
    for _ in range(shuffles):
        sv = list(vals_sorted)
        rng.shuffle(sv)
        shuf_scores.append(score_heldout(blocks, dict(zip(keys_sorted, sv)))[2])
    ge_real = sum(1 for s in shuf_scores if s >= real_hits)
    p_bound = (ge_real + 1) / (shuffles + 1)
    print(f"  [{label}] Groups: {tot} | Known in frozen 1741 key: {known} ({100*known/tot:.1f}%)")
    print(f"    Exact DP matches: {real_hits}/{tot} ({100*real_hits/tot:.1f}% of all, {100*real_hits/known:.1f}% of known)")
    print(
        f"    Shuffled control ({shuffles} shuffles, seed={seed}): "
        f"mean={sum(shuf_scores)/len(shuf_scores):.2f}, max={max(shuf_scores)}, "
        f">=real={ge_real}/{shuffles} (p <= {p_bound:.4f})"
    )


def parse_transcription_line(loc: str, body: str, key: dict[str, str]):
    tokens, clear_chunks, out_parts = [], [], []
    pos = 0
    for m in GRP_PAT.finditer(body):
        g, suf = m.group(1), m.group(2) or ""
        if (loc, g) in CLEAR_YEARS:
            continue
        if m.start() > pos:
            seg = body[pos:m.start()]
            clear_chunks.append(seg)
            out_parts.append(seg)
        has_q = "?" in suf
        if g in key:
            tokens.append(("K", norm_chars(key[g]), has_q))
            out_parts.append(key[g])
        else:
            tokens.append(("U", g, has_q))
            out_parts.append(f"[{g}]")
        pos = m.end()
    if pos < len(body):
        seg = body[pos:]
        clear_chunks.append(seg)
        out_parts.append(seg)
    return tokens, norm_clear(" ".join(clear_chunks)), "".join(out_parts)


def parse_marked_line(body: str):
    clear_chunks = [cm.group(1) for cm in re.finditer(r"\[CLEAR:\s*([^\]]*)\]", body)]
    body_c = re.sub(r"\[CLEAR:[^\]]*\]", " ", body)
    joined_w = re.sub(r"Kongl\.\s*Maj:t", "KonglMajt", body_c)
    raw_words = [w for w in joined_w.split() if re.search(r"[A-Za-zåäöÅÄÖ0-9]", w)]
    tok_pat = re.compile(r"(\{\+[^}]+\}|\{[^}/]+/[^}]+\}|\[\?[^\]]+\]|\[\d{4}\])")

    def word_to_elems(w):
        elems = []
        pos = 0
        for m in tok_pat.finditer(w):
            if m.start() > pos:
                c = norm_chars(w[pos:m.start()])
                if c:
                    elems.append(("C", c))
            tok = m.group(1)
            if tok.startswith("{+"):
                pass
            elif tok.startswith("{"):
                c = norm_chars(tok[1:-1].split("/", 1)[0])
                if c:
                    elems.append(("C", c))
            elif tok.startswith("[?"):
                elems.append(("G", tok[2:-1]))
            else:
                elems.append(("H", tok[1:-1]))
            pos = m.end()
        if pos < len(w):
            c = norm_chars(w[pos:])
            if c:
                elems.append(("C", c))
        return elems

    elems, words_info = [], []
    for w in raw_words:
        if re.search(r"\[\d{4}\]", w):
            cat = "hole"
        elif re.search(r"\[\?[^\]]+\]", w):
            cat = "guessed"
        elif re.search(r"\{[^}]+\}", w):
            cat = "repaired"
        else:
            cat = "verbatim"
        we = word_to_elems(w)
        elems.extend(we)
        char_len = sum(len(v) for k, v in we if k == "C")
        words_info.append((w, cat, char_len))
    return elems, norm_clear(" ".join(clear_chunks)), words_info


def collapse_mech(seq):
    out, buf, q_pos = [], [], []
    c_idx = 0
    for kind, val, has_q in seq:
        if kind == "K":
            buf.append(val)
            if has_q:
                q_pos.extend(range(c_idx, c_idx + len(val)))
            c_idx += len(val)
        else:
            if buf:
                out.append(("C", "".join(buf)))
                buf = []
            out.append(("U", val))
    if buf:
        out.append(("C", "".join(buf)))
    return out, set(q_pos)


def collapse_mark(seq):
    out, buf = [], []
    for kind, val in seq:
        if kind == "C":
            buf.append(val)
        else:
            if buf:
                out.append(("C", "".join(buf)))
                buf = []
            out.append((kind, val))
    if buf:
        out.append(("C", "".join(buf)))
    return out


def compare_streams(mech_seq, mark_seq):
    a, q_pos = collapse_mech(mech_seq)
    b = collapse_mark(mark_seq)
    if len(a) != len(b):
        return False, f"segment count mismatch: mech={len(a)} vs mark={len(b)}", q_pos, []
    guess_pairs = []
    for i, ((ka, va), (kb, vb)) in enumerate(zip(a, b)):
        if ka == "C":
            if kb != "C" or va != vb:
                return False, f"seg {i}: mech={va!r} vs mark={vb!r}", q_pos, []
        else:
            if kb == "H":
                if va != vb:
                    return False, f"seg {i}: hole code mech={va} vs mark={vb}", q_pos, []
            elif kb == "G":
                guess_pairs.append((va, vb))
            else:
                return False, f"seg {i}: unknown {va} mapped to {kb}:{vb}", q_pos, []
    return True, "EXACT MATCH (0 unmarked departures)", q_pos, guess_pairs


def load_lines(path: str):
    out, order = {}, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n\r")
            if not line or line.startswith("#") or line.startswith("- "):
                continue
            m = re.match(r"^(\d+[LR]_\d+):\s*(.*)$", line)
            if not m:
                raise ValueError(f"Unparsed line in {path}: {line!r}")
            out[m.group(1)] = m.group(2)
            order.append(m.group(1))
    return out, order


def verify_chunk(base_dir: str, chunk: str, key: dict[str, str], raw_key: dict[str, str], write_dec: bool = False):
    b_path = os.path.join(base_dir, f"blind_pass_{chunk}.txt")
    t_path = os.path.join(base_dir, f"transcription_{chunk}.txt")
    m_path = os.path.join(base_dir, f"marked_{chunk}.txt")
    d_path = os.path.join(base_dir, f"decryption_{chunk}.txt")

    b_lines, _ = load_lines(b_path)
    t_lines, t_order = load_lines(t_path)
    m_lines, m_order = load_lines(m_path)
    if t_order != m_order:
        raise RuntimeError(f"[{chunk}] Line IDs differ between transcription and marked!")

    # Enforce 100% ?-flag retention on post-decode digit edits
    digit_edits = 0
    for loc in t_order:
        if loc not in b_lines:
            continue
        bg = [(m.group(1), m.group(2)) for m in GRP_PAT.finditer(b_lines[loc]) if (loc, m.group(1)) not in CLEAR_YEARS]
        tg = [(m.group(1), m.group(2)) for m in GRP_PAT.finditer(t_lines[loc]) if (loc, m.group(1)) not in CLEAR_YEARS]
        if len(bg) != len(tg):
            raise RuntimeError(f"[{chunk}] Group count changed between blind_pass and transcription on {loc}: {len(bg)} vs {len(tg)}!")
        for (b0, _), (t0, ts) in zip(bg, tg):
            if b0 != t0:
                digit_edits += 1
                if "?" not in ts:
                    raise RuntimeError(f"[{chunk}] Post-decode digit edit on {loc} ({b0}->{t0}) lacks '?' flag!")

    all_mech, all_mark, all_words, all_tc, all_mc = [], [], [], [], []
    raw_att = 0
    dec_out = [
        f"# Mechanical group-by-group decryption of {chunk} using key.tsv ({len(key)} entries).",
        f"# Generated deterministically by verify_code3.py from transcription_{chunk}.txt.",
        "",
    ]
    strict_per_line = True
    for loc in t_order:
        mtok, tclear, dec_str = parse_transcription_line(loc, t_lines[loc], key)
        raw_tok, _, _ = parse_transcription_line(loc, t_lines[loc], raw_key)
        raw_att += sum(1 for k, _, _ in raw_tok if k == "K")
        melems, mclear, winfo = parse_marked_line(m_lines[loc])
        if strict_per_line:
            ok, msg, _, _ = compare_streams(mtok, melems)
            if not ok:
                raise RuntimeError(f"[{chunk}] Cipher mismatch on {loc}: {msg}")
            if tclear != mclear:
                raise RuntimeError(f"[{chunk}] Clear mismatch on {loc}: {tclear!r} vs {mclear!r}")
        dec_out.append(f"{loc}: {dec_str}")
        all_mech.extend(mtok)
        all_mark.extend(melems)
        all_words.extend(winfo)
        all_tc.append(tclear)
        all_mc.append(mclear)

    if "".join(all_tc) != "".join(all_mc):
        raise RuntimeError(f"[{chunk}] Stream clear-text mismatch!")
    ok_all, msg_all, q_pos, guess_pairs = compare_streams(all_mech, all_mark)
    if not ok_all:
        raise RuntimeError(f"[{chunk}] Stream check failed: {msg_all}")

    # 3-point non-assert tamper self-test (first, middle, last cipher segment; safe under python3 -O)
    c_indices = [idx for idx, (k, v) in enumerate(all_mark) if k == "C" and v]
    for pos_idx in (c_indices[0], c_indices[len(c_indices) // 2], c_indices[-1]):
        tampered = list(all_mark)
        v = tampered[pos_idx][1]
        tampered[pos_idx] = ("C", ("x" if v[0] != "x" else "z") + v[1:])
        ok_tamp, _, _, _ = compare_streams(all_mech, tampered)
        if ok_tamp:
            raise RuntimeError(f"[{chunk}] Tamper self-test FAILED at index {pos_idx}!")

    dec_text = "\n".join(dec_out) + "\n"
    if write_dec:
        with open(d_path, "w", encoding="utf-8") as f:
            f.write(dec_text)
    else:
        if not os.path.exists(d_path):
            raise RuntimeError(f"[{chunk}] Required decryption file missing: {d_path}")
        disk_lines = [l for l in open(d_path, encoding="utf-8").read().splitlines() if l and not l.startswith("#")]
        gen_lines = [l for l in dec_out if l and not l.startswith("#")]
        if disk_lines != gen_lines:
            raise RuntimeError(f"[{chunk}] decryption_{chunk}.txt does not match mechanical rebuild!")

    counts = {"verbatim": 0, "repaired": 0, "guessed": 0, "hole": 0}
    verb_no_q = 0
    c_off = 0
    word_q = []
    for w, cat, clen in all_words:
        counts[cat] += 1
        has_q = any((c_off + j) in q_pos for j in range(clen))
        word_q.append((w, cat, has_q))
        if cat == "verbatim" and not has_q:
            verb_no_q += 1
        c_off += clen

    # Rejoined hyphenated word count
    prio = {"hole": 3, "guessed": 2, "repaired": 1, "verbatim": 0}
    rj_tot = rj_verb = rj_no_q = 0
    i = 0
    while i < len(word_q):
        w, cat, hq = word_q[i]
        cats = [cat]
        qs = [hq]
        while (w.endswith("-") or w.endswith("=")) and i + 1 < len(word_q):
            i += 1
            w2, cat2, hq2 = word_q[i]
            w = w[:-1] + w2
            cats.append(cat2)
            qs.append(hq2)
        worst = max(cats, key=lambda c: prio[c])
        rj_tot += 1
        if worst == "verbatim":
            rj_verb += 1
            if not any(qs):
                rj_no_q += 1
        i += 1

    tot_g = len(all_mech)
    att_g = sum(1 for k, _, _ in all_mech if k == "K")
    q_g = sum(1 for _, _, hq in all_mech if hq)
    return {
        "chunk": chunk,
        "lines": len(t_order),
        "tot_g": tot_g,
        "att_g": att_g,
        "raw_att": raw_att,
        "q_g": q_g,
        "digit_edits": digit_edits,
        "tot_w": sum(counts.values()),
        "verbatim": counts["verbatim"],
        "verb_no_q": verb_no_q,
        "repaired": counts["repaired"],
        "guessed": counts["guessed"],
        "hole": counts["hole"],
        "rj_tot": rj_tot,
        "rj_verb": rj_verb,
        "rj_no_q": rj_no_q,
        "guess_pairs": guess_pairs,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shuffles", type=int, default=500)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--write-decryptions", action="store_true")
    ap.add_argument("--chunk", type=str, default=None, help="Verify a single chunk only (fast worker mode)")
    args = ap.parse_args()

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    if args.chunk:
        key = load_key(os.path.join(base, "key.tsv"))
        raw_key = load_key(os.path.join(base, "key_raw_em_v4.tsv"))
        r = verify_chunk(base, args.chunk, key, raw_key, write_dec=args.write_decryptions)
        print(
            f"PASS (EXACT PER-LINE MATCH: 0 unmarked departures, {r['digit_edits']} ?-edits) [{args.chunk}]\n"
            f"  Lines: {r['lines']} | Groups: {r['att_g']}/{r['tot_g']} ({100*r['att_g']/r['tot_g']:.2f}%, raw={100*r['raw_att']/r['tot_g']:.2f}%)\n"
            f"  Raw words: {r['tot_w']} | Verbatim: {r['verbatim']} ({100*r['verbatim']/r['tot_w']:.1f}%) | No-?: {r['verb_no_q']} ({100*r['verb_no_q']/r['tot_w']:.1f}%) | Rep: {r['repaired']} | Guess: {r['guessed']} | Holes: {r['hole']}\n"
            f"  Rejoined:  {r['rj_tot']} | Verbatim: {r['rj_verb']} ({100*r['rj_verb']/r['rj_tot']:.1f}%) | No-?: {r['rj_no_q']} ({100*r['rj_no_q']/r['rj_tot']:.1f}%)"
        )
        return 0

    print("=== 1. FROZEN SHA-256 INTEGRITY CHECKS ===")
    for fname, exp in FROZEN_SHA256.items():
        got = sha256_file(os.path.join(base, fname))
        if got != exp:
            print(f"  FAIL {fname:30s} expected={exp} got={got}")
            return 1
        print(f"  PASS {fname:30s} {got}")

    print("\n=== 2. DUAL INDEPENDENT BLIND HELD-OUT TESTS (key_frozen_1741.tsv unchanged) ===")
    frozen_key = load_key(os.path.join(base, "key_frozen_1741.tsv"))
    run_heldout_eval(
        "June 1740 (R0003582 365R-367L)",
        [os.path.join(base, "heldout_1740_365_367.tsv")],
        frozen_key,
        args.shuffles,
        args.seed,
    )
    run_heldout_eval(
        "Sept-Dec 1742 (R0003637 476-563, 5 batches)",
        [os.path.join(base, f"train_1742_{t}.tsv") for t in ("A", "B", "C", "D", "E")],
        frozen_key,
        args.shuffles,
        args.seed,
    )

    key = load_key(os.path.join(base, "key.tsv"))
    raw_key = load_key(os.path.join(base, "key_raw_em_v4.tsv"))
    print(f"\n=== 3. COMPLETE 63-PAGE BARE OCT 1740 VERIFICATION (key={len(key)} entries; raw_em_v4={len(raw_key)} entries) ===")

    G = {k: 0 for k in ("lines", "tot_g", "att_g", "raw_att", "q_g", "digit_edits", "tot_w", "verbatim", "verb_no_q", "repaired", "guessed", "hole", "rj_tot", "rj_verb", "rj_no_q")}
    guess_map = collections.defaultdict(set)
    for ch in CHUNKS:
        r = verify_chunk(base, ch, key, raw_key, write_dec=args.write_decryptions)
        for k in G:
            G[k] += r[k]
        for g, val in r["guess_pairs"]:
            guess_map[g].add(norm_chars(val))
        print(
            f"  [{ch}] PASS (0 unmarked, {r['digit_edits']:2d} ?-edits) | {r['lines']:3d} lines | "
            f"grps={r['att_g']:4d}/{r['tot_g']:4d} ({100*r['att_g']/r['tot_g']:5.1f}%, raw={100*r['raw_att']/r['tot_g']:5.1f}%) | "
            f"raw_w={r['tot_w']:3d}: verb={r['verbatim']:3d} ({100*r['verbatim']/r['tot_w']:5.1f}%), "
            f"no-?={r['verb_no_q']:3d} ({100*r['verb_no_q']/r['tot_w']:5.1f}%), "
            f"rj_verb={r['rj_verb']:3d}/{r['rj_tot']:3d} ({100*r['rj_verb']/r['rj_tot']:5.1f}%), "
            f"rep={r['repaired']:2d}, guess={r['guessed']:2d}, holes={r['hole']:2d}"
        )

    conflicts = {g: sorted(vs) for g, vs in sorted(guess_map.items()) if len(vs) > 1}
    print(f"\n=== 4. CROSS-CHUNK GUESS CONSISTENCY AUDIT ===")
    print(f"  Distinct guessed groups: {len(guess_map)} | Conflicting guesses across chunks: {len(conflicts)}")
    for g, vs in conflicts.items():
        print(f"    CONFLICT {g}: {vs}")

    print("\n=== 5. GRAND TOTAL — COMPLETE BARE OCT 1740 RIKSDAG RELATION (416R-447R, 63 PAGES) ===")
    print(f"  Manuscript lines:     {G['lines']} | Post-decode digit edits (all ?-flagged): {G['digit_edits']}/{G['tot_g']} ({100*G['digit_edits']/G['tot_g']:.2f}%)")
    print(
        f"  Groups attested:      curated key.tsv = {G['att_g']}/{G['tot_g']} ({100*G['att_g']/G['tot_g']:.2f}%) | "
        f"uncurated raw EM v4 = {G['raw_att']}/{G['tot_g']} ({100*G['raw_att']/G['tot_g']:.2f}%) | ?-flagged = {G['q_g']}"
    )
    print(
        f"  Cipher words (raw):   {G['tot_w']} | Strictly verbatim: {G['verbatim']} ({100*G['verbatim']/G['tot_w']:.1f}%) | "
        f"Excl. ?-digits: {G['verb_no_q']} ({100*G['verb_no_q']/G['tot_w']:.1f}%) | "
        f"Repaired: {G['repaired']} | Guessed: {G['guessed']} | Holes: {G['hole']}"
    )
    print(
        f"  Cipher words (rejoin):{G['rj_tot']} | Strictly verbatim: {G['rj_verb']} ({100*G['rj_verb']/G['rj_tot']:.1f}%) | "
        f"Excl. ?-digits: {G['rj_no_q']} ({100*G['rj_no_q']/G['rj_tot']:.1f}%)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
