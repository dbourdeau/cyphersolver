#!/usr/bin/env python3
"""Self-contained integrity verifier for nauplion1825 (Catalogue #11882). Pure Python stdlib, CRLF-safe."""
import argparse
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXCLUDED_FROM_SUMS = {"NOTES.md", "profile.json", "SHA256SUMS.txt"}
MEDIA_EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf", ".bmp", ".webp", ".gif"}
LOCAL_PATH_RE = re.compile(r"[A-Za-z]:\\|/Users/|/home/")
EXPECTED_MANIFEST_SHA = "e3d486e58031da9f0a83fb8d137c97572dc139be33bb504a76ae21591f15a744"
EXPECTED_RESULT_SHA = "689757a883cc728f06e03655111b8ee37fc6394302e9e3c73a1c4ae91b78e727"


def sha256_lf(path):
    data = open(path, "rb").read()
    if not path.endswith((".tsr", ".tsq")):
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def iter_files():
    out = []
    for root, dirs, files in os.walk(HERE):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for fn in sorted(files):
            rel = os.path.relpath(os.path.join(root, fn), HERE).replace("\\", "/")
            out.append(rel)
    return out


def regen_sums():
    lines = []
    for rel in iter_files():
        if rel in EXCLUDED_FROM_SUMS:
            continue
        lines.append(f"{sha256_lf(os.path.join(HERE, rel))}  {rel}")
    with open(os.path.join(HERE, "SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Regenerated SHA256SUMS.txt ({len(lines)} files)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--regen-sums", action="store_true")
    ap.add_argument("--strict-lf", action="store_true")
    args = ap.parse_args()
    if args.regen_sums:
        regen_sums()
        return

    errors = []
    files = iter_files()
    for rel in files:
        if os.path.splitext(rel)[1].lower() in MEDIA_EXTS:
            errors.append(f"Media binary committed: {rel}")

    for rel in files:
        if rel.endswith((".tsr", ".tsq")):
            continue
        raw = open(os.path.join(HERE, rel), "rb").read()
        if raw.startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM in {rel}")
        if args.strict_lf and b"\r\n" in raw:
            errors.append(f"CRLF found in {rel}")
        txt = raw.decode("utf-8", errors="replace")
        if rel not in ("verify_nauplion1825.py",) and LOCAL_PATH_RE.search(txt):
            errors.append(f"Local path leaked in {rel}")
        if rel not in ("NOTES.md", "profile.json") and ("\u2014" in txt or "\u2013" in txt):
            errors.append(f"Unicode em/en-dash in {rel}")

    if sha256_lf(os.path.join(HERE, "verification", "MANIFEST_v1.sha256")) != EXPECTED_MANIFEST_SHA:
        errors.append("verification/MANIFEST_v1.sha256 hash mismatch")
    if sha256_lf(os.path.join(HERE, "verification", "RESULT_v1.json")) != EXPECTED_RESULT_SHA:
        errors.append("verification/RESULT_v1.json hash mismatch")

    sums_path = os.path.join(HERE, "SHA256SUMS.txt")
    if not os.path.isfile(sums_path):
        errors.append("Missing SHA256SUMS.txt")
    else:
        for line in open(sums_path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            h, rel = line.split("  ", 1)
            if rel in EXCLUDED_FROM_SUMS:
                errors.append(f"Excluded file listed in SHA256SUMS.txt: {rel}")
                continue
            p = os.path.join(HERE, rel)
            if not os.path.isfile(p):
                errors.append(f"Missing file from SHA256SUMS.txt: {rel}")
            elif sha256_lf(p) != h:
                errors.append(f"Hash mismatch: {rel}")

    # Verify cipher_tokens.txt parity (172 tokens, 25 distinct)
    ct_toks = [t for l in open(os.path.join(HERE, "cipher_tokens.txt"), encoding="utf-8") if l.strip() and not l.startswith("#") for t in l.split()]
    prof = json.load(open(os.path.join(HERE, "profile.json"), encoding="utf-8"))
    if len(ct_toks) != prof["documents"][0]["length"]["tokens"] or len(set(ct_toks)) != prof["documents"][0]["length"]["distinct"]:
        errors.append(f"cipher_tokens.txt parity mismatch: {len(ct_toks)}/{len(set(ct_toks))} vs profile")

    val_rows = [l for l in open(os.path.join(HERE, "validation.tsv"), encoding="utf-8") if l.strip() and not l.startswith("#")]
    val_letters = [l for l in val_rows if l.strip().split("\t")[1] != "-"]
    rj = json.load(open(os.path.join(HERE, "replay.json"), encoding="utf-8"))
    ru = rj["units"].get("counted", 0) + rj["units"].get("no-value", 0)
    if len(val_letters) != ru:
        errors.append(f"Unit parity mismatch: validation.tsv letter rows={len(val_letters)} vs replay.json units={ru}")
    if rj["words"]["counted"] != prof["outcome"]["texts"][0]["cipher_words"]:
        errors.append(f"Word parity mismatch: replay.json={rj['words']['counted']} vs profile={prof['outcome']['texts'][0]['cipher_words']}")

    rmd = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    holes_md = len(re.findall(r"\[\.+\]|\{\+[^}]+\}", rmd))
    holes_prof = prof["outcome"]["texts"][0]["holes"]
    if holes_md != holes_prof:
        errors.append(f"Hole count mismatch: reading.md={holes_md} vs profile.json={holes_prof}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        sys.exit(1)
    print(f"OK: nauplion1825 verified ({len(files)} files, {len(ct_toks)} cipher tokens, {ru} letter units, {rj['words']['counted']} cipher words, {holes_md} hole(s))")


if __name__ == "__main__":
    main()
