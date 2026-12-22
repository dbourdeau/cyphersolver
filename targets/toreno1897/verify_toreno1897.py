#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe bundle verifier for toreno1897 (default read-only; --regen-sums updates SHA256SUMS.txt)."""
import argparse
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
EXCLUDED_FROM_SUMS = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
UNLOCKED_FOR_MERGE = {"NOTES.md", "profile.json", "verify_toreno1897.py"}
BINARY_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff", ".pdf", ".webp"}


def norm_sha256(path: pathlib.Path) -> str:
    data = path.read_bytes()
    if path.suffix.lower() not in {".tsr", ".tsq"}:
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def regen_sums():
    lines = []
    for p in sorted(HERE.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        rel = p.relative_to(HERE).as_posix()
        if rel in EXCLUDED_FROM_SUMS:
            continue
        lines.append(f"{norm_sha256(p)}  {rel}")
    (HERE / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Regenerated SHA256SUMS.txt ({len(lines)} entries)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--regen-sums", action="store_true", help="Regenerate SHA256SUMS.txt (excluding NOTES.md, profile.json, SHA256SUMS.txt)")
    args = ap.parse_args()
    if args.regen_sums:
        regen_sums()
        return

    errors = []

    # 1. Zero image/PDF binaries in bundle
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() in BINARY_EXTS:
            errors.append(f"Binary/image file forbidden in bundle: {p.relative_to(HERE)}")

    # 2. Verify SHA256SUMS.txt completeness (strictly excluding NOTES.md, profile.json, SHA256SUMS.txt)
    sums_path = HERE / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("Missing SHA256SUMS.txt")
    else:
        listed = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            h, rel = line.split(None, 1)
            rel = rel.strip()
            if rel in EXCLUDED_FROM_SUMS:
                errors.append(f"Excluded file must not be in SHA256SUMS.txt: {rel}")
            listed[rel] = h
        actual_files = {
            p.relative_to(HERE).as_posix()
            for p in HERE.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.relative_to(HERE).as_posix() not in EXCLUDED_FROM_SUMS
        }
        for missing in sorted(actual_files - set(listed)):
            errors.append(f"Unlisted file in SHA256SUMS.txt: {missing}")
        for extra in sorted(set(listed) - actual_files):
            errors.append(f"Missing file listed in SHA256SUMS.txt: {extra}")
        for rel, exp in sorted(listed.items()):
            fp = HERE / rel
            if fp.exists():
                got = norm_sha256(fp)
                if got != exp:
                    errors.append(f"SHA256 mismatch on {rel}: expected {exp[:12]} got {got[:12]}")

    # 3. Verify frames.tsv 64-hex SHA256
    frames = HERE / "frames.tsv"
    if not frames.exists():
        errors.append("Missing frames.tsv")
    else:
        rows = frames.read_text(encoding="utf-8").splitlines()[1:]
        if len(rows) < 96:
            errors.append(f"frames.tsv has {len(rows)} rows, expected >= 96")
        for idx, r in enumerate(rows, 2):
            cols = r.split("\t")
            if not re.fullmatch(r"[0-9a-f]{64}", cols[-1]):
                errors.append(f"frames.tsv line {idx}: invalid sha256 {cols[-1]!r}")

    # 4. Zero leaked local paths or em/en-dashes (NOTES.md and profile.json left unlocked from em-dash lint for maintainer merge edits)
    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in {".tsr", ".tsq"} or "__pycache__" in p.parts:
            continue
        if p.name == "verify_toreno1897.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        if p.name not in UNLOCKED_FOR_MERGE and ("\u2014" in txt or "\u2013" in txt):
            errors.append(f"Unicode em/en-dash in {p.relative_to(HERE)}")
        if re.search(r"[A-Za-z]:\\|/Users/|/home/", txt):
            errors.append(f"Leaked local path in {p.relative_to(HERE)}")

    # 5. Cross-file 51-doc parity check & replay.json vs validation.tsv unit parity
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    n_docs = len(prof.get("documents", []))
    n_texts = len((prof.get("outcome") or {}).get("texts", []))
    n_tr = len(list((HERE / "transcriptions").glob("*.txt")))
    n_dec = len(list((HERE / "decryptions").glob("*.txt")))
    n_rd = len(list((HERE / "readings").glob("*.md")))
    n_tl = len(list((HERE / "translations").glob("*.md")))
    if not (n_docs == n_texts == n_tr == n_dec == n_rd == n_tl == 51):
        errors.append(f"51-doc parity mismatch: docs={n_docs} texts={n_texts} tr={n_tr} dec={n_dec} rd={n_rd} tl={n_tl}")
    rj = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    val_lines = sum(
        1 for ln in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    )
    if rj.get("units", {}).get("counted") != val_lines:
        errors.append(f"Unit count mismatch: replay.json={rj.get('units', {}).get('counted')} vs validation.tsv={val_lines}")
    for doc in prof.get("documents", []):
        did = doc["id"]
        toks = []
        for raw in (HERE / "transcriptions" / f"{did}.txt").read_text(encoding="utf-8").splitlines():
            ln = raw.strip()
            if not ln or ln.startswith("#"):
                continue
            for part in re.split(r"\{[^}]*\}", ln):
                toks.extend(re.findall(r"[0-9?]{3,4}", part))
        ln_obj = doc.get("length", {})
        if ln_obj.get("tokens") != len(toks) or ln_obj.get("distinct") != len(set(toks)):
            errors.append(f"Length mismatch on {did}: profile=({ln_obj.get('tokens')},{ln_obj.get('distinct')}) vs transcription=({len(toks)},{len(set(toks))})")
    doc_read_map = {d["id"]: d.get("read") for d in prof.get("documents", [])}
    for t in (prof.get("outcome") or {}).get("texts", []):
        did = t["doc"]
        if "counted as read" in t.get("note", "").lower():
            errors.append(f"outcome.texts[{did}].note still contains 'counted as read'")
        rtxt = re.sub(r"<!--.*?-->", "", (HERE / "readings" / f"{did}.md").read_text(encoding="utf-8"), flags=re.S)
        spans = re.findall(r"⟦(.*?)⟧", rtxt, flags=re.S)
        cw = hl = 0
        for sp in spans:
            depth = 0
            for raw_w in sp.split():
                has_br = ("[" in raw_w) or ("]" in raw_w) or (depth > 0)
                depth += raw_w.count("[") - raw_w.count("]")
                depth = max(0, depth)
                has_pl = "{+" in raw_w
                if re.search(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9\[\]\.]", raw_w):
                    cw += 1
                    if has_br or has_pl:
                        hl += 1
        rs = round((cw - hl) / cw, 4) if cw else 0.0
        st = "read" if rs >= 0.95 else "read in part"
        if (t.get("cipher_words"), t.get("holes"), t.get("read_share"), t.get("state"), doc_read_map.get(did)) != (cw, hl, rs, st, st):
            errors.append(f"Hole recount mismatch on {did}: profile={(t.get('cipher_words'), t.get('holes'), t.get('read_share'), t.get('state'), doc_read_map.get(did))} vs readings={(cw, hl, rs, st, st)}")

    # 6. Verify RESULT_v1.json verdict
    res_p = HERE / "verification" / "RESULT_v1.json"
    if not res_p.exists():
        errors.append("Missing verification/RESULT_v1.json")
    else:
        res = json.loads(res_p.read_text(encoding="utf-8"))
        if res.get("verdict") != "VALIDATED":
            errors.append(f"Unexpected holdout verdict: {res.get('verdict')}")

    if errors:
        for e in errors[:30]:
            print("FAIL:", e)
        sys.exit(1)
    print("verify_toreno1897.py: PASS (all checks ok)")


if __name__ == "__main__":
    main()
