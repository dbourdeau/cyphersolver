#!/usr/bin/env python3
"""Deterministic columnar transposition decoder for all four messages in targets/stomoniakov1921/.
Writes unedited key outputs for m0505, m0516, and m0426, and for m0616 writes BOTH:
  - decryption_m0616_raw490.txt: sign-accounted 490-cell replay retaining typed 6-letter LOZQKA verbatim;
  - decryption_m0616.txt: reframed 489-cell key output applying drop_typist_insertion (LOZQKA -> LZQKA) from m0616.key.json.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def dec_col_rows(s: str, order: list[int]) -> list[str]:
    n = len(s)
    w = len(order)
    h, r = divmod(n, w)
    lens = [h + (1 if c < r else 0) for c in range(w)]
    cols = [""] * w
    pos = 0
    for k in order:
        cols[k] = s[pos : pos + lens[k]]
        pos += lens[k]
    rows = []
    for row in range(h + (1 if r > 0 else 0)):
        rows.append("".join(cols[c][row] for c in range(w) if row < len(cols[c])))
    return rows


def decode_all() -> dict[str, str]:
    out = {}
    s0505 = re.sub(r"\s+", "", (HERE / "m0505.txt").read_text(encoding="utf-8")).lower()
    k0505 = json.loads((HERE / "m0505.key.json").read_text(encoding="utf-8"))
    out["decryption_m0505.txt"] = "\n".join(dec_col_rows(s0505, k0505)) + "\n"

    s0516 = re.sub(r"\s+", "", (HERE / "m0516.txt").read_text(encoding="utf-8")).lower()
    k0516 = json.loads((HERE / "m0516.key.json").read_text(encoding="utf-8"))
    out["decryption_m0516.txt"] = "\n".join(dec_col_rows(s0516, k0516)) + "\n"

    s0616_raw = re.sub(r"\s+", "", (HERE / "m0616.txt").read_text(encoding="utf-8")).lower()
    k0616 = json.loads((HERE / "m0616.key.json").read_text(encoding="utf-8"))
    s0616_raw490 = s0616_raw + ("?" * k0616["tail_lost"])
    out["decryption_m0616_raw490.txt"] = "\n".join(dec_col_rows(s0616_raw490, k0616["order"])) + "\n"

    drop_idx = k0616["drop_typist_insertion"]["char_index_0based"]
    assert s0616_raw[drop_idx - 1 : drop_idx + 5] == "lozqka"
    s0616 = s0616_raw[:drop_idx] + s0616_raw[drop_idx + 1 :] + ("?" * k0616["tail_lost"])
    out["decryption_m0616.txt"] = "\n".join(dec_col_rows(s0616, k0616["order"])) + "\n"

    s0426_raw = re.sub(r"\s+", "", (HERE / "m0426.txt").read_text(encoding="utf-8")).lower()
    k0426 = json.loads((HERE / "m0426.key.json").read_text(encoding="utf-8"))
    s0426 = ("?" * k0426["prefix_lost_in_13col_model"]) + s0426_raw
    out["decryption_m0426.txt"] = "\n".join(dec_col_rows(s0426, k0426["order_in_13col_model"])) + "\n"
    return out


if __name__ == "__main__":
    for fn, content in decode_all().items():
        (HERE / fn).write_text(content, encoding="utf-8")
        print(f"Wrote {fn} ({len(content.splitlines())} rows)")
