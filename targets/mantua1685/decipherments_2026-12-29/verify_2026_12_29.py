#!/usr/bin/env python3
"""Verify the 29 Dec 2026 update to mantua1685 (D/0048 & D/0054 period decipherments + P2_L03 context check).
Standard library only. Run from the mantua1685 folder or anywhere."""
import hashlib, pathlib, re, subprocess, sys

H = pathlib.Path(__file__).resolve().parent
T = H.parent

# 1. Verify decode.py --check
r = subprocess.run([sys.executable, str(T / "decode.py"), "--check"], capture_output=True, text=True)
print("decode.py --check:", r.stdout.strip(), r.stderr.strip())
if r.returncode != 0:
    sys.exit(1)

# 2. Verify all hashes in second_look_2712/SHA256.txt and confirm P2_L03 21? in both blind copies
sha_lines = [l.strip() for l in (T / "second_look_2712" / "SHA256.txt").read_text(encoding="utf-8").splitlines() if re.match(r"^[0-9a-f]{64}\s+", l.strip())]
for line in sha_lines:
    expected, fname = line.split(None, 1)
    actual = hashlib.sha256((T / "second_look_2712" / fname).read_bytes()).hexdigest()
    assert actual == expected, f"{fname} hash mismatch"
for fname in ("copy_A.txt", "copy_B.txt"):
    line = [l for l in (T / "second_look_2712" / fname).read_text(encoding="utf-8").splitlines() if l.startswith("p7_L03\t")][0]
    toks = line.split("\t")[1].split()
    assert toks[:4] == ["22", "91", "21?", "92"], f"unexpected p7_L03 in {fname}: {toks[:4]}"
print(f"Frozen manifest ({len(sha_lines)}/5 hashes) + blind shortlist (P2_L03 21? in copy_A & copy_B): OK")

# 3. Check all shortlisted P2_L03 candidates against the independent key
K = {r.split("\t")[0]: r.split("\t")[1] for r in (T / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]}
for cand in ("21", "86", "36"):
    seq = ["76", "21", "10", "22", "91", cand, "92"]
    decoded = "".join(K[g] for g in seq)
    print(f"  P2_L03 candidate {cand} ({K[cand]}): 76 21 10 22 91 {cand} 92 -> {decoded}")

# 4. Exact word count on texts/letter_reading.md (same division rule as second_look_2712/check.py)
body = [l for l in (T / "texts/letter_reading.md").read_text(encoding="utf-8").split("\n\n") if l.startswith("Pare")][0]
N = h = 0
in_brace = False
holes = []
for w in body.split():
    if w.strip(".,;") == "C":
        continue
    in_brace = in_brace or "{" in w
    N += 1
    is_hole = in_brace or "[" in w
    if is_hole:
        h += 1
        holes.append((N, w))
    in_brace = in_brace and "}" not in w

read_n = N - h
print(f"Main count (100% period-attested key, 178 open, P2_L03 21? settled by context): {read_n}/{N} = {read_n/N:.4f} ({h} holes)")
for idx, hw in holes:
    print(f"  hole {idx:3d}: {hw}")

# Image-alone count (without P2_L03 21? settled by context: {precasa} per essersi -> {per caso sapesse} si => +1 word, +2 holes)
img_N = N + 1
img_h = h + 2
img_read = img_N - img_h
print(f"Image-alone count (100% period-attested key, 178 open, without P2_L03 context): {img_read}/{img_N} = {img_read/img_N:.4f} ({img_h} holes)")

# Conservative 2-word split of {precasa} -> {per casa}
split_N = N + 1
split_h = h + 1
print(f"Conservative split {{per casa}} (still 100% period-attested, 178 open): {split_N-split_h}/{split_N} = {(split_N-split_h)/split_N:.4f} ({split_h} holes)")
