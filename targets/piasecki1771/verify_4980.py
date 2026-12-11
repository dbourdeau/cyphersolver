#!/usr/bin/env python3
"""Verify integrity and replay module of piasecki1771 (#4980 & #4938)."""
import hashlib
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent

def sha256_lf(p: Path) -> str:
    data = p.read_bytes()
    if p.suffix.lower() in {".txt", ".tsv", ".json", ".md", ".py", ".sha256"}:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()

def main() -> int:
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    checked = 0
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        expected, rel = ln.split("  ", 1)
        assert rel not in {"NOTES.md", "profile.json"}, f"Living file {rel} must not be in SHA256SUMS.txt"
        fp = HERE / rel
        assert fp.is_file(), f"Missing file: {rel}"
        actual = sha256_lf(fp)
        assert actual == expected, f"SHA256 mismatch for {rel}: {actual} != {expected}"
        checked += 1

    # Import replay.py and confirm mechanical() and reading() return 6 aligned full-page segments
    spec = importlib.util.spec_from_file_location("replay_piasecki1771", str(HERE / "replay.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mech = mod.mechanical()
    read = mod.reading()
    assert len(mech) == 6 and len(read) == 6, f"Expected 6 segments, got {len(mech)}/{len(read)}"
    print(f"[OK] verify_4980.py passed ({checked} files verified, 6 replay segments)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
