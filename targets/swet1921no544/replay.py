#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9170 (swet1921no544, Order 076, w=21).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
in cyphersolver_repo:
  - targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv, catalogue.tsv}
  - targets/swet1921_latin/orders.tsv

Exits with status 0 iff:
  1. Order 076 is confirmed absent from targets/swet1921/pool.tsv, targets/swet1921/catalogue.tsv,
     and targets/swet1921_latin/orders.tsv.
  2. Scan-direct transcription (125 typed tokens on CAW-WBH I.301.8.660/1 p. 93) aligns mechanically:
     - deduplicates verbatim 5-group repeat (L05g12-L06g4 repeating L05g7-g11) -> exact 25-group block
     - pads short 4-char scan token L03g10 '6106' conservatively to '6?106'
     - inserts counter-proved missing group '?????' at 00075+15
     - indicators decode cleanly to a = b = 076, c = e = 556 (278 dinomes; 4 fill zeros in 00000).
  3. Order 076 (w=21) decryption via frozen targets/swet1921/key.tsv matches decryption.txt byte-for-byte
     (273/278 pairs mapped; 5 '?' strictly from the unknown placeholders).
  4. External Russian DVP 4-gram + contact score matches verified value (+1.022951 over all 278 pairs,
     +1.041686 over 273 mapped pairs).
"""
import gzip
import re
import sys
from pathlib import Path
import numpy as np

ABC_RU = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_076 = [0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18]
COUNTERS = {"00025", "00050", "00075", "00100", "00125"}


def find_repo_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent.parent,
        here.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1]).resolve()
        cands.insert(0, arg)
        cands.insert(1, arg.parent.parent)
    for c in cands:
        if (c / "targets" / "swet1921" / "dvp.u32.gz").is_file():
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need targets/swet1921/dvp.u32.gz); pass its path as argv[1]."
    )


def build_dvp_tensor(swet_dir: Path, key_map: dict[str, str], pair_counts: dict[str, int], bi_counts: np.ndarray):
    raw_lm = np.frombuffer(gzip.decompress((swet_dir / "dvp.u32.gz").read_bytes()), dtype="<u4")
    h, start = raw_lm[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw_lm[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)

    counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
    hh = counts.reshape(10, 10)
    digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base_s = np.log(p / np.outer(digits, digits).ravel())
    for i in range(100):
        if key_map.get(f"{i:02d}", "?") == "?":
            base_s[i] = min(base_s[i], -2.5)
    contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
    pair_tb = np.zeros((101, 101))
    pair_tb[:100, :100] = base_s + 0.66 * contact
    pair_tb[100, :100] = base_s

    def fold(v):
        if not v or v in ("?", ".", '"'):
            return ""
        return "".join(
            {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch)
            for ch in v.lower()
            if {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch) in ABC_RU
        )

    letters = [fold(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array(
        [sum(ABC_RU.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts],
        dtype=np.int64,
    )
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + ABC_RU.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    return (0.72 * pair_tb[None, :, :] + 0.97 * gain).astype(np.float32)


def score_ru_pairs(pairs: list[str], tb: np.ndarray) -> tuple[float, float]:
    a_prev, b_prev, tot, n_valid = 100, 100, 0.0, 0
    for pr in pairs:
        if not pr.isdigit():
            a_prev, b_prev = 100, 100
            continue
        sg = int(pr)
        tot += float(tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
        n_valid += 1
    return tot / len(pairs), tot / n_valid


def main():
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    swet_ru = repo / "targets" / "swet1921"
    swet_la = repo / "targets" / "swet1921_latin"

    # 1. Assert Order 076 is absent from pool.tsv, catalogue.tsv, and orders.tsv
    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in (swet_ru / "pool.tsv").read_text(encoding="utf-8").splitlines()[1:]
        if ln.strip()
    }
    assert "076" not in pool_codes, "Order 076 unexpectedly found in targets/swet1921/pool.tsv"

    cat_path = swet_ru / "catalogue.tsv"
    if cat_path.is_file():
        cat_txt = cat_path.read_text(encoding="utf-8")
        assert not re.search(r"(^|\t)076(\t|$)", cat_txt, re.M), "Order 076 found in swet1921/catalogue.tsv"

    ord_path = swet_la / "orders.tsv"
    if ord_path.is_file():
        la_codes = {
            ln.split("\t")[0].strip()
            for ln in ord_path.read_text(encoding="utf-8").splitlines()[1:]
            if ln.strip()
        }
        assert "076" not in la_codes, "Order 076 unexpectedly found in targets/swet1921_latin/orders.tsv"

    # 2. Load frozen external tables & language model
    dec = {
        t: str(r)
        for r, ln in enumerate((swet_ru / "decimal.txt").read_text(encoding="utf-8").splitlines())
        for t in ln.strip().split()
    }
    key_ru, pair_counts = {}, {}
    for line in (swet_ru / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            key_ru[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit():
                pair_counts[p[0]] = int(p[2])
    bi_counts = np.zeros((100, 100), dtype=float)
    for line in (swet_ru / "contacts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi_counts[int(p[0]), int(p[1])] = float(p[2])
    if sum(pair_counts.values()) == 0:
        row_s = bi_counts.sum(1)
        for i in range(100):
            pair_counts[f"{i:02d}"] = int(row_s[i])

    # 3. Parse verbatim scan-direct transcription & apply documented mechanical alignment
    tr = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = tr.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 p. 93):")[1]
    toks = [
        t.strip()
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 125, f"Expected 125 typed tokens, got {len(toks)}"
    assert toks[54:59] == ["00177", "87300", "20408", "12801", "23815"]
    assert toks[59:64] == ["00177", "83300", "20408", "12801", "23815"]

    toks = toks[:59] + toks[64:]
    idx_6106 = toks.index("6106")
    toks[idx_6106] = "6?106"
    idx_075 = toks.index("00075")
    toks = toks[: idx_075 + 1 + 15] + ["?????"] + toks[idx_075 + 1 + 15 :]

    clean = [g for g in toks if g not in COUNTERS]
    assert len(clean) == 117 and clean[0] == "80462"

    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "076" and c == e == "556", f"Indicator mismatch: a={a}, b={b}, c={c}, e={e}"

    raw_digits = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw_digits) == 560 and raw_digits.endswith("00000")
    payload = raw_digits[:556]

    # 4. Undo 21-column Order 076 transposition and decode with frozen key.tsv
    w = 21
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_076:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    pairs = [s[i : i + 2] for i in range(0, 556, 2)]
    assert len(pairs) == 278

    pt_ru = "".join(key_ru.get(p, "?") if p.isdigit() else "?" for p in pairs)
    mapped = sum(1 for p in pairs if p.isdigit() and key_ru.get(p, "?") != "?")
    assert mapped == 273, f"Expected 273/278 mapped pairs, got {mapped}"

    dec_file = (here / "decryption.txt").read_text(encoding="utf-8")
    assert dec_file == pt_ru + "\n", "decryption.txt does not match mechanical Order 076 decode"

    # 5. External DVP score verification
    tb = build_dvp_tensor(swet_ru, key_ru, pair_counts, bi_counts)
    sc_all, sc_valid = score_ru_pairs(pairs, tb)
    assert abs(sc_all - 1.022951) < 1e-4, f"RU DVP score drift: {sc_all}"
    assert abs(sc_valid - 1.041686) < 1e-4, f"RU DVP valid-pair score drift: {sc_valid}"

    print("REPLAY VERIFICATION PASSED (Catalogue #9170 · SWET Nr 544 · Order 076 · w=21)")
    print("  Pool check: Order 076 confirmed absent from pool.tsv, catalogue.tsv, and swet1921_latin/orders.tsv (matches sibling targets/kopp1921no313)")
    print(f"  Indicators: early={early} (a={a}, c={c}) | late={late} (e={e}, b={b}) | fill=4 (00000)")
    print(f"  Mapped    : {mapped}/278 pairs (5 '?' strictly from L03g10 6?106 + missing group ????? at 00075+15)")
    print(f"  RU DVP    : {sc_all:+.6f} (all 278 pairs) | {sc_valid:+.6f} (273 mapped pairs)")
    print(f"  Excerpt   : {pt_ru[:80]} ... {pt_ru[-40:]}")


if __name__ == "__main__":
    main()
