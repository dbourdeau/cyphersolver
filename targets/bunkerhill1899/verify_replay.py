#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/bunkerhill1899 (#5468-#5472 and bunkerhill246)."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> dict[str, tuple[str, str, str]]:
    key = {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        if len(parts) < 7:
            raise ValueError(f"{path.name}:{n}: expected 7 columns, got {len(parts)}")
        code, printed, code_no, page, leaf, value, source = parts[:7]
        if code in key:
            raise ValueError(f"{path.name}:{n}: duplicate key {code!r}")
        if not source.strip():
            raise ValueError(f"{path.name}:{n}: missing period source for {code!r}")
        key[code] = (value, code_no, source)
    return key


def main() -> int:
    key = load_key(HERE / "key.tsv")
    print(f"Loaded key.tsv: {len(key)} strictly period-witnessed entries (0 context-inferred)")

    files = [
        ("5468", "bunkerhill72 (1 Aug 1899)"),
        ("5469", "bunkerhill92 (5 Aug 1899)"),
        ("5470", "bunkerhill97 (7 Aug 1899)"),
        ("5471", "bunkerhill262 (3 Jul 1899)"),
        ("5472", "bunkerhill280/268 (21 May 1899)"),
        ("5472_sister268", "bunkerhill268/285 sister wire (21 May 1899)"),
        ("246", "bunkerhill246 (2 May 1899), no catalogue no."),
    ]

    mismatches = 0
    tot_all = tot_code = tot_w = tot_wm = tot_hole = 0
    cat_code = cat_w = cat_wm = cat_hole = 0

    for cid, label in files:
        p = HERE / f"alignment_{cid}.tsv"
        rows = [
            l.split("\t")
            for l in p.read_text(encoding="utf-8").splitlines()[1:]
            if l.strip()
        ]
        n_clear = n_w = n_wm = n_hole = 0
        for row in rows:
            wno, ln, raw, canon, st, dec, note = row[:7]
            if st == "CLEAR":
                n_clear += 1
            elif st in ("W", "W_morse"):
                if canon not in key:
                    print(f"MISMATCH {cid} w{wno}: {canon!r} missing from key.tsv")
                    mismatches += 1
                elif key[canon][0] != dec:
                    print(f"MISMATCH {cid} w{wno}: key={key[canon][0]!r} vs alignment={dec!r}")
                    mismatches += 1
                if st == "W":
                    n_w += 1
                else:
                    n_wm += 1
            elif st == "HOLE":
                n_hole += 1
            else:
                print(f"MISMATCH {cid} w{wno}: unknown status {st!r}")
                mismatches += 1
        n_code = n_w + n_wm + n_hole
        n_read = n_w + n_wm
        pct = 100.0 * n_read / n_code if n_code else 0.0
        print(
            f"  #{cid:14s} ({label:43s}): "
            f"{n_read:2d}/{n_code:2d} ({pct:5.1f}%) pure W [exact={n_w}, morse/corr={n_wm}, holes={n_hole}, clear={n_clear}]"
        )
        tot_all += len(rows)
        tot_code += n_code
        tot_w += n_w
        tot_wm += n_wm
        tot_hole += n_hole
        if cid in ("5468", "5469", "5470", "5471", "5472"):
            cat_code += n_code
            cat_w += n_w
            cat_wm += n_wm
            cat_hole += n_hole

    print(
        f"\nCatalogue 5-item total (#5468-#5472): "
        f"{cat_w + cat_wm}/{cat_code} ({100.0*(cat_w+cat_wm)/cat_code:.1f}%) pure W "
        f"[exact={cat_w}, morse/corr={cat_wm}, holes={cat_hole}]"
    )
    print(
        f"Grand total (incl. bunkerhill268 sister wire and bunkerhill246): "
        f"{tot_w + tot_wm}/{tot_code} ({100.0*(tot_w+tot_wm)/tot_code:.1f}%) pure W "
        f"[exact={tot_w}, morse/corr={tot_wm}, holes={tot_hole}]"
    )
    print(f"Mismatches: {mismatches}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
