"""Automated verification script for targets/hopken1739/prabal_addendum. Standard library only.

Checks:
  1. decode.py --check: decryption_frozen.txt (Tier-1 243 groups) and decryption_expanded.txt
     (Tier 1+2 293 groups) reproduce byte-identically from ../key.tsv + key_swedish.tsv + transcription.txt.
  2. diacritics.tsv: every marked group's (page, line, pos_in_line, group) matches transcription.txt.
  3. reading_aligned.md: every single one of the 1,610 groups across all 11 pages (p114R to p118R,
     p120L to p120R) is walked letter-by-letter against the strict Tier-1 frozen key (243 groups).
     Fails (exit 1) on any unmarked Tier-2 (bare_inferred) group, any unmarked unvalued group,
     any unmarked departure from Tier-1, any out-of-order mark, or any group left over.
  4. Prints exact cipher word counts (total, sure Tier-1 only, Tier-2 bare_inferred, Tier-1 departure/norm,
     unvalued) per page, per dated journal section, and for the full despatch.
"""
from __future__ import annotations

import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402

READING_ALIGNED = ADDENDUM / "reading_aligned.md"
DIACRITICS = ADDENDUM / "diacritics.tsv"

PAGE_LINE = re.compile(r"^- \*\*(p\d{3}[LR])\*\* (.*?)\s*$")
# Matches {clear text}, [1234 *inferred], [1234 ?text], [1234 -], or a single character
TOK = re.compile(r"\{[^}]*\}|\[(\d{4}) (\*|\?|-)([^\]]*)\]|(.)", re.S)


def norm_char(ch: str) -> str | None:
    """Fold Swedish diacritics and case to ASCII a-z (v/w -> u, j -> i)."""
    lo = ch.lower()
    if lo in ("å", "ä"):
        return "a"
    if lo == "ö":
        return "o"
    base = unicodedata.normalize("NFD", lo)[:1]
    if not ("a" <= base <= "z"):
        return None
    if base in ("v", "w"):
        return "u"
    if base == "j":
        return "i"
    return base


def norm_str(s: str) -> str:
    """Normalize a key value or codeword to comparable letters."""
    if s.startswith("[") and s.endswith("]"):
        s = s[1:-1]
    out = []
    for ch in s:
        c = norm_char(ch)
        if c is not None:
            out.append(c)
    return "".join(out)


def check_diacritics(pages: list[tuple[str, list[tuple[str, str]]]]) -> int:
    """Verify every (page, line, pos_in_line, group) in diacritics.tsv against transcription.txt."""
    lookup: dict[str, dict[str, list[str]]] = {}
    for pname, lines in pages:
        lookup[pname] = {lbl: re.findall(r"\b\d{4}\b", body) for lbl, body in lines}
    bad = 0
    total = 0
    for ln in DIACRITICS.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("page\t"):
            continue
        pg, line, pos, grp, _shape, _vow, _ctx = ln.split("\t")
        total += 1
        idx = int(pos) - 1
        arr = lookup.get(pg, {}).get(line, [])
        got = arr[idx] if 0 <= idx < len(arr) else "OOB"
        if got != grp:
            print(f"FAIL diacritics.tsv {pg} {line} pos {pos}: expected {grp}, got {got}")
            bad += 1
    if not bad:
        print(f"OK: diacritics.tsv ({total} marked groups verified against transcription.txt)")
    return bad


def check_page(
    pname: str,
    text: str,
    groups: list[str],
    tier1: dict[str, tuple[str, str]],
    bare_inf: dict[str, tuple[str, str, str]],
) -> tuple[list[str], list[set[str]]]:
    """Walk one page's marked Swedish reading letter-by-letter against the strict Tier-1 key."""
    vals = [(g, tier1.get(g), bare_inf.get(g)) for g in groups]
    i = 0
    off = 0
    err: list[str] = []
    words: list[set[str]] = []
    cur: set[str] = set()

    def advance_if_done() -> None:
        nonlocal i, off
        while i < len(vals) and vals[i][1] is not None and off == len(norm_str(vals[i][1][0])):
            i += 1
            off = 0

    for m in TOK.finditer(text):
        full = m.group(0)
        if full.startswith("{"):
            # Clear manuscript text: flush any open cipher word, do not count clear words
            if cur:
                words.append(cur)
                cur = set()
            continue
        g, kind, payload, ch = m.group(1), m.group(2), m.group(3), m.group(4)
        if g is not None:
            advance_if_done()
            if off != 0 or i >= len(vals) or vals[i][0] != g:
                exp = vals[i][0] if i < len(vals) else "EOF"
                err.append(f"{pname}: mark [{g} {kind}{payload}] at off={off} does not match group {exp} (idx {i})")
                continue
            _, t1, bi = vals[i]
            if kind == "*":
                if bi is None:
                    err.append(f"{pname}: [{g} *{payload}] marked bare_inferred, but {g} is not in Tier 2")
                else:
                    if norm_str(payload) != norm_str(bi[0]):
                        err.append(f"{pname}: [{g} *{payload}] does not match bare_inferred value {bi[0]!r}")
                cur.add("tier2")
            elif kind == "?":
                if t1 is None and bi is None:
                    cur.add("unvalued")
                elif bi is not None:
                    cur.add("tier2")
                else:
                    cur.add("t1_dep")
                # If a mark contains spaces (multi-word replacement), split word count honestly
                parts = payload.strip().split()
                for _ in parts[1:]:
                    words.append(cur)
                    cur = {"unvalued" if (t1 is None and bi is None) else "t1_dep"}
            elif kind == "-":
                # Silent or deleted group: only tag current word if a word is already open
                if cur:
                    cur.add("t1_dep")
            i += 1
            off = 0
            continue

        assert ch is not None
        if ch.isspace():
            if cur:
                words.append(cur)
                cur = set()
            continue
        L = norm_char(ch)
        if L is None:
            continue
        advance_if_done()
        if i >= len(vals):
            err.append(f"{pname}: extra letter {ch!r} past last group")
            continue
        grp, t1, bi = vals[i]
        if t1 is None:
            why = "bare_inferred (Tier 2)" if bi is not None else "unvalued"
            err.append(f"{pname}: UNMARKED {why} group {grp} under letter {ch!r} (idx {i})")
            i += 1
            off = 0
            continue
        nv = norm_str(t1[0])
        if not nv or off >= len(nv) or nv[off] != L:
            err.append(
                f"{pname}: UNMARKED departure at group {grp} (idx {i}, off {off}): "
                f"reading {ch!r} (norm {L!r}), Tier-1 key {t1[0]!r} (norm {nv!r})"
            )
            continue
        cur.add("sw" if t1[1].startswith("swedish_gloss:") else "wainut")
        off += 1

    if cur:
        words.append(cur)
    advance_if_done()
    if i != len(vals):
        err.append(f"{pname}: groups left over: consumed {i} of {len(vals)} (next {vals[i][0]})")
    return err, words


def classify_word(tags: set[str]) -> str:
    if "unvalued" in tags:
        return "unvalued"
    if "tier2" in tags:
        return "tier2"
    if "t1_dep" in tags:
        return "t1_dep"
    return "sure_t1"


SECTIONS = [
    ("Late Nov. to 11 Dec. 1738 (p114R-p116R)", ["p114R", "p115L", "p115R", "p116L", "p116R"]),
    ("8/19 Dec. 1738 (p117L)", ["p117L"]),
    ("11/22 Dec. 1738 (p117R-p118L)", ["p117R", "p118L"]),
    ("19/30 Dec. 1738 (p118R, p120L-p120R)", ["p118R", "p120L", "p120R"]),
]


def main() -> int:
    rc = decode.main(["--check"])
    if rc != 0:
        return 1

    tier1, _ = decode.build_keys()
    _, bare_inf = decode.load_swedish_key()
    pages = decode.parse_transcription()

    bad = check_diacritics(pages)

    page_groups = {
        pname: [g for _lbl, body in lines for g in re.findall(r"\b\d{4}\b", body)]
        for pname, lines in pages
    }

    aligned: dict[str, str] = {}
    for ln in READING_ALIGNED.read_text(encoding="utf-8").splitlines():
        m = PAGE_LINE.match(ln)
        if m:
            aligned[m.group(1)] = m.group(2)

    missing = [p for p in page_groups if p not in aligned]
    if missing:
        print("FAIL: missing pages in reading_aligned.md:", missing)
        return 1

    per_page_counts: dict[str, dict[str, int]] = {}
    tot_c = {"total": 0, "sure_t1": 0, "tier2": 0, "t1_dep": 0, "unvalued": 0}

    print("\nPer-page cipher word counts (strict Tier-1 243-group frozen key):")
    for pname, _lines in pages:
        errs, words = check_page(pname, aligned[pname], page_groups[pname], tier1, bare_inf)
        for e in errs:
            print("  ERROR:", e)
            bad += 1
        c = {"total": len(words), "sure_t1": 0, "tier2": 0, "t1_dep": 0, "unvalued": 0}
        for w in words:
            c[classify_word(w)] += 1
        per_page_counts[pname] = c
        for k in tot_c:
            tot_c[k] += c[k]
        pct = 100.0 * c["sure_t1"] / c["total"] if c["total"] else 0.0
        print(
            f"  {pname}: {c['sure_t1']:3d}/{c['total']:3d} sure Tier-1 ({pct:5.1f}%) | "
            f"tier2={c['tier2']:2d}, t1_dep={c['t1_dep']:2d}, unvalued={c['unvalued']}"
        )

    print("\nPer dated journal section (all within Relation No. 5, 1/12 April 1739):")
    for label, pnames in SECTIONS:
        sc = {k: sum(per_page_counts[p][k] for p in pnames) for k in tot_c}
        pct = 100.0 * sc["sure_t1"] / sc["total"] if sc["total"] else 0.0
        print(
            f"  {label}: {sc['sure_t1']:3d}/{sc['total']:3d} sure Tier-1 ({pct:5.1f}%) | "
            f"tier2={sc['tier2']:2d}, t1_dep={sc['t1_dep']:2d}, unvalued={sc['unvalued']}"
        )

    pct_tot = 100.0 * tot_c["sure_t1"] / tot_c["total"] if tot_c["total"] else 0.0
    print(
        f"\nTOTAL DESPATCH (Relation No. 5, 11 unglossed pages, 1,610 groups): "
        f"{tot_c['sure_t1']}/{tot_c['total']} sure Tier-1 cipher words ({pct_tot:.1f}%) | "
        f"tier2={tot_c['tier2']}, t1_dep={tot_c['t1_dep']}, unvalued={tot_c['unvalued']}"
    )
    print("FAIL" if bad else "OK: all 1,610 groups verified with zero unmarked departures.")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
