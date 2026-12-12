#!/usr/bin/env python3
"""Self-contained integrity verifier for piasecki1771 (CRLF-tolerant, no bytecode)."""
import hashlib
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent


def sha256_normalized(path: Path) -> str:
    data = path.read_bytes()
    # Normalize CRLF to LF for text files so Windows git/zip checkouts pass cleanly
    if path.suffix.lower() not in {".tsr", ".der", ".pem", ".png", ".jpg", ".zip", ".gz"}:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    # 1. Hygiene checks: zero __pycache__, *.pyc, *.png, *.jpg
    bad_pyc = [p for p in HERE.rglob("*.pyc")] + [p for p in HERE.rglob("__pycache__")]
    assert not bad_pyc, f"Found bytecode artifacts in bundle: {bad_pyc}"
    bad_img = [p for p in HERE.rglob("*.png")] + [p for p in HERE.rglob("*.jpg")]
    assert not bad_img, f"Found binary image artifacts in bundle: {bad_img}"

    # 2. Verify SHA256SUMS.txt
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.exists(), "Missing SHA256SUMS.txt"
    checked = 0
    for ln in sums_path.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        expected, rel = ln.split(None, 1)
        assert rel not in {"NOTES.md", "profile.json"}, f"Living file {rel} must not be in SHA256SUMS.txt"
        target = HERE / rel
        assert target.exists(), f"Missing file in SHA256SUMS.txt: {rel}"
        actual = sha256_normalized(target)
        assert actual == expected, f"SHA256 mismatch for {rel}: {actual} != {expected}"
        checked += 1

    # 3. Import replay.py and confirm mechanical() and reading() return 6 aligned full-page segments
    spec = importlib.util.spec_from_file_location("replay_piasecki1771", str(HERE / "replay.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mech = mod.mechanical()
    read = mod.reading()
    assert len(mech) == 6 and len(read) == 6, f"Expected 6 segments, got {len(mech)}/{len(read)}"
    print(f"OK: verified {checked} files in SHA256SUMS.txt, 6 replay segments, 0 bytecode/image artifacts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
