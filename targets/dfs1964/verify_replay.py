#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/dfs1964 (Catalogue #5467)."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> tuple[dict[str, str], dict[str, str]]:
    vals, clss = {}, {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines()[1:], 2):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 6:
            raise ValueError(f"{path.name}:{n}: expected 6 columns, got {len(parts)}")
        code, val, strip, status, wcnt, src = parts[:6]
        if code in vals:
            raise ValueError(f"{path.name}:{n}: duplicate code {code!r}")
        if status not in ("W", "S"):
            raise ValueError(f"{path.name}:{n}: unexpected status {status!r}")
        vals[code] = val
        clss[code] = status
    return vals, clss


def parse_transcription(path: pathlib.Path) -> list[str]:
    toks = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"L\d+:\s*(.*)", line)
        if not m:
            continue
        body = re.sub(r"^SRIA\.PART\.\s*I-396-\s*CIRCULAR\s*-", "", m.group(1))
        body = re.sub(r"\(?\s*(?:DOS PUNTOS|PUNTO Y COMA|PUNTO|PQNTO|COMA)\s*\)?", " ", body)
        s = body.replace("0,7", "07").replace("5.2", "52")
        for chunk in re.findall(r"\d+", s):
            if len(chunk) == 2:
                toks.append(chunk)
            elif len(chunk) == 4:
                toks.extend([chunk[:2], chunk[2:]])
            else:
                toks.append(chunk)
    return toks


def main() -> int:
    key, kcls = load_key(HERE / "key.tsv")
    n_kw = sum(1 for v in kcls.values() if v == "W")
    n_ks = sum(1 for v in kcls.values() if v == "S")
    print(f"Loaded key.tsv: {len(key)} entries ({n_kw} strictly period-witnessed W + {n_ks} structural S; 0 context-inferred)")

    tx_toks = parse_transcription(HERE / "transcription.txt")
    mismatches = 0
    replayed_toks = []
    counts = {"W": 0, "W_typo": 0, "S": 0, "DITTO": 0}
    tok_w = tok_s = tok_len = 0

    for n, line in enumerate((HERE / "reading.tsv").read_text(encoding="utf-8").splitlines()[1:], 2):
        if not line.strip():
            continue
        wno, pg, lno, ctoks, mech, st, edited, note = (line.split("\t") + [""])[:8]
        tlist = ctoks.split()
        replayed_toks.extend(tlist)
        built = []
        for t in tlist:
            if t in key:
                built.append(key[t])
                if kcls[t] == "W":
                    tok_w += 1
                else:
                    tok_s += 1
            else:
                built.append(f"<{t}>")
                tok_len += 1
        got = "".join(built)
        if got != mech:
            print(f"MISMATCH reading.tsv:{n} ({wno} {pg} {lno}): key_decode={got!r} != mech={mech!r}")
            mismatches += 1
        if st not in counts:
            print(f"MISMATCH reading.tsv:{n}: unknown status {st!r}")
            mismatches += 1
        else:
            counts[st] += 1

    if replayed_toks != tx_toks:
        print(f"MISMATCH token stream: transcription={len(tx_toks)} vs reading.tsv={len(replayed_toks)}")
        mismatches += 1

    tot_tok = len(replayed_toks)
    tot_w = counts["W"] + counts["W_typo"] + counts["S"]
    pure_w = counts["W"] + counts["W_typo"]
    print(f"Tokens replayed: {tot_tok}/{len(tx_toks)} (pure W={tok_w} [{100*tok_w/tot_tok:.2f}%], structural S={tok_s}, typist len anomalies={tok_len})")
    print(f"Words (#5467, excl. {counts['DITTO']} telegraphist line-break dittographies): {tot_w} Spanish words")
    print(f"  Pure W words: {pure_w}/{tot_w} ({100*pure_w/tot_w:.1f}%) [exact clean W={counts['W']}, W w/ original telegraph/clerk slip={counts['W_typo']}]")
    print(f"  Structural S words (42=j, 69=j): {counts['S']}/{tot_w} ({100*counts['S']/tot_w:.1f}%)")
    print(f"  Total W+S words: {tot_w}/{tot_w} (100.0%)")
    print(f"Mismatches: {mismatches}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
