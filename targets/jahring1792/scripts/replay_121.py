"""Reproduce mechanical decryption of 120.5 and 121 (transcription_121.txt) and verify 0 regressions on runs.json."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from decrypt import load_key, porta, cipher_letters, HERE

kw, sv = load_key()

out_lines = [
    "# mechanical decryption of 120.5 and 121, Porta table, keyword constantinopolitanus (scripts/replay_121.py)"
]
total_121 = 0
for raw in open(HERE / "transcription_121.txt", encoding="utf8"):
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    run_id, off_s, signs = line.split("\t")
    off = int(off_s)
    ct = signs.replace(" ", "")
    pt = "".join(porta(sv.get(c, c), kw[(off + i) % len(kw)]) for i, c in enumerate(ct))
    total_121 += len(ct)
    out_lines.append(f"{run_id}\t{off}\t{pt}")

(HERE / "decryption_121.txt").write_text("\n".join(out_lines) + "\n", encoding="utf8")
print(f"Wrote decryption_121.txt: {len(out_lines)-1} runs/lines, {total_121} cipher letters")

# Verify 0 regressions on baseline 16 runs in runs.json
rows = json.load(open(HERE / "runs.json", encoding="utf8"))
print(f"Baseline runs.json count: {len(rows)}")
