#!/usr/bin/env python3
"""Pure-stdlib, CRLF-safe bundle verifier for campos1897 (default read-only; --regen-sums updates SHA256SUMS.txt)."""
import argparse
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
EXCLUDED_FROM_SUMS = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
UNLOCKED_FOR_MERGE = {"NOTES.md", "profile.json", "verify_campos1897.py"}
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
    ap.add_argument("--regen-sums", action="store_true")
    args = ap.parse_args()
    if args.regen_sums:
        regen_sums()
        return

    errors = []
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix.lower() in BINARY_EXTS:
            errors.append(f"Binary/image file forbidden: {p.relative_to(HERE)}")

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
                errors.append(f"Excluded file in SHA256SUMS.txt: {rel}")
            listed[rel] = h
        actual = {
            p.relative_to(HERE).as_posix()
            for p in HERE.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.relative_to(HERE).as_posix() not in EXCLUDED_FROM_SUMS
        }
        for m in sorted(actual - set(listed)):
            errors.append(f"Unlisted file: {m}")
        for e in sorted(set(listed) - actual):
            errors.append(f"Missing listed file: {e}")
        for rel, exp in sorted(listed.items()):
            fp = HERE / rel
            if fp.exists() and norm_sha256(fp) != exp:
                errors.append(f"SHA256 mismatch: {rel}")

    frames = HERE / "frames.tsv"
    if not frames.exists():
        errors.append("Missing frames.tsv")
    else:
        rows = frames.read_text(encoding="utf-8").splitlines()[1:]
        for idx, r in enumerate(rows, 2):
            cols = r.split("\t")
            if not re.fullmatch(r"[0-9a-f]{64}", cols[-1]):
                errors.append(f"frames.tsv line {idx}: invalid sha256")

    for p in HERE.rglob("*"):
        if not p.is_file() or p.suffix.lower() in {".tsr", ".tsq"} or "__pycache__" in p.parts:
            continue
        if p.name == "verify_campos1897.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        if p.name not in UNLOCKED_FOR_MERGE and ("\u2014" in txt or "\u2013" in txt):
            errors.append(f"Unicode dash in {p.relative_to(HERE)}")
        if re.search(r"[A-Za-z]:\\|/Users/|/home/", txt):
            errors.append(f"Leaked local path in {p.relative_to(HERE)}")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    n_docs = len(prof.get("documents", []))
    n_texts = len((prof.get("outcome") or {}).get("texts", []))
    n_tr = len(list((HERE / "transcriptions").glob("*.txt")))
    n_dec = len(list((HERE / "decryptions").glob("*.txt")))
    n_rd = len(list((HERE / "readings").glob("*.md")))
    n_tl = len(list((HERE / "translations").glob("*.md")))
    if not (n_docs == n_texts == n_tr == n_dec == n_rd == n_tl == 7):
        errors.append(f"7-doc parity mismatch: docs={n_docs} texts={n_texts} tr={n_tr} dec={n_dec} rd={n_rd} tl={n_tl}")

    for d in prof.get("documents", []):
        tf = HERE / d["length"]["file"]
        toks = []
        for raw in tf.read_text(encoding="utf-8").splitlines():
            if raw.strip() and not raw.strip().startswith("#"):
                for part in re.split(r"\{[^}]*\}", raw):
                    toks.extend(re.findall(r"[0-9]+", part))
        if len(toks) != d["length"]["tokens"] or len(set(toks)) != d["length"]["distinct"]:
            errors.append(f"length.tokens mismatch on #{d['id']}: profile=({d['length']['tokens']},{d['length']['distinct']}) actual=({len(toks)},{len(set(toks))})")

    rj = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    val_lines = sum(
        1 for ln in (HERE / "validation.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    )
    rj_units = rj.get("units", {}).get("counted", 0) + rj.get("units", {}).get("no-value", 0)
    if rj_units != val_lines:
        errors.append(f"replay.json units ({rj_units}) != validation.tsv lines ({val_lines})")

    doc_read_map = {str(d["id"]): d.get("read") for d in prof.get("documents", [])}
    for t in (prof.get("outcome") or {}).get("texts", []):
        tid = str(t["doc"])
        rtxt = (HERE / t["reading"]).read_text(encoding="utf-8")
        rtxt = re.sub(r"<!--.*?-->", "", rtxt, flags=re.S)
        rwords = [w for sp in re.findall(r"⟦(.*?)⟧", rtxt, flags=re.S) for w in sp.split() if re.search(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]", w)]
        rholes = [w for w in rwords if "{+" in w or "[" in w]
        rn, rh = len(rwords), len(rholes)
        rrs = round((rn - rh) / rn, 4) if rn else 0.0
        rst = "read" if rrs >= 0.95 else "read in part"
        if (t.get("cipher_words"), t.get("holes"), t.get("read_share"), t.get("state")) != (rn, rh, rrs, rst):
            errors.append(f"outcome.texts recount mismatch on #{tid}: profile=({t.get('cipher_words')},{t.get('holes')},{t.get('read_share')},{t.get('state')}) readings=({rn},{rh},{rrs},{rst})")
        if doc_read_map.get(tid) != rst:
            errors.append(f"documents[].read mismatch on #{tid}: {doc_read_map.get(tid)} != {rst}")
        if "counted as read" in (t.get("note") or "").lower():
            errors.append(f"outcome.texts note for #{tid} still says 'counted as read'")

    if errors:
        for e in errors:
            print("FAIL:", e)
        sys.exit(1)
    print(f"OK: verify_campos1897.py passed (0 errors, 7 docs, {val_lines} units)")


if __name__ == "__main__":
    main()
