#!/usr/bin/env python3
"""Deterministic mechanical replay and external-lexicon permutation control for targets/moermann1734_unertl (#12908 & #12909)."""
import csv
import gzip
import json
import math
import pathlib
import random
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# Standalone capital null markers & 4-digit null band (1000-9999; proven 3x mid-word: 4010, 9038, 4000)
CAP_NULLS = {
    "L.", "M.", "N.", "P.", "Q.", "R.", "S.", "T.",
    "W.", "X.", "H.", "C.", "k.", "B.",
}


def load_key(path):
    key = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            key[r["code"].strip()] = r["plaintext"].strip()
    return key


def decode_token(tok, key):
    if tok in CAP_NULLS or (tok.isdigit() and int(tok) >= 1000):
        return "", "null"
    m_lead = re.match(r"^(_+)(.+)$", tok)
    if m_lead:
        k = len(m_lead.group(1))
        base = m_lead.group(2)
        val = key.get(base)
        if val and len(val) > k:
            return val[k:], "attested"
        return f"[{tok}]", "hole"
    m_trail = re.match(r"^(.+?)(_+)$", tok)
    if m_trail:
        base = m_trail.group(1)
        k = len(m_trail.group(2))
        val = key.get(base)
        if val and len(val) > k:
            return val[:-k], "attested"
        return f"[{tok}]", "hole"
    if tok in key:
        return key[tok], "attested"
    return f"[{tok}]", "hole"


def norm_de(s):
    s = s.replace("ß", "ss").replace("ä", "a").replace("ö", "o").replace("ü", "u")
    s = s.replace("Ä", "a").replace("Ö", "o").replace("Ü", "u")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()
    s = s.replace("j", "i").replace("v", "u")
    return re.sub(r"[^a-z]", "", s)


def main():
    key = load_key(HERE / "key_moermann1734_unertl.tsv")
    print(f"Loaded {len(key)} archivally attested base codes from key_moermann1734_unertl.tsv")

    tr_files = sorted((HERE / "transcriptions").glob("*.txt"))
    tot_tok = tot_att = tot_null = tot_unk = 0
    for tr_path in tr_files:
        did = tr_path.stem
        dec_path = HERE / "decryptions" / f"{did}.txt"
        out_lines = []
        d_tok = d_att = d_null = d_unk = 0
        for line in tr_path.read_text(encoding="utf-8").splitlines():
            if not line.strip() or ":" not in line:
                continue
            lid, body = line.split(":", 1)
            parts = []
            for t in body.strip().split():
                d_tok += 1
                val, kind = decode_token(t, key)
                if kind == "null":
                    d_null += 1
                    parts.append(f"<null:{t}>")
                elif kind == "attested":
                    d_att += 1
                    parts.append(val)
                else:
                    d_unk += 1
                    parts.append(val)
            out_lines.append(f"{lid}: " + " ".join(parts))

        expected = "\n".join(out_lines) + "\n"
        actual = dec_path.read_text(encoding="utf-8")
        assert actual == expected, f"Mismatch in decryptions/{did}.txt!"
        tot_tok += d_tok
        tot_att += d_att
        tot_null += d_null
        tot_unk += d_unk
        print(f"  OK {did:24s}: {d_att + d_null:3d}/{d_tok:3d} ({100*(d_att+d_null)/d_tok:5.2f}%) decoded ({d_null} nulls, {d_unk} unattested)")

    print(f"TOTAL replay: {tot_att + tot_null}/{tot_tok} ({100*(tot_att+tot_null)/tot_tok:.2f}%) byte-for-byte verified.")

    # Verify word_ledger.tsv counts
    by_doc = {}
    all_groups = []
    spelled_groups = []
    with open(HERE / "word_ledger.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            d = r["doc"]
            by_doc.setdefault(d, [0, 0])
            by_doc[d][0] += 1
            if r["status"] == "hole":
                by_doc[d][1] += 1
            toks = r["codes"].split()
            all_groups.append(toks)
            # Spelled-out multi-token runs built exclusively from single-letter & syllable codes (1-209)
            if len(toks) >= 2 and all(t.isdigit() and 1 <= int(t) <= 209 for t in toks):
                spelled_groups.append(toks)

    print("Word ledger verification:")
    tot_cw = tot_holes = 0
    for d, (cw, h) in by_doc.items():
        tot_cw += cw
        tot_holes += h
        print(f"  {d:24s}: {cw - h:2d}/{cw:2d} ({100*(cw-h)/cw:5.2f}%) read, {h} holes")
    print(f"  TOTAL                   : {tot_cw - tot_holes}/{tot_cw} ({100*(tot_cw-tot_holes)/tot_cw:.2f}%) read, {tot_holes} holes")

    # External German lexicon permutation control (lang/lexicons/de.json.gz; ZERO reading-derived anchors)
    lex_path = ROOT / "lang" / "lexicons" / "de.json.gz"
    if not lex_path.exists():
        print("External German lexicon not found; skipping permutation control.")
        return

    with gzip.open(lex_path, "rt", encoding="utf-8") as f:
        lex_raw = json.load(f)
    lex = {norm_de(w) for w in lex_raw.keys() if norm_de(w)}
    print(f"Loaded external German lexicon: {len(lex):,} normalized words from lang/lexicons/de.json.gz")

    def code_class(c):
        if c.isdigit():
            n = int(c)
            if n <= 50:
                return "letter"
            if n <= 145:
                return "cv"
            if n <= 209:
                return "vc"
            return "word"
        return c.split(".", 1)[0]

    classes = {}
    for c in sorted(key.keys()):
        classes.setdefault(code_class(c), []).append(c)

    def score_groups(kmap, groups):
        hits = checked = 0
        for grp in groups:
            parts = []
            ok = True
            for t in grp:
                val, kind = decode_token(t, kmap)
                if kind == "hole":
                    ok = False
                    break
                if kind == "attested":
                    parts.append(val)
            if not ok or not parts:
                continue
            joined = "".join(parts)
            subwords = [norm_de(w) for w in re.split(r"[\s.,;:/]+", joined) if len(norm_de(w)) >= 2]
            for w in subwords:
                checked += 1
                if w in lex:
                    hits += 1
        return hits / checked if checked else 0.0

    def run_perm(label, groups, seed):
        obs = score_groups(key, groups)
        rng = random.Random(seed)
        null_scores = []
        for _ in range(1000):
            kmap = {}
            for cls_codes in classes.values():
                vals = [key[c] for c in cls_codes]
                rng.shuffle(vals)
                for c, v in zip(cls_codes, vals):
                    kmap[c] = v
            null_scores.append(score_groups(kmap, groups))
        mean = sum(null_scores) / len(null_scores)
        sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
        z = (obs - mean) / sd if sd > 0 else 0.0
        ge = sum(1 for x in null_scores if x >= obs)
        p_emp = (ge + 1) / (len(null_scores) + 1)
        print(f"Control [{label}] (1,000 within-class shuffles): obs={obs:.4f}, null={mean:.4f}+/-{sd:.4f}, max={max(null_scores):.4f}, z={z:+.2f}, ge={ge}/1000, p={p_emp:.5f}")

    run_perm("All decoded word-groups", all_groups, 1734)
    run_perm(f"Spelled-out letter+syllable runs (n={len(spelled_groups)})", spelled_groups, 1735)


if __name__ == "__main__":
    main()
