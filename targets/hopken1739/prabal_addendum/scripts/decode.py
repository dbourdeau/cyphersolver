"""Reproducible mechanical decoder for the 11 unglossed pages (p114R to p118R, p120L to p120R)
of Riksarkivet R0003582 (targets/hopken1739/prabal_addendum). Standard library only.

Reads:
  - ../key.tsv                    (WAINUT's untouched Code-1 key from French glosses 255-257, 260)
  - key_swedish.tsv               (Prabal's 157 Swedish-gloss + 50 bare_inferred entries)
  - transcription.txt             (11 unglossed pages, 1,610 four-digit groups)

Produces (or checks with --check):
  - decryption_frozen.txt         (strict Tier-1 gloss-only key: 243 groups = 157 swedish_gloss + 86 WAINUT;
                                   excludes bare_inferred 1462 and 1601; 1,509/1,610 = 93.7%)
  - decryption_expanded.txt       (Tier 1+2 key: 293 groups = 243 Tier-1 + 50 bare_inferred;
                                   1,604/1,610 = 99.6%)
"""
from __future__ import annotations

import collections
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
TARGET = ADDENDUM.parent

WAINUT_KEY = TARGET / "key.tsv"
SWEDISH_KEY = ADDENDUM / "key_swedish.tsv"
TRANSCRIPTION = ADDENDUM / "transcription.txt"
OUT_FROZEN = ADDENDUM / "decryption_frozen.txt"
OUT_EXPANDED = ADDENDUM / "decryption_expanded.txt"

VALID_WAINUT_STATUS = {"confirmed", "codeword, set by hand", "single", "mixed"}


def load_wainut_key() -> dict[str, tuple[str, str]]:
    """Load non-unresolved entries from WAINUT's key.tsv without modifying it."""
    key: dict[str, tuple[str, str]] = {}
    for ln in WAINUT_KEY.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("group\t"):
            continue
        parts = ln.split("\t")
        grp, val, status = parts[0], parts[1], parts[4]
        if val != "[?]" and status in VALID_WAINUT_STATUS:
            key[grp] = (val, status)
    return key


def load_swedish_key() -> tuple[dict[str, tuple[str, str, str]], dict[str, tuple[str, str, str]]]:
    """Return (swedish_gloss, bare_inferred) maps from key_swedish.tsv."""
    sw_gloss: dict[str, tuple[str, str, str]] = {}
    bare_inf: dict[str, tuple[str, str, str]] = {}
    for ln in SWEDISH_KEY.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("group\t"):
            continue
        parts = ln.split("\t")
        grp, val, tier, grade, source = parts[0], parts[1], parts[2], parts[3], parts[6]
        if tier == "swedish_gloss":
            sw_gloss[grp] = (val, grade, source)
        elif tier == "bare_inferred":
            bare_inf[grp] = (val, grade, source)
        else:
            raise ValueError(f"Unexpected tier {tier!r} for group {grp}")
    return sw_gloss, bare_inf


def build_keys() -> tuple[dict[str, tuple[str, str]], dict[str, tuple[str, str]]]:
    """Build strict Tier-1 (243 groups) and Tier-1+2 (293 groups) lookup tables.

    Tier-1 contains all 157 swedish_gloss entries plus the 86 WAINUT entries that are
    not overridden in key_swedish.tsv (so bare_inferred groups such as 1462 and 1601
    are strictly excluded from Tier-1 and stay bracketed in decryption_frozen.txt).
    """
    wainut = load_wainut_key()
    sw_gloss, bare_inf = load_swedish_key()

    tier1: dict[str, tuple[str, str]] = {}
    for g, (v, st) in wainut.items():
        if g not in sw_gloss and g not in bare_inf:
            tier1[g] = (v, f"hopken1739:{st}")
    for g, (v, grade, _src) in sw_gloss.items():
        tier1[g] = (v, f"swedish_gloss:{grade}")

    tier12 = dict(tier1)
    for g, (v, grade, _src) in bare_inf.items():
        tier12[g] = (v, f"bare_inferred:{grade}")

    return tier1, tier12


def parse_transcription() -> list[tuple[str, list[tuple[str, str]]]]:
    """Parse transcription.txt into [(page_name, [(line_label, line_body), ...])]."""
    pages: list[tuple[str, list[tuple[str, str]]]] = []
    cur_name: str | None = None
    cur_lines: list[tuple[str, str]] = []
    for ln in TRANSCRIPTION.read_text(encoding="utf-8").splitlines():
        if ln.startswith("=== ") and ln.endswith(" ==="):
            if cur_name is not None:
                pages.append((cur_name, cur_lines))
            cur_name = ln.split()[1]
            cur_lines = []
        elif cur_name is not None and re.match(r"^L\d{2}: ", ln):
            lbl, body = ln.split(": ", 1)
            cur_lines.append((lbl, body))
    if cur_name is not None:
        pages.append((cur_name, cur_lines))
    return pages


def render_decode(
    pages: list[tuple[str, list[tuple[str, str]]]],
    kdict: dict[str, tuple[str, str]],
    header_lines: list[str],
) -> tuple[str, dict[str, object]]:
    """Mechanically substitute every 4-digit group using kdict, editing nothing."""
    tot = known = sw_toks = w_toks = bi_toks = 0
    unk: collections.Counter[str] = collections.Counter()
    per_page: list[tuple[str, int, int, int, int, int]] = []
    out: list[str] = list(header_lines)

    for pname, lines in pages:
        pt = pk = psw = pw = pbi = 0
        out.append("")
        out.append(f"================ {pname} (UNGLOSSED COPY) ================")
        for lbl, body in lines:
            toks = re.findall(r"\{[^}]+\}|\d{4}", body)
            dec: list[str] = []
            for t in toks:
                if t.startswith("{"):
                    dec.append(f"  {t[1:-1]}  ")
                else:
                    tot += 1
                    pt += 1
                    if t in kdict:
                        val, tag = kdict[t]
                        known += 1
                        pk += 1
                        if tag.startswith("swedish_gloss:"):
                            sw_toks += 1
                            psw += 1
                        elif tag.startswith("hopken1739:"):
                            w_toks += 1
                            pw += 1
                        elif tag.startswith("bare_inferred:"):
                            bi_toks += 1
                            pbi += 1
                        dec.append(val)
                    else:
                        unk[t] += 1
                        dec.append(f"[{t}]")
            out.append(f"{lbl}: " + "".join(dec))
        per_page.append((pname, pk, pt, psw, pw, pbi))

    stats = {
        "total": tot,
        "known": known,
        "sw_toks": sw_toks,
        "wainut_toks": w_toks,
        "bare_inferred_toks": bi_toks,
        "unknown": unk,
        "per_page": per_page,
    }
    return "\n".join(out) + "\n", stats


def main(argv: list[str]) -> int:
    check_mode = "--check" in argv
    tier1, tier12 = build_keys()
    pages = parse_transcription()

    n_sw = sum(1 for _, tag in tier1.values() if tag.startswith("swedish_gloss:"))
    n_w = sum(1 for _, tag in tier1.values() if tag.startswith("hopken1739:"))
    n_bi = sum(1 for _, tag in tier12.values() if tag.startswith("bare_inferred:"))

    # Pass 1: compute counts cleanly, then build exact headers
    _, st1 = render_decode(pages, tier1, [])
    _, st12 = render_decode(pages, tier12, [])

    hdr_frozen = [
        f"# Unedited mechanical decode using ONLY Tier-1 gloss key ({len(tier1)} groups: {n_sw} swedish_gloss + {n_w} WAINUT hopken1739).",
        f"# Strict exclusion: all {n_bi} bare_inferred groups (including 1462 and 1601) are omitted and stay bracketed.",
        f"# Coverage across 11 unglossed pages: {st1['known']}/{st1['total']} ({100*st1['known']/st1['total']:.1f}%): "
        f"{st1['sw_toks']} from swedish_gloss + {st1['wainut_toks']} from WAINUT key.tsv.",
    ]
    hdr_expanded = [
        f"# Unedited mechanical decode using Tier 1+2 key ({len(tier12)} groups: {len(tier1)} Tier-1 gloss + {n_bi} bare_inferred).",
        f"# Coverage across 11 unglossed pages: {st12['known']}/{st12['total']} ({100*st12['known']/st12['total']:.1f}%). "
        f"Remaining unknown: {st12['unknown'].most_common()}.",
    ]

    txt_frozen, st1 = render_decode(pages, tier1, hdr_frozen)
    txt_expanded, st12 = render_decode(pages, tier12, hdr_expanded)

    if check_mode:
        bad = 0
        for path, want in [(OUT_FROZEN, txt_frozen), (OUT_EXPANDED, txt_expanded)]:
            if not path.exists() or path.read_text(encoding="utf-8") != want:
                print(f"FAIL: {path.name} differs from mechanical decode output")
                bad += 1
        if bad:
            return 1
        print(f"OK: decryption_frozen.txt ({st1['known']}/{st1['total']}, {100*st1['known']/st1['total']:.1f}%) "
              f"and decryption_expanded.txt ({st12['known']}/{st12['total']}, {100*st12['known']/st12['total']:.1f}%) "
              f"reproduce byte-identically.")
        return 0

    OUT_FROZEN.write_text(txt_frozen, encoding="utf-8")
    OUT_EXPANDED.write_text(txt_expanded, encoding="utf-8")

    print(f"Tier-1 frozen ({len(tier1)} groups = {n_sw} swedish_gloss + {n_w} WAINUT): "
          f"{st1['known']}/{st1['total']} ({100*st1['known']/st1['total']:.1f}%) "
          f"[sw={st1['sw_toks']}, wainut={st1['wainut_toks']}]")
    for pn, pk, pt, psw, pw, _ in st1["per_page"]:
        print(f"  {pn}: {pk:3d}/{pt:3d} ({100*pk/pt:5.1f}%) [sw={psw:3d}, wainut={pw:2d}]")
    print(f"Tier 1+2 expanded ({len(tier12)} groups = {len(tier1)} Tier-1 + {n_bi} bare_inferred): "
          f"{st12['known']}/{st12['total']} ({100*st12['known']/st12['total']:.1f}%) "
          f"[sw={st12['sw_toks']}, wainut={st12['wainut_toks']}, bare_inferred={st12['bare_inferred_toks']}]")
    print(f"Remaining unknown ({len(st12['unknown'])}): {st12['unknown'].most_common()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
