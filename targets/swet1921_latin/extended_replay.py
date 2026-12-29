"""Apply the separate 90-cell extended table (extended_key.tsv) without altering the frozen 80-cell key."""
import csv
import re
from pathlib import Path
from replay import WIRES, folder, split_words, tape

ROOT = Path(__file__).resolve().parent


def load_key(path):
    return {
        r["pair"]: r["value"]
        for r in csv.DictReader((ROOT / path).read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
    }


def count_with_key(ext_key):
    """Score every wire under ext_key by checking which frozen-table holes resolve purely via ext_key."""
    # For each wire, compare frozen literal output against extended literal output on each division slot.
    rows = []
    tot_f_ok = tot_e_ok = tot_w = 0
    for n in WIRES:
        if n == "376":
            continue
        tp = list(tape(n))
        c2p = [idx for idx, r in enumerate(tp) for _ in r[4]]
        pos = 0
        w_n = f_holes = e_holes = 0
        for tok in (ROOT / (folder(n) + "division.txt")).read_text(encoding="utf-8").split():
            raw, sep, sug = tok.partition("~")
            lit = raw.lower() if sep else re.sub("[^a-z.]", "", raw.lower().replace("|", "."))
            p_idxs = sorted(set(c2p[pos : pos + len(lit)]))
            pos += len(lit)
            w_n += 1
            if not sep:
                continue
            f_holes += 1
            # Re-decode these exact pairs under ext_key and test whether the slot now matches sug literally!
            if not sug or "?" not in raw:
                e_holes += 1
                continue
            # Check exact character-span match against sug (normalized a-z.)
            # Build exact slice of extended output corresponding to raw
            out_chars = []
            # Map each char position in raw to its pair
            raw_pos = pos - len(lit)
            i = 0
            while i < len(lit):
                pi = c2p[raw_pos + i]
                j = i + 1
                while j < len(lit) and c2p[raw_pos + j] == pi:
                    j += 1
                old_v = tp[pi][4]
                new_v = ext_key.get(tp[pi][3], "?")
                if j - i == len(old_v):
                    out_chars.append(new_v)
                else:
                    # Partial pair slice: only unchanged if pair didn't change
                    if old_v == new_v:
                        out_chars.append(lit[i:j])
                    else:
                        out_chars.append("?")
                i = j
            ext_span = "".join(out_chars)
            sug_clean = re.sub("[^a-z.]", "", sug.lstrip("?").lower().replace("|", ".").replace("’", ".").replace("'", "."))
            if "?" in ext_span or not sug_clean or ext_span != sug_clean:
                e_holes += 1
        assert pos == len(c2p), (n, pos, len(c2p))
        f_ok = w_n - f_holes
        e_ok = w_n - e_holes
        rows.append((n, f_ok, e_ok, w_n))
        if n not in ("347", "742"):
            tot_f_ok += f_ok
            tot_e_ok += e_ok
            tot_w += w_n
    return rows, (tot_f_ok, tot_e_ok, tot_w)


def main():
    frozen = load_key("key.tsv")
    ext = load_key("extended_key.tsv")
    added = {k: v for k, v in ext.items() if frozen[k] == "?" and v != "?"}
    assert len(added) == 10, added
    ev = list(csv.DictReader((ROOT / "extended_evidence.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t"))
    assert {r["pair"] for r in ev} == set(added)
    for r in ev:
        assert int(r["distinct_words"].rstrip("+")) >= 2, r

    rows, (f_tot, e_tot, w_tot) = count_with_key(ext)
    print(f"Frozen 80-cell table  (15 counted): {f_tot}/{w_tot} ({100*f_tot/w_tot:.2f}%), {w_tot - f_tot} holes")
    print(f"Extended 90-cell table (15 counted): {e_tot}/{w_tot} ({100*e_tot/w_tot:.2f}%), {w_tot - e_tot} holes")
    for n, f_ok, e_ok, w_n in rows:
        delta = e_ok - f_ok
        mark = f" (+{delta})" if delta else ""
        tag = " [uncounted]" if n in ("347", "742") else ""
        print(f"  {n:4s}: frozen {f_ok:3d}/{w_n:3d} ({100*f_ok/w_n:5.1f}%) -> extended {e_ok:3d}/{w_n:3d} ({100*e_ok/w_n:5.1f}%){mark}{tag}")


if __name__ == "__main__":
    main()
