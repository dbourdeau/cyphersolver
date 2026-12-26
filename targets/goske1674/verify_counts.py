#!/usr/bin/env python3
"""Reproducible strict count, decryption, words table, and shuffle check for goske1674.

Reads ONLY transcription.txt and key.tsv to compute:
  1. Unedited mechanical output -> decryption.txt
  2. Strict word-by-word table (46/58 exact, 11 marked 1674 writer slips, 1 doubtful prefix G19) -> words.tsv
  3. Token counts (268 total, 208 inside exact words, 250 individual written tokens exact)
  4. Repeat-increment rule check (263/268 = 98.13%)
  5. Cross-check against reading.md (58 words, 46 exact, 12 marked, 0 unmarked)

Optional: --shuffles runs 10,000-trial shuffled-capital and shuffled-number permutation tests
against VOC 4010 clear vocabulary (when data/224/txt/4010.txt is locally available).
"""
import csv
import random
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALIAS = {"U": "V", "J": "I", "IJ": "Y", "[?L/Z]": "L"}

# Manuscript line/scan metadata and English glosses for all 58 cipher words
META = {
    "G01": ("train", "L01", "1046", "that"),
    "G02": ("train", "L01", "1046", "so"),
    "G03": ("train", "L01", "1046", "long"),
    "G04": ("train", "L01", "1046", "the"),
    "G05": ("train", "L01", "1046", "flagstaff"),
    "G06": ("train", "L02", "1046", "on"),
    "G07": ("train", "L02", "1046", "the"),
    "G08": ("train", "L02", "1046", "Lion's"),
    "G09": ("train", "L02", "1046", "Head"),
    "G10": ("train", "L02-L03", "1046", "erected"),
    "G11": ("train", "L03", "1046", "sighted"),
    "G12": ("train", "L03", "1046", "is"),
    "G13": ("train", "L04", "1046", "even/although"),
    "G14": ("train", "L04", "1046", "with"),
    "G15": ("train", "L04", "1046", "or"),
    "G16": ("train", "L04-L05", "1046", "without"),
    "G17": ("train", "L05", "1046", "flag"),
    "G18": ("train", "L05", "1046", "a"),
    "G19": ("train", "L05", "1046", "sure"),
    "G20": ("train", "L05-L06", "1046", "sign"),
    "G21": ("train", "L06", "1046", "shall"),
    "G22": ("train", "L06", "1046", "be"),
    "G23": ("train", "L06", "1046", "of"),
    "G24": ("train", "L07", "1046", "good condition"),
    "G25": ("train", "L07", "1046", "but/whereas"),
    "G26": ("holdout", "L07", "1046", "gone"),
    "G27": ("holdout", "L07-L08", "1046", "being"),
    "G28": ("holdout", "L08", "1046", "ill"),
    "G29": ("holdout", "L08", "1046", "standing (qvalick gebakent = things stand ill)"),
    "G30": ("holdout", "L09", "1046", "on account of"),
    "G31": ("holdout", "L09", "1046", "the"),
    "G32": ("holdout", "L09", "1046", "return"),
    "G33": ("holdout", "L09", "1046", "fleet"),
    "G34": ("holdout", "L10", "1046", "can"),
    "G35": ("holdout", "L10", "1046", "continually"),
    "G36": ("holdout", "L10", "1046", "no"),
    "G37": ("holdout", "L11", "1046", "ordinary"),
    "G38": ("holdout", "L11", "1046", "flag"),
    "G39": ("holdout", "L11", "1046", "fly"),
    "G40": ("holdout", "L12", "1046", "flagstaff"),
    "G41": ("holdout", "L12", "1046", "flag"),
    "G42": ("holdout", "L13", "1046", "on"),
    "G43": ("holdout", "L13", "1046", "the"),
    "G44": ("holdout", "L13", "1046", "Robben"),
    "G45": ("holdout", "L13-L14", "1046", "Island"),
    "G46": ("holdout", "L15", "1046", "flagstaff"),
    "G47": ("holdout", "L16", "1046", "chopped down"),
    "G48": ("holdout", "L16", "1046", "exceedingly (overgroote)"),
    "G49": ("holdout", "L17", "1046", "great"),
    "G50": ("holdout", "L17", "1046", "difficulty"),
    "G51": ("holdout", "L17", "1046", "back/again"),
    "G52": ("holdout", "L18", "1046", "up"),
    "G53": ("holdout", "L18", "1046", "to"),
    "G54": ("holdout", "L18", "1046", "bring"),
    "G55": ("holdout", "L19", "1047", "to"),
    "G56": ("holdout", "L19", "1047", "Batavia"),
    "G57": ("holdout", "L19", "1047", "and"),
    "G58": ("holdout", "L19-L20", "1047", "Ceylon"),
}

# Verified 1674 writer slips (11) and 1 doubtful capital prefix (G19): (marked_reading, proposed_correction, status, note)
NON_EXACT = {
    "G02": ("s[o]", "SO (73 -> 37)", "writer_slip_reversal", "MS writes 73 (>72), two-digit reversal of 37 (=O under B); Dutch 'zevenendertig'"),
    "G10": ("[o]pgerict", "OPGERICT (10 -> 13)", "writer_slip_single_number", "MS writes 10 (=N under K) instead of 13 (=O under K); perseverated 10=O from preceding G09(L) KOP"),
    "G14": ("m[e]t", "MET (60 -> 64)", "writer_slip_single_number", "MS writes 60 (=C under H, anomalous mod 3 == 0) instead of 64 (=E under H)"),
    "G19": ("[?seker]", "SEKER (prefix L -> Z)", "doubtful_prefix", "Both blind AI readers and Craig Vander Galien (round-9 blind eye check G04) read L (EQWQD); Z (SEKER) came only from later 4x enlarged comparison against clear Zijnde (L16); stays doubtful and uncounted"),
    "G24": ("w[e]lstant", "WELSTANT (43 -> 34)", "writer_slip_reversal", "MS writes 43 (=H under S), two-digit reversal of 34 (=E under S); Dutch 'vierendertig'"),
    "G28": ("qv[a]lick", "QVALICK (43 -> 34)", "writer_slip_reversal", "MS writes 43 (=D under O), two-digit reversal of 34 (=A under O); Dutch 'vierendertig'"),
    "G32": ("retov[r]", "RETOVR (32 -> 23)", "writer_slip_reversal", "MS writes 32 (=V under K), two-digit reversal of 23 (=2nd R under K); Dutch 'drieentwintig'"),
    "G38": ("vl[a]g", "VLAG (omitted 37)", "writer_slip_omission", "MS writes N:22:67:55 = VLG, omitting 37 (=A under N)"),
    "G41": ("vla[g]", "VLAG (64 -> 61)", "writer_slip_single_number", "MS writes 64 (=H under L) instead of 61 (=G under L); +1 letter / perseverated final 64 from G40 STENG"),
    "G45": ("Eilan[t]", "EILANT (43 -> 34)", "writer_slip_reversal", "MS writes 43 (=X under H), two-digit reversal of 34 (=T under H); third 'vierendertig' reversal"),
    "G46": ("[?steng]", "STENG (prefix Q -> K)", "writer_slip_prefix", "MS writes Q before exact 5 numbers 25:28:58:10:64 of G40(K) STENG; syntax after 'om dat de' requires STENG"),
    "G48": ("[?over]", "OVER (omitted 22)", "writer_slip_omission", "MS writes N:4:49:13 = OER before GROOTE MOEITE; VOC 4008/4009 verbatim 'niet als met overgroote moeijten' (15 hits vs 0 genuine oer) supports omitted 22 (=V under N)"),
}


def load_key():
    rows = list(csv.DictReader((HERE / "key.tsv").open(encoding="utf-8"), delimiter="\t"))
    alpha = "".join(r["letter"].strip() for r in rows)
    assert len(alpha) == 24, f"Expected 24-letter alphabet, got {len(alpha)}"
    return alpha


def load_transcription():
    words = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split(None, 2)
        lab, prefix, rest = parts[0], parts[1], parts[2]
        wid = lab.split(".")[1]
        nums = [int(x) for x in re.findall(r"\d+", rest)]
        words.append((lab, wid, prefix, nums))
    return words


def decode_word(alpha, prefix, nums):
    shift = alpha.index(ALIAS.get(prefix, prefix))
    return "".join(alpha[((n - 1) // 3 + shift) % 24] if 1 <= n <= 72 else "?" for n in nums)


def main():
    alpha = load_key()
    words = load_transcription()
    assert len(words) == 58, f"Expected 58 cipher words, got {len(words)}"

    # Verify repeat-increment rule (k-th occurrence of base b in word uses 3*b + k)
    ord_ok = 0
    ord_anoms = []
    tot_tokens = 0
    distinct_nums = set()

    dec_pairs = []
    tsv_rows = []
    exact_words = 0
    exact_train = 0
    exact_holdout = 0
    exact_word_tokens = 0
    indiv_exact_tokens = 0
    slip_words = 0

    for lab, wid, prefix, nums in words:
        lit = decode_word(alpha, prefix, nums)
        dec_pairs.append(f"{wid}={lit}")
        tot_tokens += len(nums)
        distinct_nums.update(nums)

        seen = {}
        for pos, n in enumerate(nums):
            b = (n - 1) // 3
            exp_r = seen.get(b, 0) % 3
            got_r = (n - 1) % 3
            if 1 <= n <= 72 and got_r == exp_r:
                ord_ok += 1
            else:
                ord_anoms.append((wid, prefix, pos, n, lit[pos]))
            seen[b] = seen.get(b, 0) + 1

        split, line_ref, scan, gloss = META[wid]
        if wid in NON_EXACT:
            marked, proposed, status, note = NON_EXACT[wid]
            counted = "no"
            slip_words += 1
            if status in ("writer_slip_reversal", "writer_slip_single_number"):
                indiv_exact_tokens += len(nums) - 1
            elif status == "writer_slip_omission":
                indiv_exact_tokens += len(nums)
            # writer_slip_prefix (G46) and doubtful_prefix (G19) add 0 to indiv_exact_tokens
        else:
            marked = lit
            proposed = ""
            status = "exact"
            counted = "yes"
            note = ""
            exact_words += 1
            exact_word_tokens += len(nums)
            indiv_exact_tokens += len(nums)
            if split == "train":
                exact_train += 1
            else:
                exact_holdout += 1

        tsv_rows.append({
            "word_id": wid,
            "split": split,
            "line": line_ref,
            "scan": scan,
            "prefix": prefix,
            "numbers": ":".join(str(n) for n in nums),
            "literal_decode": lit,
            "marked_reading": marked,
            "proposed_correction": proposed,
            "counted_strict": counted,
            "status": status,
            "gloss_en": gloss,
            "note": note,
        })

    # Write unedited mechanical decryption.txt
    dec_lines = [
        "# Mechanical key output (key.tsv applied unchanged to transcription.txt, nothing corrected).",
        "# Out-of-range 73 in G02 is rendered '?'; doubtful prefix [?L/Z] in G19 uses the blind consensus L (EQWQD; Z would give SEKER);",
        "# all 11 writer slips from 1674 appear verbatim as decoded.",
        "",
        "== 1674-06-02 (1.04.02 inv. 4010, scans 1046-1047, fols. 900r-900v) ==",
        " ".join(dec_pairs),
        "",
    ]
    (HERE / "decryption.txt").write_text("\n".join(dec_lines), encoding="utf-8", newline="\n")

    # Write words.tsv
    cols = [
        "word_id", "split", "line", "scan", "prefix", "numbers",
        "literal_decode", "marked_reading", "proposed_correction",
        "counted_strict", "status", "gloss_en", "note",
    ]
    with (HERE / "words.tsv").open("w", newline="\n", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(tsv_rows)

    # Cross-check reading.md spans word count (ignoring comment lines)
    rd_lines = [l for l in (HERE / "reading.md").read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith("#")]
    spans = re.findall(r"⟦([^⟧]+)⟧", "\n".join(rd_lines))
    rd_words = [tok for sp in spans for tok in sp.split()]
    assert len(rd_words) == 58, f"Expected 58 cipher words inside ⟦...⟧ in reading.md, got {len(rd_words)}"
    rd_marked = sum(1 for w in rd_words if "[" in w)
    assert rd_marked == 12, f"Expected 12 bracketed words in reading.md, got {rd_marked}"

    assert exact_words == 46 and slip_words == 12 and tot_tokens == 268
    assert exact_word_tokens == 208 and indiv_exact_tokens == 250 and ord_ok == 263

    print(f"Strict count (transcription.txt + key.tsv alone): {exact_words}/{len(words)} ({100*exact_words/len(words):.2f}%) exact, {slip_words} uncounted (11 writer slips + 1 doubtful prefix G19)")
    print(f"Split breakdown: train G01-G25 = {exact_train}/25 exact, locked holdout G26-G58 = {exact_holdout}/33 exact")
    print(f"Tokens: {tot_tokens} total ({len(distinct_nums)} distinct), {exact_word_tokens}/{tot_tokens} ({100*exact_word_tokens/tot_tokens:.2f}%) in exact words, {indiv_exact_tokens}/{tot_tokens} ({100*indiv_exact_tokens/tot_tokens:.2f}%) individual written tokens exact")
    print(f"Repeat-increment rule: {ord_ok}/{tot_tokens} ({100*ord_ok/tot_tokens:.2f}%) exact; 5 anomalies: {ord_anoms}")
    print(f"reading.md check: {len(rd_words)} cipher words in ⟦...⟧ ({len(rd_words)-rd_marked} exact, {rd_marked} bracketed holes)")

    if "--shuffles" in sys.argv:
        voc_path = HERE.parents[3] / "data/224/txt/4010.txt"
        if not voc_path.exists():
            print(f"Skipping --shuffles: {voc_path} not present")
            return
        txt = voc_path.read_text(encoding="utf-8", errors="replace")
        pages = re.split(r"(?=#\+ NL-HaNA_1\.04\.02_4010_\d+\.xml)", txt)
        clean = "\n".join(
            pg for pg in pages if not any(f"4010_{s}.xml" in pg[:120] for s in ("1045", "1046", "1047", "1048"))
        ).upper().replace("J", "I").replace("U", "V")
        voc_words = {w for w, c in Counter(re.findall(r"[A-Z]+", clean)).items() if c >= 2 and len(w) >= 3}

        real_hits = sum(decode_word(alpha, p, ns) in voc_words for _, _, p, ns in words)
        rng = random.Random(20261225)
        n_perm = 10000
        prefs = [p for _, _, p, _ in words]
        pref_ge = 0
        pref_null = []
        for _ in range(n_perm):
            ps = prefs[:]
            rng.shuffle(ps)
            c = sum(decode_word(alpha, p, ns) in voc_words for p, (_, _, _, ns) in zip(ps, words))
            pref_null.append(c)
            if c >= real_hits:
                pref_ge += 1

        flat = [n for _, _, _, ns in words for n in ns]
        num_ge = 0
        num_null = []
        for _ in range(n_perm):
            sh = flat[:]
            rng.shuffle(sh)
            i = 0
            c = 0
            for _, _, p, ns in words:
                L = len(ns)
                if decode_word(alpha, p, sh[i:i + L]) in voc_words:
                    c += 1
                i += L
            num_null.append(c)
            if c >= real_hits:
                num_ge += 1

        print(f"Shuffle check (10,000 trials, VOC 4010 >=2x len>=3, 58 words with G19=L): real={real_hits}/58")
        print(f"  Shuffled capitals: mean={sum(pref_null)/n_perm:.3f}, max={max(pref_null)}, ge={pref_ge}/{n_perm} (p={(pref_ge+1)/(n_perm+1):.6f})")
        print(f"  Shuffled numbers : mean={sum(num_null)/n_perm:.3f}, max={max(num_null)}, ge={num_ge}/{n_perm} (p={(num_ge+1)/(n_perm+1):.6f})")

        words57 = [w for w in words if w[1] != "G19"]
        real57 = sum(decode_word(alpha, p, ns) in voc_words for _, _, p, ns in words57)
        rng57 = random.Random(20261225)
        prefs57 = [p for _, _, p, _ in words57]
        p57_ge, p57_null = 0, []
        for _ in range(n_perm):
            ps = prefs57[:]
            rng57.shuffle(ps)
            c = sum(decode_word(alpha, p, ns) in voc_words for p, (_, _, _, ns) in zip(ps, words57))
            p57_null.append(c)
            if c >= real57:
                p57_ge += 1
        flat57 = [n for _, _, _, ns in words57 for n in ns]
        n57_ge, n57_null = 0, []
        for _ in range(n_perm):
            sh = flat57[:]
            rng57.shuffle(sh)
            i = 0
            c = 0
            for _, _, p, ns in words57:
                L = len(ns)
                if decode_word(alpha, p, sh[i:i + L]) in voc_words:
                    c += 1
                i += L
            n57_null.append(c)
            if c >= real57:
                n57_ge += 1
        print(f"Shuffle check (10,000 trials, VOC 4010 >=2x len>=3, 57 words excluding G19): real={real57}/57")
        print(f"  Shuffled capitals: mean={sum(p57_null)/n_perm:.3f}, max={max(p57_null)}, ge={p57_ge}/{n_perm} (p={(p57_ge+1)/(n_perm+1):.6f})")
        print(f"  Shuffled numbers : mean={sum(n57_null)/n_perm:.3f}, max={max(n57_null)}, ge={n57_ge}/{n_perm} (p={(n57_ge+1)/(n_perm+1):.6f})")


if __name__ == "__main__":
    main()
