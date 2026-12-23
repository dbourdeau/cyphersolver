#!/usr/bin/env python3
"""Independent blind verification comparison script for birago1571.

Verifies the frozen LF SHA-256 of blind_transcription.txt, maps blind cipher
glyph tokens through George Lasry's reconstructed key table
(targets/birago1571/lasry/report/images/key_2.png), and aligns the decoded
passages against the bold deciphered spans in
targets/birago1571/lasry/report/readable.md.

Note: targets/birago1571 contains no machine-readable cipher transcription
file or JSON key file (only Lasry's PDF-extracted key images key_1.png /
key_2.png, leaf crops leaf_1..6.png, and readable.md). Therefore, symbol
comparison is performed by replaying Lasry's reconstructed key_2.png table
on our frozen blind transcription and reporting exact token counts, symbol
crosswalk, line-by-line decode output, and exact aligned character agreement
against readable.md.
"""

from __future__ import annotations

import collections
import difflib
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
BLIND_PATH = HERE / "blind_transcription.txt"
READABLE_PATH = TARGET_DIR / "lasry" / "report" / "readable.md"

EXPECTED_BLIND_LF_SHA256 = (
    "c161a54ff7320ad1491887831ec13abc257ebcc41293d0d50aa8ac97d0243149"
)

# Crosswalk from our frozen blind notation to Lasry's key_2.png values.
# Note: where the manuscript reuses visually close or identical strokes for
# two plaintext values (e.g., theta-bar for r/f, double-bar cross for o/t,
# looped b/6 for s/l, plain x for l/b), we record the primary key_2.png value
# here and report the polyphone/homophone collision explicitly below.
KEY2_CROSSWALK: dict[str, tuple[str, str]] = {
    "c.": ("a", "key_2.png a row 1 (dotted c)"),
    "c": ("b", "key_2.png b row 2 (plain c)"),
    "8bar": ("a", "key_2.png a row 2 (barred 8)"),
    "λ": ("a", "key_2.png a row 3 (curled lambda without dot)"),
    "i": ("b", "key_2.png b row 1 (italic i)"),
    "o'": ("c", "key_2.png c row 1 (o with upper horn)"),
    "u": ("c", "key_2.png c row 2 (cursive u)"),
    "2": ("c", "key_2.png c row 3 (2-like glyph)"),
    "♀": ("d", "key_2.png d row 1 (cross below circle)"),
    "=": ("d", "key_2.png d row 2 (double horizontal bar)"),
    "3": ("e", "key_2.png e row 1 (digit 3)"),
    "m": ("e", "key_2.png e row 2 (italic m with dot)"),
    "+": ("e", "key_2.png e row 3 (plus sign)"),
    "4": ("f", "key_2.png f row 1 (digit 4)"),
    "ξ": ("f", "key_2.png f row 3 (xi squiggle)"),
    "o.": ("g", "key_2.png g row 1 (dotted circle)"),
    "ų": ("g", "key_2.png g row 2 (open cup with curled tail)"),
    "P": ("h", "key_2.png h row 1 (upright P)"),
    "q": ("h", "key_2.png h row 2/3 (q-loop)"),
    "M": ("i", "key_2.png i row 1 (script M)"),
    "ω": ("i", "key_2.png i row 2 (cursive omega)"),
    "z": ("i", "key_2.png i row 3 (cursive z)"),
    "x": ("l", "key_2.png l row 1 / b row 3 (plain x)"),
    "x_tail": ("l", "key_2.png l row 2 (x with descending tail)"),
    "α": ("l", "key_2.png l row 3 (cursive alpha)"),
    "Q": ("m", "key_2.png m row 1 (script Q)"),
    "6bar": ("m", "key_2.png m row 2 (barred 6)"),
    "Λ.": ("n", "key_2.png n row 1 (lambda with inner dot)"),
    "%": ("n", "key_2.png n row 2 (dot-slash-dot)"),
    "∀": ("o", "key_2.png o row 1 (inverted A)"),
    "β": ("o", "key_2.png o row 2 (tall beta)"),
    "≠": ("o", "key_2.png o row 3 (slashed equals; also t in ink)"),
    "c_rev": ("p", "key_2.png p row 1/2 (reversed c)"),
    "Δ": ("p", "key_2.png p row 3 (triangle)"),
    "n": ("q", "key_2.png q row 1 (italic n)"),
    "d": ("q", "key_2.png q row 2 (italic d)"),
    "θ=": ("r", "key_2.png r row 2 (barred theta; single-bar = f in ink)"),
    "b": ("s", "key_2.png s row 1 / l row 4 (looped b/6)"),
    "2.": ("s", "key_2.png s row 2 (flat-foot 2 with dot)"),
    "cj": ("s", "key_2.png s row 3 (c+j ligature)"),
    "φ": ("t", "key_2.png t row 1 (tall vertical-barred oval)"),
    "cy": ("t", "key_2.png t row 2 (c+y ligature)"),
    "Bbar": ("t", "key_2.png t row 3 (barred B/3; also r in ink)"),
    "r3": ("u", "key_2.png u/v row 1 (r+3 loop)"),
    "ε": ("u", "key_2.png u/v row 2 (epsilon)"),
    "Δbar": ("u", "key_2.png u/v row 3 (slashed triangle)"),
    "f": ("", "key_2.png null (tall f)"),
    "+.": ("", "key_2.png null (dotted plus)"),
    "ρ": ("", "key_2.png null (circle with vertical stem)"),
    "8": ("et", "key_2.png word sign (plain 8)"),
    # Unmapped / rare / doubtful signs in key_2.png
    "ng": ("?", "not in key_2.png (n+y ligature; rare/unidentified)"),
    "mg": ("?", "not in key_2.png (m+y ligature; rare/unidentified)"),
    "7": ("?", "not in key_2.png (digit 7; rare/unidentified)"),
    "o": ("?", "plain o without dot or horn (check o'/o.)"),
    "s": ("?", "small italic s (rare/variant)"),
    "s_arc": ("?", "short curved arc inside underline f36r.2.4"),
    "◇": ("", "end-of-folio diamond mark f36r.2.10"),
    "y": ("?", "isolated y-loop f36v.3.1"),
    "my": ("?", "struck-through m+y f36v.3.2"),
}

# Context-aware resolution for the 4 confirmed visual polyphones/homophones
# identified during raw-ink adjudication (shown alongside strict key_2 replay).
POLYPHONE_NOTES = [
    ("≠", "o (primary) / t (e.g. f36r.2.1 domandatone, f36r.2.3 altr, f36r.2.7 riferto)"),
    ("θ=", "r (double-barred) / f (single-barred, e.g. f36r.2.2 si faceua)"),
    ("b", "s (primary) / l (e.g. f37r.1.2 consilio, belagarda) / m (e.g. f36r.2.1 domandatone)"),
    ("Bbar", "t (key_2.png row 3) / r (e.g. f36r.1.2 certo, f36r.2.4 reuscir, f37r.1.2 belagarda)"),
    ("x", "l (key_2.png l row 1) / b (key_2.png b row 3, e.g. f36r.2.4 ben, f37r.1.2 belagarda)"),
    ("8", "et (word sign) / a (e.g. f37r.1.1 sia)"),
]

# Expected bold deciphered spans from targets/birago1571/lasry/report/readable.md
# (with v/u normalized to u and punctuation/spaces removed for pure letter alignment).
EXPECTED_PASSAGES: dict[str, str] = {
    "f36r.1": (
        "alaesuostratenghicertocheciestatodilpensieroetdelepratiche"
        "grandeetuisonoanchofaperleuareilredaaquestopaesetforsiancepiuauanti"
    ),
    "f36r.2": (
        "etdomandatonecheprouisionesifaceuaaquestopaeseglidisesignor"
        "biagioiouiasicurocheselrenonprouededialtramanieraaquestopaese"
        "etbenprestonereuscirafuorietloperderaforsiconqualchealtracosa"
        "dauantagioetracordateuidillocodouesiamoetdiltempocheiouidico"
        "questoilhauendomirifertolhorimandatoaturinoperuedereselie"
        "posibledicauarnequalcheparticolaritamalaesauostracredaamese"
        "questaleganonse"
    ),
    "f36v.1": (
        "parlandoneilsignorquasicomesdegnatodisequesticoionihanofatopart"
        "etlorilieuano dispesadiunomilionedorolasarebeseguitodesordenie"
        "quaealtroueetbisognaetsiguardietcomenoi"
    ),
    "f36v.2": (
        "signorgiosihadetoetsipensauadimandareilcapitanmirandola"
        "conducentsoldati"
    ),
    "f36v.3": (
        "ladificultaetsianellasarapasaralaso"
    ),
    "f37r.1": (
        "etdisubitosarebeconsiliodibelagarda"
    ),
}


def norm_alpha(s: str) -> str:
    s = s.lower().replace("v", "u")
    return re.sub(r"[^a-z]", "", s)


def parse_blind(path: pathlib.Path) -> tuple[list[tuple[str, list[str]]], list[tuple[str, int, str]]]:
    blocks: list[tuple[str, list[str]]] = []
    doubts: list[tuple[str, int, str]] = []
    cur: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            cur = line[1:-1]
            continue
        assert cur is not None
        toks = line.split()
        blocks.append((cur, toks))
        for idx, tok in enumerate(toks, 1):
            if tok.endswith("?"):
                doubts.append((cur, idx, tok))
    return blocks, doubts


def extract_readable_bold(path: pathlib.Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^##\s+", text)
    out: dict[str, list[str]] = {}
    for sec in sections[1:]:
        hdr = sec.splitlines()[0].strip()
        bolds = re.findall(r"\*\*([^*]+)\*\*", sec)
        if bolds:
            out[hdr] = " ".join(bolds)
    return {k: norm_alpha(v) for k, v in out.items()}


def main() -> int:
    raw = BLIND_PATH.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    crlf_count = raw.count(b"\r\n")
    print(f"Blind file: {BLIND_PATH.name}")
    print(f"Bytes: {len(raw)} | CRLF: {crlf_count} | LF SHA-256: {actual_sha}")
    if actual_sha != EXPECTED_BLIND_LF_SHA256:
        print(f"ERROR: SHA-256 mismatch! expected {EXPECTED_BLIND_LF_SHA256}")
        return 1
    print("SHA-256 check: PASS\n")

    blocks, doubts = parse_blind(BLIND_PATH)
    total_tokens = sum(len(t) for _, t in blocks)
    counts = collections.Counter(t.rstrip("?") for _, toks in blocks for t in toks)

    print("=== Inventory comparison ===")
    print(f"Blind lines transcribed : {len(blocks)}")
    print(f"Blind total tokens      : {total_tokens} (Lasry report: 923; delta: {total_tokens - 923:+d})")
    print(f"Blind unique base signs : {len(counts)} (Lasry report: 60; delta: {len(counts) - 60:+d})")
    print(f"Blind '?' doubtful signs: {len(doubts)}\n")

    print("=== Symbol crosswalk (blind notation -> key_2.png) ===")
    unmapped_tokens = 0
    for sym, cnt in counts.most_common():
        val, note = KEY2_CROSSWALK.get(sym, ("?", "UNLISTED"))
        disp = val if val != "" else "<null>"
        if val == "?":
            unmapped_tokens += cnt
        print(f"  {sym:8s} ({cnt:2d}x) -> {disp:6s} | {note}")
    identified = total_tokens - unmapped_tokens
    print(f"\nMapped via key_2.png: {identified} / {total_tokens} = {100.0 * identified / total_tokens:.1f}% "
          f"(Lasry report: 805 / 923 = 87.2%)\n")

    print("=== Visual polyphone / homophone collisions noted during adjudication ===")
    for sym, desc in POLYPHONE_NOTES:
        print(f"  {sym:6s}: {desc}")
    print()

    print("=== Line-by-line key_2.png replay on frozen blind transcription ===")
    passage_dec: dict[str, list[str]] = collections.defaultdict(list)
    for lid, toks in blocks:
        dec = "".join(KEY2_CROSSWALK.get(t.rstrip("?"), ("?", ""))[0] for t in toks)
        passage_key = ".".join(lid.split(".")[:2])
        passage_dec[passage_key].append(dec)
        print(f"  {lid:10s} ({len(toks):2d} tok): {dec}")
    print()

    # Align against Lasry's bold deciphered text extracted directly from readable.md
    # per folio (splitting f36r/f36v/f37r across blocks).
    bold_by_folio = extract_readable_bold(READABLE_PATH)
    folio_dec = {
        "f36r": "".join(passage_dec["f36r.1"]) + "".join(passage_dec["f36r.2"]),
        "f36v": "".join(passage_dec["f36v.1"]) + "".join(passage_dec["f36v.2"]) + "".join(passage_dec["f36v.3"]),
        "f37r": "".join(passage_dec["f37r.1"]),
    }

    print("=== Folio-level replay alignment vs bold spans in readable.md ===")
    tot_match = 0
    tot_ref = 0
    for folio in ("f36r", "f36v", "f37r"):
        ref = bold_by_folio[folio]
        hyp = norm_alpha(folio_dec[folio])
        sm = difflib.SequenceMatcher(None, hyp, ref, autojunk=False)
        matched = sum(b.size for b in sm.get_matching_blocks())
        pct = 100.0 * matched / len(ref) if ref else 0.0
        tot_match += matched
        tot_ref += len(ref)
        print(f"\n  [{folio}] exact aligned chars: {matched} / {len(ref)} = {pct:.1f}% (hyp len={len(hyp)})")
        mismatches = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                mismatches.append((tag, i1, i2, hyp[i1:i2], j1, j2, ref[j1:j2]))
        print(f"  Non-equal spans: {len(mismatches)}")
        for tag, i1, i2, hsub, j1, j2, rsub in mismatches:
            print(f"    {tag:7s} hyp[{i1}:{i2}]={hsub!r}  <->  ref[{j1}:{j2}]={rsub!r}")

    tot_pct = 100.0 * tot_match / tot_ref if tot_ref else 0.0
    print(f"\nTOTAL exact aligned chars (strict single-value key_2 replay vs readable.md bold): "
          f"{tot_match} / {tot_ref} = {tot_pct:.1f}%")

    # Also show best-possible alignment allowing the 4 documented key_2 polyphones
    print("\n=== Blind '?' doubts recorded before Phase 2 ===")
    for lid, idx, tok in doubts:
        print(f"  {lid} tok #{idx}: {tok}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
