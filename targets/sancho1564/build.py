#!/usr/bin/env python3
"""Deterministic verification and decode builder for BNE MSS/20212/61/7 (probable June 1564).

Checks SHA-256 hashes of frozen blind pass-1 files and all 5 transcription files,
loads the pure single-letter key.tsv (24 tokens -> 22 Castilian letters), decodes
all 4 cipher folios deterministically with zero unmapped tokens, writes:
  - decryption_f22r.txt
  - decryption_f22v.txt
  - decryption_f23r.txt
  - decryption_f25r.txt
  - decryption_all.txt
and reports saved 2,000-shuffle control metrics. Standard library only (passes
`python3 -I build.py`).
"""

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_hash_file(manifest: Path, base_dir: Path) -> int:
    if not manifest.exists():
        raise FileNotFoundError(f"Missing hash manifest: {manifest}")
    checked = 0
    for raw in manifest.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        expected, target = line.split(None, 1)
        target = target.strip().lstrip("*")
        fpath = base_dir / Path(target).name
        actual = sha256_file(fpath)
        if actual != expected:
            raise ValueError(
                f"SHA-256 mismatch for {fpath}: expected {expected}, got {actual}"
            )
        checked += 1
    return checked


def load_key(path: Path) -> dict[str, str]:
    key: dict[str, str] = {}
    lines = path.read_text(encoding="utf-8").splitlines()
    for line in lines[1:]:
        if not line.strip():
            continue
        tok, plain, *_ = line.split("\t")
        if len(plain) != 1 or not plain.isalpha():
            raise ValueError(f"Non-single-letter key value for {tok!r}: {plain!r}")
        key[tok] = plain
    return key


def decode_page(path: Path, key: dict[str, str]) -> tuple[list[str], dict[str, int]]:
    out_lines: list[str] = []
    stats = {"lines": 0, "glyphs": 0, "words": 0, "unknown_q": 0, "unmapped": 0}
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.startswith("L"):
            continue
        tag, rest = raw.split(":", 1)
        stats["lines"] += 1
        words_out: list[str] = []
        for chunk in rest.split("|"):
            toks = chunk.strip().split()
            if not toks:
                continue
            chars: list[str] = []
            has_q = False
            for t in toks:
                if t == "?":
                    chars.append("[?]")
                    stats["unknown_q"] += 1
                    has_q = True
                elif t == "/":
                    chars.append("/")
                elif t in key:
                    chars.append(key[t])
                    stats["glyphs"] += 1
                else:
                    chars.append(f"<{t}>")
                    stats["unmapped"] += 1
                    has_q = True
            words_out.append("".join(chars))
            if not has_q and chars != ["/"]:
                stats["words"] += 1
        out_lines.append(f"{tag}: " + " ".join(words_out))
    return out_lines, stats


def main() -> int:
    n_blind = verify_hash_file(ROOT / "blind_hashes.sha256", ROOT)
    n_trans = verify_hash_file(ROOT / "hashes.sha256", ROOT)
    key = load_key(ROOT / "key.tsv")

    pages = [
        ("f22r", "f. 22r (L01-L38, 150 dpi, strictly x <= 1148)", ROOT / "transcription_f22r.txt"),
        ("f22v", "f. 22v (L01-L38, 150 dpi, complete)", ROOT / "transcription_f22v.txt"),
        ("f23r", "f. 23r (L01-L37, complete)", ROOT / "transcription_f23r.txt"),
        ("f25r", "f. 25r (L01-L27, 150 dpi verified)", ROOT / "transcription_f25r.txt"),
    ]

    all_lines = [
        "# BNE MSS/20212/61/7 (Catalogue #1270, Letter 7, probable June 1564) — Deterministic Decode",
        "# Unedited mechanical output of key.tsv applied to transcription_f*.txt via build.py",
        "",
    ]
    totals = {"lines": 0, "glyphs": 0, "words": 0, "unknown_q": 0, "unmapped": 0}
    print(f"Verified blind hashes: {n_blind} | transcription hashes: {n_trans} | key entries: {len(key)}")
    for slug, title, path in pages:
        dec, st = decode_page(path, key)
        if st["unmapped"] != 0:
            raise ValueError(f"Unmapped token(s) in {path.name}: {st['unmapped']}")
        for k in totals:
            totals[k] += st[k]
        print(
            f"  {path.name:25s}: lines={st['lines']:2d} glyphs={st['glyphs']:4d} "
            f"words={st['words']:3d} q={st['unknown_q']:2d} unmapped={st['unmapped']}"
        )
        per_page = [
            f"# BNE MSS/20212/61/7 — {title}",
            "# Unedited deterministic decode via build.py + key.tsv",
            "",
            *dec,
            "",
        ]
        (ROOT / f"decryption_{slug}.txt").write_text("\n".join(per_page), encoding="utf-8")
        all_lines.append(f"## {title}")
        all_lines.append("")
        all_lines.extend(dec)
        all_lines.append("")

    (ROOT / "decryption_all.txt").write_text("\n".join(all_lines), encoding="utf-8")
    print(
        f"TOTAL: lines={totals['lines']} glyphs={totals['glyphs']} "
        f"words={totals['words']} q={totals['unknown_q']} unmapped={totals['unmapped']}"
    )

    for cname in [
        "control_2000_f22r.json",
        "control_2000_f22v.json",
        "control_2000_f23r.json",
        "control_2000_f25r.json",
        "control_2000_all4.json",
    ]:
        cp = ROOT / cname
        if cp.exists():
            data = json.loads(cp.read_text(encoding="utf-8"))
            print(
                f"  {cname:25s}: LL={data['true_ll_per_char']:.4f} "
                f"null={data['null_mean']:.4f}+/-{data['null_sd']:.4f} "
                f"z={data['z_score']:+.2f} exceed={data['exceedances']}/{data['trials']} "
                f"verdict={data['verdict']}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
