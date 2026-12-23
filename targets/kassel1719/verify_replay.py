#!/usr/bin/env python3
"""Deterministic replay for targets/kassel1719 (Riksarkivet K 238 / A0073642, June 1719).

Replays three strictly separated key layers across all 5 bare June 1719 dispatches
(L42 Stanhope, L43 Carl 29 Jun, L41 Peace Propositions, L44 Carl P.S. 1mum,
L46 Carl Weissenstein; 13 adjudicated pages):
  1. key_june1719_dg.tsv (96 entries): extracted strictly from the 4 glossed June 1719
     pages (00119, 00151-00153) before opening any clear copy.
  2. key_june1719_blind.tsv (185 entries): adds 89 blind alphabetical-monotonicity +
     context deductions (kept on record as the pre-collation blind test of the key).
  3. key_june1719.tsv (201 entries): collated against all five contemporary clear copies
     in A0073642 (00102, 00110-00114, 00124-00125, 00137-00138, 00146-00147), verifying
     74/89 (83.1%) blind deductions, correcting 12 blind + 6 Dg entries, removing 3
     damaged-token artifacts (3, 387, 440), and adding 19 previously unvalued codes.
"""

from __future__ import annotations

import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TR_PATH = HERE / "transcription_june1719.txt"
KEY_DG = HERE / "key_june1719_dg.tsv"
KEY_BLIND = HERE / "key_june1719_blind.tsv"
KEY_ALL = HERE / "key_june1719.tsv"
OUT_DG = HERE / "decryption_june1719_dg.txt"
OUT_BLIND = HERE / "decryption_june1719_blind.txt"
OUT_ALL = HERE / "decryption_june1719.txt"


def load_key(path: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            out[row["code"]] = row["value"]
    return out


def parse_transcription(path: pathlib.Path):
    sections = []
    cur_header = None
    cur_lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        if raw.startswith("== ") and raw.endswith(" =="):
            if cur_header is not None:
                sections.append((cur_header, cur_lines))
            cur_header = raw[3:-3].strip()
            cur_lines = []
            continue
        lid, body = raw.split("\t", 1)
        items = []
        pos = 0
        for cm in re.finditer(r"⟨([^⟩]*)⟩", body):
            pre = body[pos : cm.start()].strip()
            if pre:
                for tok in pre.split():
                    items.append((False, tok))
            items.append((True, cm.group(1)))
            pos = cm.end()
        tail = body[pos:].strip()
        if tail:
            for tok in tail.split():
                items.append((False, tok))
        cur_lines.append((lid, items))
    if cur_header is not None:
        sections.append((cur_header, cur_lines))
    return sections


def replay(sections, key: dict[str, str], *, strict_truncated: bool = False):
    out_lines = []
    stats = {}
    tot_all = 0
    known_all = 0
    distinct = set()

    for header, lines in sections:
        code_id = header.split(":")[0].strip()
        k_sec = 0
        t_sec = 0
        out_lines.append(f"== {header} ==")
        for lid, items in lines:
            parts = []
            buf = []

            def flush():
                if buf:
                    parts.append("".join(buf))
                    buf.clear()

            for is_clear, tok in items:
                if is_clear:
                    flush()
                    parts.append(f"⟨{tok}⟩")
                    continue
                if strict_truncated and ("??" in tok or (tok.endswith("?") and len(tok.rstrip("?")) < 3)):
                    buf.append(f"[{tok}]")
                    continue
                clean = tok.rstrip("?")
                if not clean.isdigit():
                    buf.append(f"[{tok}]")
                    continue
                t_sec += 1
                tot_all += 1
                distinct.add(clean)
                val = key.get(clean)
                if val is not None:
                    k_sec += 1
                    known_all += 1
                    buf.append(val)
                else:
                    buf.append(f"[{tok}]")
            flush()
            out_lines.append(f"{lid}\t" + " ".join(parts))
        out_lines.append("")
        stats[code_id] = (k_sec, t_sec)
    return {
        "text": "\n".join(out_lines),
        "stats": stats,
        "known": known_all,
        "total": tot_all,
        "distinct": len(distinct),
    }


def main() -> int:
    write_mode = "--write" in sys.argv[1:]
    sections = parse_transcription(TR_PATH)
    k_dg = load_key(KEY_DG)
    k_blind = load_key(KEY_BLIND)
    k_all = load_key(KEY_ALL)

    r_dg = replay(sections, k_dg, strict_truncated=False)
    r_blind = replay(sections, k_blind, strict_truncated=False)
    r_all = replay(sections, k_all, strict_truncated=True)

    print(
        f"Dg-only baseline ({len(k_dg)} entries): {r_dg['known']}/{r_dg['total']} "
        f"({r_dg['known']/r_dg['total']*100:.2f}%) | distinct={r_dg['distinct']}"
    )
    for sid, (k, t) in r_dg["stats"].items():
        print(f"  {sid}: {k}/{t} ({k/t*100:.2f}%)")

    print(
        f"Pre-collation blind key ({len(k_blind)} entries): {r_blind['known']}/{r_blind['total']} "
        f"({r_blind['known']/r_blind['total']*100:.2f}%)"
    )
    for sid, (k, t) in r_blind["stats"].items():
        print(f"  {sid}: {k}/{t} ({k/t*100:.2f}%)")

    print(
        f"Collated key ({len(k_all)} entries, strict on truncated ?-tokens): "
        f"{r_all['known']}/{r_all['total']} ({r_all['known']/r_all['total']*100:.2f}%) | distinct={r_all['distinct']}"
    )
    for sid, (k, t) in r_all["stats"].items():
        print(f"  {sid}: {k}/{t} ({k/t*100:.2f}%)")

    # Audit the 89 blind deductions against the collated key
    blind_only = {c: v for c, v in k_blind.items() if c not in k_dg}
    exact_match = sum(1 for c, v in blind_only.items() if k_all.get(c) == v)
    print(f"Blind-deduction accuracy vs clear-copy collated key: {exact_match}/{len(blind_only)} ({exact_match/len(blind_only)*100:.1f}%)")

    if write_mode:
        OUT_DG.write_text(r_dg["text"], encoding="utf-8")
        OUT_BLIND.write_text(r_blind["text"], encoding="utf-8")
        OUT_ALL.write_text(r_all["text"], encoding="utf-8")
        print("Wrote decryption_june1719_dg.txt, decryption_june1719_blind.txt, and decryption_june1719.txt.")
    else:
        assert OUT_DG.read_text(encoding="utf-8") == r_dg["text"], "decryption_june1719_dg.txt drift!"
        assert OUT_BLIND.read_text(encoding="utf-8") == r_blind["text"], "decryption_june1719_blind.txt drift!"
        assert OUT_ALL.read_text(encoding="utf-8") == r_all["text"], "decryption_june1719.txt drift!"
        print("Replay matches all three decryption files byte-for-byte.")

    assert r_dg["total"] == 2231, f"unexpected total {r_dg['total']}"
    assert (exact_match, len(blind_only)) == (74, 89), f"unexpected blind score {exact_match}/{len(blind_only)}"

    # Verify per-letter strictly unbracketed cipher-word counts in reading_L42.md and reading_june1719_de.md
    def count_reading_words(text: str) -> tuple[int, int]:
        s = re.sub(r"⟨[^⟩]*⟩", " ", text)
        words = [w.strip(".,;:!?\"'()") for w in s.split()]
        words = [w for w in words if w]
        dep = sum(1 for w in words if "[" in w or "]" in w)
        return len(words) - dep, len(words)

    l42_body = "\n".join(l for l in (HERE / "reading_L42.md").read_text(encoding="utf-8").splitlines() if l.startswith("⟨"))
    r42, t42 = count_reading_words(l42_body)
    de_txt = (HERE / "reading_june1719_de.md").read_text(encoding="utf-8")
    secs = re.split(r"^## `(L\d+)`.*$", de_txt, flags=re.M)
    de_counts = {}
    for i in range(1, len(secs), 2):
        de_counts[secs[i]] = count_reading_words(secs[i + 1].strip())
    print(f"Reading word counts (strictly unbracketed): L42={r42}/{t42} ({100*r42/t42:.1f}%), " +
          ", ".join(f"{k}={v[0]}/{v[1]} ({100*v[0]/v[1]:.1f}%)" for k, v in de_counts.items()))
    assert (r42, t42) == (42, 43), f"L42 word count drift: {r42}/{t42}"
    assert de_counts == {"L41": (196, 212), "L43": (32, 47), "L44": (102, 146), "L46": (185, 204)}, f"DE count drift: {de_counts}"
    print("OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
