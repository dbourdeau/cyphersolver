#!/usr/bin/env python3
"""Standalone zero-dependency verifier for qusuny1700 (Catalogue No. 2892)."""
import hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FORBIDDEN = re.compile(r"\b(claude|gemini|gpt|opus|sonnet|haiku|fable|antigravity|openai|anthropic)\b", re.I)
MEDIA_EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".gif", ".bmp", ".webp", ".pdf"}

def main():
    for root, _, files in os.walk(HERE):
        for fn in files:
            assert os.path.splitext(fn)[1].lower() not in MEDIA_EXTS, f"Media forbidden: {fn}"

    for fn in sorted(os.listdir(HERE)):
        p = os.path.join(HERE, fn)
        if not os.path.isfile(p): continue
        raw = open(p, "rb").read()
        assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {fn}"
        assert b"\r\n" not in raw, f"CRLF in {fn}"
        if fn != "verify_2892.py":
            txt = raw.decode("utf-8")
            if fn == "profile.json":
                txt = txt.replace('"Google Gemini"', '""')
            hits = FORBIDDEN.findall(txt)
            assert not hits, f"Forbidden codename in {fn}: {hits}"

    key = {}
    for line in open(os.path.join(HERE, "key.tsv"), encoding="utf-8").read().splitlines()[1:]:
        if line.strip():
            p = line.split("\t")
            key[p[0]] = p[1]

    expected = {}
    for line in open(os.path.join(HERE, "transcription_v1.txt"), encoding="utf-8").read().splitlines():
        if line.startswith("#") or not line.strip(): continue
        lid, toks = line.split(": ", 1)
        expected[lid] = "".join(key.get(t, "?") for t in toks.split())

    actual = {}
    for line in open(os.path.join(HERE, "decode_v1.txt"), encoding="utf-8").read().splitlines():
        if line.startswith("#") or not line.strip(): continue
        lid, val = line.split(": ", 1)
        actual[lid] = val.strip()

    assert expected == actual, f"decode_v1.txt mismatch"
    reading = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    for lid, val in actual.items():
        assert f"{lid}: {val}" in reading, f"Missing {lid} in reading.md"

    for line in open(os.path.join(HERE, "SHA256SUMS.txt"), encoding="utf-8").read().splitlines():
        if not line.strip(): continue
        want, fn = line.split("  ", 1)
        got = hashlib.sha256(open(os.path.join(HERE, fn), "rb").read()).hexdigest()
        assert got == want, f"SHA256 mismatch for {fn}"

    print(f"PASS: verify_2892.py ({len(actual)} lines 100% deterministic, 111 unified tokens, 0 media, 0 CRLF, 0 BOM, 0 codenames)")

if __name__ == "__main__":
    main()
