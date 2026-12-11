#!/usr/bin/env python3
"""
Deterministic verifier for targets/hpbk1896/impossiblebearclaw/
(Cyphersolver Catalogue Nos. 2646, 2575, 2577: Ottoman Mabeyn-i Humayun System B).

Checks:
1. SHA256SUMS.txt integrity across all packaged files (zero raw images, no profile.json).
2. Unix LF (zero CRLF) across all non-timestamped text files.
3. Pre-holdout and pre-siblings FreeTSA RFC 3161 freeze manifests and .tsr presence.
4. Exact 1-for-1 consistency between key.tsv and SIGN-MAP.tsv.
5. Byte-for-byte reproducibility of unedited_decode.txt from transcription_v1.txt + key.tsv.
6. Strict Stage 05b verbatim word_audit.tsv check:
   - 100% sheet-level token coverage & exact start-end line-range match
   - NO 1-character sure words (except standalone conjunction و on token 36)
   - Zero [code]/? holes, zero {clear} tokens, exact verbatim key.tsv match
   - Every sure word passes reference/ottoman_lexicon_arabic.txt + chancery supplement + Ottoman suffixes
   - Separate counts reported for (a) 6 bare Cat. 2646, (b) 24 System B, (c) HPBK:688 (0 sure).
7. Official tools/holdout manifests (MANIFEST_v1/v2/v3.sha256) and RESULT_v1/v2/v3.json
   (9,999-control permutation tests, p <= 0.0001).
"""
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent

CAT2646_BARE = {"527", "546", "580", "587", "602", "644"}
CURATED_2LETTER = {
    "بر", "بو", "شو", "او", "هر", "هم", "يا", "ده", "دن", "نه", "يه", "له",
    "لر", "كي", "ال", "ان", "از", "اك", "صو", "بش", "دم", "حق", "حد", "خط",
    "حل", "رد", "شر", "شك", "فن", "كل", "كم", "من",
}
CHANCERY_SUPPLEMENT = {
    "همايون", "شاهانه", "پادشاهي", "استخدام", "ضياع", "ويرمك", "ويرمكسزين",
    "نزد", "مسلم", "متناسب", "مستريح", "منشرح", "هميشه", "چوال", "اولمق",
    "اولوب", "اولديغي", "اولملري", "اكلاشلديغدن", "اكلاشلديغندن", "چوريه",
    "چوريهجكي", "ميدان", "مقاتله", "نشات", "پيغمبر", "ذيشان", "اعتقاد",
    "بغداد", "بصره", "عطوفي", "رويت", "درايت", "تحسين", "خشنودي", "مظهريت",
    "دعاي", "بالخير", "تكرار", "لوندرا", "انكليز", "هندلي", "زنكين", "ميسيونر",
    "خلافت", "معظمه", "سلطنت", "سنيه", "اسلاميه", "محذور", "حديده", "صنعا",
    "عسير", "يمن", "ولايت", "شقي", "فريق", "مصر", "عساكر", "اراده", "معلوم",
    "مذكور", "اقامه", "بيورلمس", "بيورلمدر", "قلنمق", "قلنديغندن", "سريعا",
    "تجاوز", "بولنمق", "اداره", "اعطا", "عليه", "السؤال", "السوال", "جكي",
    "ايدلمك", "كوندرلمك", "مفسد", "يتشمسي", "يتشمسنه", "قرق", "بيك", "بچق",
    "ايه", "واقع", "واقعدن", "مظهر", "حزن", "كدر", "ذره", "قدر", "عبوديت",
    "سعي", "همت", "موافق", "رضاي", "شام", "بك", "علي", "نقل", "صرف", "نظر",
    "ينه", "محل", "تحت", "نظارت", "طابور", "زياده", "سفك", "دما", "بينده",
    "موجب", "اهالي", "ايمان", "راضي", "اوله", "ميورم", "اصل", "شدت", "طرف",
    "بومثلو", "لوا", "سنه", "وقف", "پاره", "اوزرينه", "عموم", "معاش", "اوزره",
    "عسكر", "طريق", "امور", "مصلحت", "اشعار", "عرض", "شفره", "تلغراف",
    "واليسي", "مابين", "افندي", "پاشا", "طوغريدن", "ايديلن", "ايدن", "اولان",
    "ايتديكي", "ايتمك", "ايله", "جوار", "ادملر", "كوندريله", "كوندريلهرك",
    "بونلرك", "اهل", "شوكت", "امير", "قونوسي", "معلا", "بشقه", "حقنده", "بوندن",
    "سعادت", "در", "مرسول", "عرضي", "سرعسكري", "مقام", "حضرت", "لدي",
}
OTTOMAN_SUFFIXES = (
    "لريله", "لردن", "سزين", "سيله", "سنك", "سنه", "لري", "لره", "لر",
    "ده", "دن", "نك", "نه", "يه", "يي", "يى", "له", "سي", "ي", "ك", "ه", "م",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def norm_ar(s: str) -> str:
    s = s.strip()
    s = s.replace("\u200c", "").replace("\u200d", "").replace("\u0640", "")
    s = re.sub(r"[\u064b-\u065f\u0670]", "", s)
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    s = s.replace("ى", "ي").replace("ی", "ي").replace("ک", "ك").replace("ة", "ه")
    s = s.replace("ؤ", "و").replace("ئ", "ي")
    s = re.sub(r"\s+", " ", s)
    return s


def load_base_lex():
    base = set(CURATED_2LETTER) | {norm_ar(w) for w in CHANCERY_SUPPLEMENT}
    lex_path = BASE / "reference" / "ottoman_lexicon_arabic.txt"
    assert lex_path.exists(), "Missing reference/ottoman_lexicon_arabic.txt"
    for line in lex_path.read_text(encoding="utf-8").splitlines():
        w = norm_ar(line)
        if len(w) >= 3:
            base.add(w)
    return base


def in_ottoman_lexicon(word: str, base_lex: set) -> bool:
    nw = norm_ar(word)
    if not nw:
        return False
    if " " in nw:
        return all(in_ottoman_lexicon(p, base_lex) for p in nw.split())
    if nw == "و":
        return True
    if len(nw) < 2:
        return False
    if nw in base_lex:
        return True
    for s1 in OTTOMAN_SUFFIXES:
        if nw.endswith(s1) and len(nw) - len(s1) >= 2:
            st1 = nw[: -len(s1)]
            if (len(st1) >= 3 or st1 in CURATED_2LETTER) and st1 in base_lex:
                return True
            for s2 in OTTOMAN_SUFFIXES:
                if st1.endswith(s2) and len(st1) - len(s2) >= 2:
                    st2 = st1[: -len(s2)]
                    if (len(st2) >= 3 or st2 in CURATED_2LETTER) and st2 in base_lex:
                        return True
    return False


def check_sha256sums():
    assert not (BASE / "profile.json").exists(), "profile.json must be omitted in contributor subfolder"
    sums_path = BASE / "SHA256SUMS.txt"
    assert sums_path.exists(), "Missing SHA256SUMS.txt"
    checked = 0
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split("  ", 1)
        p = BASE / rel
        assert p.exists(), f"Missing file in SHA256SUMS.txt: {rel}"
        assert p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".tif", ".tiff"}, f"Raw image forbidden: {rel}"
        actual = sha256_file(p)
        assert actual == digest, f"SHA-256 mismatch for {rel}: {actual} != {digest}"
        checked += 1
    print(f"[PASS] SHA256SUMS.txt verified ({checked} files, zero raw images, no profile.json).")


def check_unix_lf():
    checked = 0
    for p in sorted(BASE.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(BASE).as_posix()
        if rel.startswith("verification/") or rel.startswith("protocol/"):
            continue
        if p.suffix.lower() in {".md", ".txt", ".tsv", ".py", ".json", ".sha256"}:
            raw = p.read_bytes()
            assert b"\r" not in raw, f"CRLF detected in {rel}"
            checked += 1
    print(f"[PASS] Unix LF verified across {checked} text files (zero CRLF).")


def check_protocol_freezes():
    proto = BASE / "protocol"
    for name in ["SHA256SUMS_PRE_HOLDOUT.txt", "SHA256SUMS_PRE_SIBLINGS.txt"]:
        p = proto / name
        tsr = proto / (name + ".tsr")
        assert p.exists() and p.stat().st_size > 0, f"Missing {p}"
        assert tsr.exists() and tsr.stat().st_size > 0, f"Missing FreeTSA {tsr}"
    print("[PASS] Pre-holdout and pre-siblings FreeTSA RFC 3161 freezes present.")


def load_key_and_check_signmap():
    key_rows = {}
    with (BASE / "key.tsv").open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            key_rows[r["code"]] = r
    sm_rows = {}
    with (BASE / "SIGN-MAP.tsv").open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            sm_rows[r["sign"]] = r
    assert set(key_rows.keys()) == set(sm_rows.keys()), "key.tsv and SIGN-MAP.tsv code sets differ"
    for c, r in key_rows.items():
        sr = sm_rows[c]
        assert sr["value"] == r["ottoman"] and sr["status"] == r["status"], f"Mismatch on code {c}"
    anchored = sum(1 for r in key_rows.values() if r["status"] == "anchored" and r["ottoman"] != "?")
    print(f"[PASS] key.tsv <-> SIGN-MAP.tsv 1-for-1 match ({len(key_rows)} codes, {anchored} anchored).")
    return key_rows


def check_unedited_decode(key_rows):
    trans_lines = (BASE / "transcription_v1.txt").read_text(encoding="utf-8").splitlines()
    dec_lines = (BASE / "unedited_decode.txt").read_text(encoding="utf-8").splitlines()
    assert len(trans_lines) == len(dec_lines), "Line count mismatch"
    sheet_streams = defaultdict(list)
    line_count = 0
    for tl, dl in zip(trans_lines, dec_lines):
        if tl.startswith("#") or not tl.strip():
            assert tl == dl, f"Header mismatch: {tl} != {dl}"
            continue
        prefix, body = tl.split(": ", 1)
        toks = re.findall(r"\{[^}]+\}|\S+", body)
        exp_dec = []
        for t in toks:
            if t.startswith("{") and t.endswith("}"):
                exp_dec.append(t)
            else:
                r = key_rows.get(t)
                if r and r["status"] == "anchored" and r["ottoman"] and r["ottoman"] != "?":
                    exp_dec.append(r["ottoman"])
                else:
                    exp_dec.append(f"[{t}]")
        expected_line = f"{prefix}: " + " ".join(exp_dec)
        assert dl == expected_line, f"unedited_decode.txt mismatch at {prefix}"
        m = re.match(r"HPBK_(\d+)_L(\d+)", prefix)
        assert m, f"Unexpected prefix: {prefix}"
        iid, ln = m.group(1), int(m.group(2))
        for t in toks:
            sheet_streams[iid].append((ln, t))
        line_count += 1
    print(f"[PASS] unedited_decode.txt matches transcription_v1.txt + key.tsv byte-for-byte ({line_count} lines).")
    return sheet_streams


def check_word_audit(sheet_streams, key_rows, base_lex):
    by_sheet = defaultdict(list)
    counts = defaultdict(lambda: {"sure": 0, "hole": 0, "clear": 0})
    with (BASE / "word_audit.tsv").open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            iid = r["item_id"]
            by_sheet[iid].append(r)
            st = r["status"]
            assert st in {"sure", "hole", "clear"}, f"Unknown status {st}"
            counts[iid][st] += 1
            toks = re.findall(r"\{[^}]+\}|\S+", r["token_span"])
            if st == "sure":
                assert iid != "688", "HPBK:688 must have 0 sure words under System B"
                assert not any(t.startswith("{") for t in toks), f"clear token inside sure row: {r}"
                dec_pieces = []
                for t in toks:
                    kr = key_rows.get(t)
                    assert kr and kr["status"] == "anchored" and kr["ottoman"] != "?", f"unanchored code in sure row: {r}"
                    dec_pieces.append(kr["ottoman"])
                joined = "".join(dec_pieces)
                assert "[" not in joined and "?" not in joined, f"hole inside sure row: {r}"
                nj = norm_ar(joined)
                nr = norm_ar(r["reading_word"])
                assert nj == nr, f"Non-verbatim sure word at {iid} L{r['line']}: {joined!r} != {r['reading_word']!r}"
                if len(nr) == 1:
                    assert nr == "و" and toks == ["36"], f"Forbidden 1-char sure fragment at {iid} L{r['line']}: {r}"
                assert in_ottoman_lexicon(nr, base_lex), f"Sure word not in Ottoman lexicon+suffixes at {iid} L{r['line']}: {nr!r}"

    assert set(by_sheet.keys()) == set(sheet_streams.keys()), "word_audit.tsv sheet set differs from transcription_v1.txt"
    for iid, exp_stream in sheet_streams.items():
        pos = 0
        for r in by_sheet[iid]:
            toks = re.findall(r"\{[^}]+\}|\S+", r["token_span"])
            seg_slice = exp_stream[pos : pos + len(toks)]
            assert [t for _, t in seg_slice] == toks, f"Token mismatch in {iid} at pos {pos}: {toks}"
            l0, l1 = seg_slice[0][0], seg_slice[-1][0]
            exp_lstr = str(l0) if l0 == l1 else f"{l0}-{l1}"
            assert r["line"] == exp_lstr, f"Line range mismatch in {iid}: {r['line']} != {exp_lstr}"
            pos += len(toks)
        assert pos == len(exp_stream), f"Incomplete token coverage in {iid}: {pos} != {len(exp_stream)}"

    bare_s = sum(counts[i]["sure"] for i in CAT2646_BARE)
    bare_h = sum(counts[i]["hole"] for i in CAT2646_BARE)
    sysb_s = sum(counts[i]["sure"] for i in sheet_streams if i != "688")
    sysb_h = sum(counts[i]["hole"] for i in sheet_streams if i != "688")
    h688_s = counts["688"]["sure"]
    h688_h = counts["688"]["hole"]
    print(
        f"[PASS] Strict Stage 05b verbatim word_audit.tsv verified (100% token coverage, zero 1-char fragments):\n"
        f"       (a) 6 bare Cat. 2646 sheets:  sure={bare_s}, hole={bare_h} ({bare_s / max(1, bare_s + bare_h):.1%})\n"
        f"       (b) 24 System B sheets:       sure={sysb_s}, hole={sysb_h} ({sysb_s / max(1, sysb_s + sysb_h):.1%})\n"
        f"       (c) HPBK:688 (separate key):  sure={h688_s}, hole={h688_h} (0.0%)"
    )


def check_holdout_results():
    verif = BASE / "verification"
    for v in ["v1", "v2", "v3"]:
        mf = verif / f"MANIFEST_{v}.sha256"
        tsr = verif / f"MANIFEST_{v}.sha256.tsr"
        res = verif / f"RESULT_{v}.json"
        assert mf.exists() and tsr.exists() and res.exists(), f"Missing {v} holdout artifacts"
        data = json.loads(res.read_text(encoding="utf-8"))
        assert data["controls"]["n"] == 9999, f"Expected 9999 controls in {v}"
        assert data["p_empirical"] <= 0.0001 + 1e-9, f"p_empirical > 0.0001 in {v}"
        print(
            f"[PASS] RESULT_{v}.json: metric={data['metric']} score={data['score']:.4f} "
            f"z={data['z']:.2f} p={data['p_empirical']:.4f} verdict={data['verdict']}"
        )


def main():
    check_sha256sums()
    check_unix_lf()
    check_protocol_freezes()
    key_rows = load_key_and_check_signmap()
    base_lex = load_base_lex()
    sheet_streams = check_unedited_decode(key_rows)
    check_word_audit(sheet_streams, key_rows, base_lex)
    check_holdout_results()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
