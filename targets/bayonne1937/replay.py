#!/usr/bin/env python3
"""bayonne1937 — Two bare Clave Bayon homophonic telegrams of January 1937:
  - 027942_f50: AHE 0001/027942 frame 50 (13 January 1937, Bilbao Presidency -> Bayonne)
  - 034_05237_f1: AHE 034/05237 frame 1 (19-20 January 1937, Hacienda / Torre <-> Bayonne)

Key: Clave Bayon (83 valid two-figure pairs published by Mikel García Larragan,
post CDXXXVI, 18 November 2026, plus 6-word correction 87 = C established here;
single-word proposals 84 = H and 30 = Q and unresolved 74 are kept out of the strict key).

Run directly:
  python3 replay.py --check
  python3 replay.py --write

Also exposes DIVIDED, POLYPHONY, SOURCES, mechanical(), and reading() for docs/_replay.py.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv and key.json",
    "transcription": "texts/*/transcription.txt",
    "reading": "texts/*/reading.md (verified against words.tsv)",
}
EXCLUDED_FROM_SUMS = {"profile.json", "NOTES.md", "PRIOR_ART.md", "SHA256SUMS.txt"}

# Word segmentation of each ciphertext (enciphered words only; clear words excluded).
WORDS_SPEC = {
    "027942_f50": [
        ("Interesa", "INTERESA", 8, ""),
        ("proporcione", "PROPORCIONE", 11, ""),
        ("Federico", "FEDERICO", 8, "confirms 87=C (1/6)"),
        ("Llano", "LLANO", 5, ""),
        ("ido", "IDO", 3, ""),
        ("a", "A", 1, ""),
        ("ésa", "ESA", 3, ""),
        ("en", "EN", 2, ""),
        ("motonave", "MOTONAVE", 8, ""),
        ("S.", "S", 1, ""),
        ("Asarta", "ASARTA", 6, ""),
        ("doce", "DOCE", 4, ""),
        ("cuchillas", "CUCHILLAS", 9, "confirms 87=C (2/6)"),
        ("IAB", "IAB", 3, "model mark (Mauser Spezial JAB)"),
        ("ochocientos", "OCHOCIENTOS", 11, "confirms 87=C (3/6)"),
        ("dieciséis", "DIECISEIS", 9, "confirms 87=C (4/6)"),
        ("AM", "AM", 2, "model mark suffix"),
        ("doce", "DOCE", 4, ""),
        ("[?cuchillas]", "CUC?ILLAS", 9, "confirms 87=C (5/6); 84=H single-word proposal (hole)"),
        ("IA", "IA", 2, "model mark (Mauser Spezial JA)"),
        ("ochocientos", "OCHOCIENTOS", 11, ""),
        ("quince", "QUINCE", 6, ""),
        ("M", "M", 1, "model mark suffix"),
        ("para", "PARA", 4, ""),
        ("[?máquina]", "MA?UINA", 7, "30=Q single-word proposal (hole)"),
        ("Mauser", "MAUSER", 6, ""),
        ("Especial", "ESPECIAL", 8, "confirms 87=C (6/6)"),
        ("IB[74]", "IB?", 3, "74 unresolved (hole)"),
    ],
    "034_05237_f1": [
        ("Tenemos", "TENEMOS", 7, "Run 1"),
        ("aparato", "APARATO", 7, "Run 1"),
        ("pedido", "PEDIDO", 6, "Run 1"),
        ("remitiremos{s}", "REMITIREMOSS", 12, "Run 1; run-closing doubled final S (72 16)"),
        ("cantidad", "CANTIDAD", 8, "Run 2"),
        ("de", "DE", 2, "Run 2"),
        ("billetes", "BILLETES", 8, "Run 2; corroborated by same-page reply"),
        ("ya", "YA", 2, "Run 2"),
        ("preparados", "PREPARADOS", 10, "Run 2"),
        ("telegrafíen", "TELEGRAFIEN", 11, "Run 2"),
        ("Torre{e}", "TORREE", 6, "Run 2; run-closing doubled final E (12 20)"),
    ],
}


def read(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8")


def digest(rel_path: str) -> str:
    data = (ROOT / rel_path).read_bytes().replace(b"\r", b"")
    return hashlib.sha256(data).hexdigest()


def load_key() -> tuple[dict, dict[str, str]]:
    kjson = json.loads(read("key.json"))
    kmap: dict[str, str] = dict(kjson["map"])
    assert len(kmap) == 84, len(kmap)
    assert kmap["87"] == "C"
    for open_cell in ("84", "30", "74"):
        assert open_cell not in kmap
    return kjson, kmap


KEY_JSON, KEY_MAP = load_key()


def parse_groups(rel_path: str) -> list[str]:
    lines = [
        ln.strip()
        for ln in read(rel_path).splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return re.findall(r"\b\d{5}\b", " ".join(lines))


def extract_pairs(doc: str) -> list[str]:
    groups = parse_groups(f"texts/{doc}/transcription.txt")
    if doc == "027942_f50":
        assert len(groups) == 62
        ds = "".join(groups)
        assert len(ds) == 310
        return [ds[i:i + 2] for i in range(0, len(ds), 2)]
    if doc == "034_05237_f1":
        assert len(groups) == 32
        d1 = "".join(groups[:13])
        d2 = "".join(groups[13:])
        assert len(d1) == 65 and d1[-1] == "0"
        assert len(d2) == 95 and d2[-1] == "0"
        return [d1[i:i + 2] for i in range(0, 64, 2)] + [d2[i:i + 2] for i in range(0, 94, 2)]
    raise ValueError(doc)


def tier_keys() -> dict[str, dict[str, str]]:
    """Build the four historical key tiers strictly from key.json."""
    step_i = {p: KEY_MAP[p] for p in KEY_JSON["contemporary_pair_reference"]["pairs"]}
    assert len(step_i) == 44
    step_ii_cross = {**step_i, **{p: KEY_MAP[p] for p in KEY_JSON["cross_confirmed_f50_and_05237"]}}
    assert len(step_ii_cross) == 57
    step_ii_multi = {**step_ii_cross, **{p: KEY_MAP[p] for p in KEY_JSON["intra_f50_multiword"]}}
    assert len(step_ii_multi) == 62
    step_iii_mgl_raw = {**KEY_MAP, "87": "R"}
    step_iii_combined = dict(KEY_MAP)
    return {
        "step_i_48_49": step_i,
        "step_ii_cross": step_ii_cross,
        "step_ii_multi": step_ii_multi,
        "step_iii_mgl_raw": step_iii_mgl_raw,
        "step_iii_combined": step_iii_combined,
    }


def decode_pairs(pairs: list[str], kmap: dict[str, str]) -> list[tuple[str, str | None]]:
    return [(p, kmap.get(p)) for p in pairs]


def format_decryption(doc: str) -> str:
    pairs = extract_pairs(doc)
    groups = parse_groups(f"texts/{doc}/transcription.txt")
    out = [
        f"# Unedited mechanical output of the strict 84-pair Clave Bayon key (MGL CDXXXVI + 87=C) on {doc}",
        "# Unresolved and single-word-proposal pairs (84, 30, 74) are shown as [84], [30], [74].",
    ]
    if doc == "027942_f50":
        out.append("# 62 five-digit groups = 310 digits = 155 two-figure pairs; 152 decoded, 3 open (84, 30, 74).")
        out.append("")
        for i in range(0, len(pairs), 15):
            chunk = pairs[i:i + 15]
            p_str = " ".join(chunk)
            d_str = "".join(KEY_MAP.get(p, f"[{p}]") for p in chunk)
            out.append(f"p{i+1:03d}-p{i+len(chunk):03d}  {p_str}")
            out.append(f"          {d_str}")
        out.append("")
        out.append("FULL_STREAM: " + "".join(KEY_MAP.get(p, f"[{p}]") for p in pairs))
    else:
        out.append("# 32 five-digit groups = 160 digits across 2 runs (32 pairs + '0' pad; 47 pairs + '0' pad; 79/79 decoded).")
        out.append("")
        runs = [("Run 1 (groups 1-13; trailing '0' pad)", pairs[:32], 0),
                ("Run 2 (groups 14-32; trailing '0' pad)", pairs[32:], 32)]
        for title, rpairs, offset in runs:
            out.append(f"## {title}")
            for i in range(0, len(rpairs), 16):
                chunk = rpairs[i:i + 16]
                p_str = " ".join(chunk)
                d_str = "".join(KEY_MAP.get(p, f"[{p}]") for p in chunk)
                out.append(f"p{offset+i+1:03d}-p{offset+i+len(chunk):03d}  {p_str}")
                out.append(f"          {d_str}")
            out.append("RUN_STREAM: " + "".join(KEY_MAP.get(p, f"[{p}]") for p in rpairs) + " (+0 pad)")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def build_key_tsv() -> str:
    pB = Counter(extract_pairs("027942_f50"))
    pC = Counter(extract_pairs("034_05237_f1"))
    in_48_49 = set(KEY_JSON["contemporary_pair_reference"]["pairs"])
    cross_bc = set(KEY_JSON["cross_confirmed_f50_and_05237"])
    intra_b = set(KEY_JSON["intra_f50_multiword"])
    lines = [
        "# Clave Bayon strict 84-pair key (83 valid cells from Mikel García Larragan CDXXXVI, 18 Nov 2026, plus 87=C corrected here)",
        "# Unassigned cells (16 total): single-word proposals 84=H (f50 p102) and 30=Q (f50 p134), open attested 74 (f50 p155), and 13 unused blanks.",
        "cipher\tvalue\tpriority\tmgl_cdxxxvi\tin_027942_48_49\tuses_f50\tuses_05237\tnotes",
    ]
    for code in sorted(KEY_MAP):
        val = KEY_MAP[code]
        mgl_val = "R" if code == "87" else val
        if code == "87":
            prio = "corrected_here_6_witnesses"
            note = "Corrects MGL CDXXXVI (87=R) across 6 words in 027942_f50"
        elif code in in_48_49:
            prio = "mgl_cdxxxvi_and_027942_48_49"
            note = "Confirmed on 9 Jan 1937 clear/cipher pair 027942 ff.48-49"
        elif code in cross_bc:
            prio = "mgl_cdxxxvi_cross_confirmed_f50_05237"
            note = "First published by MGL CDXXXVI; cross-confirmed between f50 and 05237"
        elif code in intra_b:
            prio = "mgl_cdxxxvi_multiword_f50"
            note = "First published by MGL CDXXXVI; attested in >=2 words of f50"
        elif code == "08":
            prio = "mgl_cdxxxvi"
            note = "First published by MGL CDXXXVI (pos-56 slip for S on 027942 f.49)"
        elif pB[code] or pC[code]:
            prio = "mgl_cdxxxvi"
            note = "First published by MGL CDXXXVI; single occurrence in bayonne1937"
        else:
            prio = "mgl_cdxxxvi_other_telegrams"
            note = "First published by MGL CDXXXVI from other Bayonne telegrams"
        lines.append(
            f"{code}\t{val}\t{prio}\t{mgl_val}\t{'yes' if code in in_48_49 else 'no'}\t{pB[code]}\t{pC[code]}\t{note}"
        )
    lines.append("# --- Open / unassigned cells (excluded from strict key) ---")
    lines.append("# 84\t[open]\tprovisional_singleton_here\tblank\tno\t1\t0\tProposed H in CUC[84]ILLAS (027942_f50 p102); uncounted")
    lines.append("# 30\t[open]\tprovisional_singleton_here\tblank\tno\t1\t0\tProposed Q in MA[30]UINA (027942_f50 p134); uncounted")
    lines.append("# 74\t[open]\tunresolved\tblank\tno\t1\t0\tUnresolved in IB[74] (027942_f50 p155); uncounted")
    lines.append("# unused_blanks (13): " + ", ".join(KEY_JSON["unused_blanks"]))
    return "\n".join(lines) + "\n"


def build_words_tsv() -> tuple[str, dict]:
    tiers = tier_keys()
    rows = [
        "doc\tword_no\tpositions\tpair_count\tpairs\tmechanical_strict\treading\t"
        "exact_step_i_48_49\texact_step_ii_cross\texact_step_ii_multi\texact_mgl_raw\texact_strict\tnotes"
    ]
    summary = {}
    for doc in ("027942_f50", "034_05237_f1"):
        pairs = extract_pairs(doc)
        spec = WORDS_SPEC[doc]
        assert sum(n for _, _, n, _ in spec) == len(pairs)
        pos = 0
        counts = Counter()
        for wi, (rd, expected, n, note) in enumerate(spec, 1):
            seg = pairs[pos:pos + n]
            p_rng = f"p{pos+1}" if n == 1 else f"p{pos+1}..p{pos+n}"
            pos += n
            mech = "".join(KEY_MAP.get(p, f"[{p}]") for p in seg)
            flags = {}
            for tname, tmap in tiers.items():
                ok = all(tmap.get(p) == ch for p, ch in zip(seg, expected))
                flags[tname] = ok
                if ok:
                    counts[tname] += 1
            rows.append(
                "\t".join([
                    doc, str(wi), p_rng, str(n), " ".join(seg), mech, rd,
                    "yes" if flags["step_i_48_49"] else "no",
                    "yes" if flags["step_ii_cross"] else "no",
                    "yes" if flags["step_ii_multi"] else "no",
                    "yes" if flags["step_iii_mgl_raw"] else "no",
                    "yes" if flags["step_iii_combined"] else "no",
                    note,
                ])
            )
        summary[doc] = {"total_words": len(spec), "total_pairs": len(pairs), **counts}
    return "\n".join(rows) + "\n", summary


def build_validation_tsv() -> str:
    lines = [
        "# model: es-modern",
        "# source: 027942_f50 (155 pairs) and 034_05237_f1 (79 pairs) under strict 84-pair Clave Bayon key (MGL CDXXXVI + 87=C; 84, 30, 74 unread)",
    ]
    for doc in ("027942_f50", "034_05237_f1"):
        for p in extract_pairs(doc):
            val = KEY_MAP.get(p, "?")
            lines.append(f"{p}\t{val}")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ docs/_replay.py adapter

def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    out = []
    for doc in ("027942_f50", "034_05237_f1"):
        pairs = extract_pairs(doc)
        if doc == "027942_f50":
            out.append((doc, [[(p, KEY_MAP.get(p)) for p in pairs]]))
        else:
            # Separate Run 1 and Run 2 around the clear inter-run Spanish passage
            out.append(("034_05237_f1_run1", [[(p, KEY_MAP.get(p)) for p in pairs[:32]]]))
            out.append(("034_05237_f1_run2", [[(p, KEY_MAP.get(p)) for p in pairs[32:]]]))
    return out


def _extract_reading_body(rel_path: str) -> str:
    lines = []
    for ln in read(rel_path).splitlines():
        s = ln.strip()
        if s == "---":
            break
        if not s or s.startswith(("#", "-", "<!--")):
            continue
        lines.append(s)
    return " ".join(lines)


def reading() -> dict[str, str]:
    b_raw = _extract_reading_body("texts/027942_f50/reading.md")
    b_clean = re.sub(r"⟨[^⟩]*⟩", " ", b_raw)
    b_clean = b_clean.replace("IB[74]", "IB#")
    b_clean = re.sub(r"\s+", " ", b_clean).strip()

    c_raw = _extract_reading_body("texts/034_05237_f1/reading.md")
    parts = re.split(r"⟨[^⟩]*⟩", c_raw)
    # parts[0] is before ⟨Bayon⟩, parts[1] is Run 1, parts[2] is Run 2
    runs = [re.sub(r"\s+", " ", p).strip() for p in parts if p.strip()]
    assert len(runs) == 2, runs
    return {
        "027942_f50": b_clean,
        "034_05237_f1_run1": runs[0],
        "034_05237_f1_run2": runs[1],
    }


def write_outputs() -> None:
    (ROOT / "key.tsv").write_text(build_key_tsv(), encoding="utf-8", newline="\n")
    for doc in ("027942_f50", "034_05237_f1"):
        (ROOT / f"texts/{doc}/decryption.txt").write_text(
            format_decryption(doc), encoding="utf-8", newline="\n"
        )
    wtsv, _ = build_words_tsv()
    (ROOT / "words.tsv").write_text(wtsv, encoding="utf-8", newline="\n")
    (ROOT / "validation.tsv").write_text(build_validation_tsv(), encoding="utf-8", newline="\n")


def check_all() -> None:
    # 1. Verify key.tsv matches key.json
    expected_key_tsv = build_key_tsv()
    assert read("key.tsv") == expected_key_tsv, "key.tsv drift from key.json"

    # 2. Verify decryption files
    for doc in ("027942_f50", "034_05237_f1"):
        assert read(f"texts/{doc}/decryption.txt") == format_decryption(doc), f"{doc} decryption drift"

    # 3. Verify words.tsv and exact binding counts
    expected_wtsv, summary = build_words_tsv()
    assert read("words.tsv") == expected_wtsv, "words.tsv drift"
    b = summary["027942_f50"]
    c = summary["034_05237_f1"]
    assert (b["total_words"], b["step_i_48_49"], b["step_ii_cross"], b["step_ii_multi"],
            b["step_iii_mgl_raw"], b["step_iii_combined"]) == (28, 4, 13, 20, 20, 25), b
    assert (c["total_words"], c["step_i_48_49"], c["step_ii_cross"], c["step_ii_multi"],
            c["step_iii_mgl_raw"], c["step_iii_combined"]) == (11, 1, 8, 8, 11, 11), c

    # 4. Verify validation.tsv
    assert read("validation.tsv") == build_validation_tsv(), "validation.tsv drift"

    # 5. Verify SHA256SUMS.txt if present
    sums_path = ROOT / "SHA256SUMS.txt"
    if sums_path.exists():
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            want, rel = line.split("  ", 1)
            assert Path(rel).name not in EXCLUDED_FROM_SUMS, f"Excluded file hashed: {rel}"
            got = digest(rel)
            assert got == want, f"SHA-256 mismatch for {rel}: {got} != {want}"

    print(
        f"OK bayonne1937 replay --check: "
        f"027942_f50 {b['step_iii_combined']}/{b['total_words']} exact words "
        f"(raw MGL {b['step_iii_mgl_raw']}/{b['total_words']}, cross {b['step_ii_cross']}/{b['total_words']}, "
        f"f48-49 {b['step_i_48_49']}/{b['total_words']}); "
        f"034_05237_f1 {c['step_iii_combined']}/{c['total_words']} exact words "
        f"(cross {c['step_ii_cross']}/{c['total_words']}, f48-49 {c['step_i_48_49']}/{c['total_words']}); "
        f"combined 36/39 (92.31%)."
    )


if __name__ == "__main__":
    if "--write" in sys.argv:
        write_outputs()
    if "--check" in sys.argv or "--write" not in sys.argv:
        check_all()
