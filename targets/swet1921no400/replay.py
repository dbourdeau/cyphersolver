#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #9214 (swet1921no400, Order 020, w=29).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv, catalogue.tsv}).
Exits with status 0 iff:
  1. Order 020 is confirmed absent from targets/swet1921/pool.tsv, targets/swet1921/catalogue.tsv,
     and targets/swet1921_latin/orders.tsv.
  2. Counter-based deduplication of consecutive doubled groups (10595, 81226) and masking of the
     single lost group (????? at index 141) restore exact indicators a = b = 020, c = e = 956.
  3. Mechanical decryption matches decryption.txt byte-for-byte (468/478 pairs mapped).
  4. External DVP 4-gram + contact score matches verified value (+1.022608).
"""
import gzip
import re
import sys
from pathlib import Path
import numpy as np

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_020 = [1, 6, 24, 2, 5, 8, 13, 0, 10, 17, 23, 9, 18, 28, 21, 22, 20, 25, 7, 12, 3, 11, 14, 16, 15, 4, 19, 27, 26]
COUNTERS = {"00025", "00050", "00075", "00100", "00125", "00150", "00175", "00200"}
LOST_GROUP_INS_IDX = 141


def find_swet_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent / "swet1921",
        here.parent.parent / "targets" / "swet1921",
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921"),
    ]
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1]).resolve()
        cands.insert(0, arg)
        cands.insert(1, arg / "targets" / "swet1921")
    for c in cands:
        if (c / "key.tsv").is_file() and (c / "dvp.u32.gz").is_file():
            return c
    raise FileNotFoundError(
        "Could not locate frozen targets/swet1921 directory; pass its path as argv[1]."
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
            if {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch) in ABC
        )

    letters = [fold(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array(
        [sum(ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts],
        dtype=np.int64,
    )
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + ABC.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    return (0.72 * pair_tb[None, :, :] + 0.97 * gain).astype(np.float32)


def main():
    here = Path(__file__).resolve().parent
    swet_dir = find_swet_dir()

    # 1. Assert Order 020 absent from pool.tsv, catalogue.tsv, and swet1921_latin/orders.tsv
    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in (swet_dir / "pool.tsv").read_text(encoding="utf-8").splitlines()[1:]
        if ln.strip()
    }
    assert "020" not in pool_codes, "Order 020 unexpectedly found in targets/swet1921/pool.tsv"

    cat_path = swet_dir / "catalogue.tsv"
    if cat_path.is_file():
        assert not re.search(r"(^|\t)020(\t|$)", cat_path.read_text(encoding="utf-8"), re.M), (
            "Order 020 unexpectedly found in targets/swet1921/catalogue.tsv"
        )

    ord_path = swet_dir.parent / "swet1921_latin" / "orders.tsv"
    if ord_path.is_file():
        la_codes = {
            ln.split("\t")[0].strip()
            for ln in ord_path.read_text(encoding="utf-8").splitlines()[1:]
            if ln.strip()
        }
        assert "020" not in la_codes, "Order 020 unexpectedly found in targets/swet1921_latin/orders.tsv"

    # 2. Load frozen external assets
    dec = {
        t: str(r)
        for r, ln in enumerate((swet_dir / "decimal.txt").read_text(encoding="utf-8").splitlines())
        for t in ln.strip().split()
    }
    key_map, pair_counts = {}, {}
    for line in (swet_dir / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            key_map[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit():
                pair_counts[p[0]] = int(p[2])
    bi_counts = np.zeros((100, 100), dtype=float)
    for line in (swet_dir / "contacts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi_counts[int(p[0]), int(p[1])] = float(p[2])
    if sum(pair_counts.values()) == 0:
        row_s = bi_counts.sum(1)
        for i in range(100):
            pair_counts[f"{i:02d}"] = int(row_s[i])

    # 3. Parse scan-direct transcription, deduplicate 10595/81226, mask 1 lost group at 141
    tr = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = tr.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 pp. 85-87):")[1]
    toks = [
        t
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 205
    cl = [g for g in toks if g not in COUNTERS]
    dedup = []
    for g in cl:
        if g in ("10595", "81226") and dedup and dedup[-1] == g:
            continue
        dedup.append(g)
    assert len(dedup) == 196
    aligned = dedup[:LOST_GROUP_INS_IDX] + ["?????"] + dedup[LOST_GROUP_INS_IDX:]
    assert len(aligned) == 197 and aligned[0] == "2460"

    bg = aligned[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "020" and c == e == "956", f"Indicator mismatch: a={a}, b={b}, c={c}, e={e}"

    raw_digits = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw_digits) == 960 and raw_digits.endswith("0000")
    payload = raw_digits[:956]

    # 4. Decrypt and score
    w = 29
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_020:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    pairs = [s[i : i + 2] for i in range(0, 956, 2)]
    pt = "".join(key_map.get(p, f"[{p}]") for p in pairs)
    unm = sum(1 for p in pairs if key_map.get(p, "?") == "?")

    tb = build_dvp_tensor(swet_dir, key_map, pair_counts, bi_counts)
    a_prev, b_prev, tot = 100, 100, 0.0
    for pr in pairs:
        if not pr.isdigit():
            a_prev, b_prev = 100, 100
            continue
        sg = int(pr)
        tot += float(tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
    sc = tot / len(pairs)

    dec_file = (here / "decryption.txt").read_text(encoding="utf-8").strip()
    assert dec_file == pt, "decryption.txt does not match mechanical Order 020 output"
    assert unm == 10
    assert abs(sc - 1.022608) < 1e-4, f"Score drift: {sc}"
    assert "михальского" in pt and "витоса" in pt and pt.endswith("продолжениеслед.")

    print("REPLAY VERIFICATION PASSED (Catalogue #9214 · SWET Nr 400 · Unpublished Order 020 · w=29)")
    print("  Novelty   : Order 020 confirmed absent from pool.tsv, catalogue.tsv, and swet1921_latin/orders.tsv")
    print(f"  Indicators: early={early} (a={a}, c={c}) | late={late} (e={e}, b={b}) | fill=4")
    print(f"  Alignment : deduplicated L24 10595 & L26 81226; 1 lost group masked ????? at idx {LOST_GROUP_INS_IDX}")
    print(f"  Score     : unmapped={unm}/478 | DVP score={sc:+.6f}")
    print(f"  Plaintext : {pt[:110]} ... {pt[-45:]}")


if __name__ == "__main__":
    main()
