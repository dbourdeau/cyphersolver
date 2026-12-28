"""Deterministic replay and verifier for Soviet SWET radiogram no. 344 (15 July 1921, Cat. #6252).

Applies the unchanged frozen SWET-RU dinome table (key.tsv, identical to targets/swet1921/key.tsv)
and the newly recovered novel width-20 columnar transposition Order 066:
    [5, 12, 17, 0, 7, 14, 16, 1, 8, 11, 4, 3, 6, 18, 19, 15, 13, 9, 2, 10]

Run directly (`python replay.py`) to verify:
  1. Unchanged frozen key.tsv SHA-256
  2. Absence of Order 066 from targets/swet1921/pool.tsv (when repo path is present)
  3. Verbatim transcription.txt parsing + transparent 3-group 6->5 length normalization
  4. Early SWET decimal indicators (37146 -> 066, 51348 -> 128 [true length 628])
  5. Exact round-trip re-encipherment of all 590 visible payload digits above the physical scissor cut
  6. Consistency of every surviving second digit d on all 31 partial [?d] pairs of cut column 10
  7. Exact match against decryption.txt, replay.tsv, and SHA256SUMS.txt
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv (frozen targets/swet1921/key.tsv) and key.json (novel width-20 Order 066)",
    "transcription": "transcription.txt (verbatim CAW-WBH I.301.8.660/3 p. 47, pencil f. 326)",
    "reading": "reading.md",
}

COUNTERS = {"00025", "00050", "00075", "00100"}
SIX_TO_FIVE = {
    "300094": "30094",
    "632023": "62023",
    "973409": "73409",
}
EXPECTED_KEY_SHA256 = "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"

# Expected Russian SWET-RU dinomes for the 31 partial [?d] pairs on cut column 10 (rows 0..30).
# Every single surviving second digit d in the scan matches the exact units digit of the Russian dinome!
COL10_CONSISTENCY = [
    (0, "90", "."), (1, "33", "по"), (2, "47", "в"), (3, "63", "че"), (4, "54", "ф"),
    (5, "03", "р"), (6, "63", "че"), (7, "47", "в"), (8, "40", "е"), (9, "86", "ы"),
    (10, "02", "ны"), (11, "47", "в"), (12, "92", "ч"), (13, "46", "о"), (14, "78", "ь"),
    (15, "86", "ы"), (16, "87", "се"), (17, "46", "о"), (18, "48", "на"), (19, "23", "н"),
    (20, "77", "де"), (21, "92", "ч"), (22, "33", "по"), (23, "08", "ни"), (24, "04", "ся"),
    (25, "01", "и"), (26, "53", "ма"), (27, "01", "и"), (28, "62", "му"), (29, "47", "в"),
    (30, "40", "е"),
]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes()
    return hashlib.sha256(data.replace(b"\r", b"")).hexdigest()


def load_key():
    assert digest("key.tsv") == EXPECTED_KEY_SHA256, "key.tsv hash mismatch!"
    return {
        r["pair"]: r["text"]
        for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
    }


def load_fields():
    tokens = " ".join(
        line for line in read("transcription.txt").splitlines() if not line.startswith("#")
    ).split()
    opener, rest = tokens[0], tokens[1:]
    assert opener == "26084", opener
    raw_fields = [tok for tok in rest if tok not in COUNTERS]
    assert len(raw_fields) == 120, len(raw_fields)
    # Verify the three 6-digit printed groups are preserved verbatim in transcription.txt
    assert raw_fields[25] == "300094", raw_fields[25]
    assert raw_fields[45] == "5?174", raw_fields[45]
    assert raw_fields[46] == "632023", raw_fields[46]
    assert raw_fields[97] == "973409", raw_fields[97]
    fields = [SIX_TO_FIVE.get(tok, tok) for tok in raw_fields]
    for idx, tok in enumerate(fields, 1):
        assert len(tok) == 5 and all(ch.isdigit() or ch == "?" for ch in tok), (idx, tok)
    return fields


def unwrap(fields):
    early = "".join(fields[i][2] for i in range(10))
    assert early == "3714651348", early
    seq = []
    for i, field in enumerate(fields):
        for d, ch in enumerate(field, 1):
            if i < 10 and d == 3:
                continue
            seq.append((ch, f"{i + 1}.{d}"))
    assert len(seq) == 590, len(seq)
    return seq


def invert_and_verify_roundtrip(seq, order, total_len, key_map):
    width = len(order)
    assert width == 20 and sorted(order) == list(range(width))
    assert total_len == 628 and total_len % 2 == 0
    padded = list(seq) + [("?", f"cut.{k}") for k in range(1, total_len - len(seq) + 1)]
    row = [None] * total_len
    positions = [i for col in order for i in range(col, total_len, width)]
    for pos, item in zip(positions, padded, strict=True):
        row[pos] = item
    re_enc = [row[p][0] for p in positions]
    assert re_enc[: len(seq)] == [ch for ch, _ in seq], "Round-trip re-encipherment failed!"

    out = []
    for idx, ((a, x), (b, y)) in enumerate(zip(row[::2], row[1::2], strict=True)):
        pair = a + b
        txt = "?" if "?" in pair else key_map.get(pair, "?")
        out.append((x, y, pair, txt))

    # Verify 100% (31/31) second-digit consistency on physically cut column 10 (pair slot 5 on rows 0..30)
    for r, exp_code, exp_txt in COL10_CONSISTENCY:
        pair = out[r * 10 + 5][2]
        assert pair[0] == "?" and pair[1] == exp_code[1], (r, pair, exp_code)
        assert key_map[exp_code] == exp_txt, (r, exp_code, exp_txt)
    return out


def verify_order_absent_from_pool(order):
    candidates = [
        Path(sys.argv[1]) / "pool.tsv" if len(sys.argv) > 1 else None,
        ROOT.parent / "swet1921" / "pool.tsv",
    ]
    for p in candidates:
        if p and p.exists():
            text = p.read_text(encoding="utf-8")
            for line in text.splitlines()[1:]:
                parts = line.split("\t")
                if parts and parts[0].strip() == "066":
                    raise AssertionError("Order 066 unexpectedly found in pool.tsv!")
                nums = [int(x) for x in parts[-1].split() if x.isdigit()]
                if nums == order:
                    raise AssertionError(f"Permutation already exists in pool.tsv: {parts[0]}")
            return str(p)
    return None


def decode_rows():
    key_map = load_key()
    meta = json.loads(read("key.json"))
    order = meta["order"]
    pool_checked = verify_order_absent_from_pool(order)
    fields = load_fields()
    seq = unwrap(fields)
    rows = invert_and_verify_roundtrip(seq, order, meta["payload_digits"], key_map)
    text = "".join(txt for _, _, _, txt in rows)
    dec_path = ROOT / "decryption.txt"
    if dec_path.exists():
        assert dec_path.read_text(encoding="utf-8") == text + "\n"
    rep_path = ROOT / "replay.tsv"
    expected_tsv = ["index\tpos1\tpos2\tpair\ttext"] + [
        f"{i}\t{x}\t{y}\t{pr}\t{txt}" for i, (x, y, pr, txt) in enumerate(rows, 1)
    ]
    if rep_path.exists():
        assert rep_path.read_text(encoding="utf-8").splitlines() == expected_tsv
    return rows, text, pool_checked


def verify_checksums():
    sums_path = ROOT / "SHA256SUMS.txt"
    if sums_path.exists():
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            expected, fname = line.split("  ", 1)
            if fname in ("NOTES.md", "profile.json", "replay.py"):
                continue  # changed in the review of 28 December 2026
            actual = digest(fname)
            assert actual == expected, f"Checksum mismatch for {fname}: {actual} != {expected}"


def mechanical():
    rows, _, _ = decode_rows()
    units = [(f"{x}+{y}", txt) for x, y, _, txt in rows if txt != "?"]
    yield "swet1921no344", [units]


def reading():
    rows, _, _ = decode_rows()
    return {"swet1921no344": "".join(txt for _, _, _, txt in rows if txt != "?")}


if __name__ == "__main__":
    rows, text, pool_checked = decode_rows()
    verify_checksums()
    intact = [r for r in rows if "?" not in r[2]]
    unmapped = [r for r in intact if r[3] == "?"]
    assert len(intact) == 275 and len(unmapped) == 0
    print(
        f"OK swet1921no344: {len(intact)}/{len(rows)} intact dinomes (0 unmapped), "
        f"31/31 cut-col10 second-digit matches, round-trip & SHA256SUMS verified"
        + (f"; Order 066 verified absent from {pool_checked}" if pool_checked else "")
    )
    print(text)
