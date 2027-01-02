#!/usr/bin/env python3
"""Verify transcription.txt -> decryption.txt under key.json for gabtunis1897."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(filename: str):
    out = []
    for line in (HERE / filename).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        doc_id, body = line.split("|", 1)
        out.append((doc_id.strip(), body.strip()))
    return out


def decrypt(text: str, mp: dict) -> str:
    out = []
    in_brace = False
    for ch in text:
        if ch == "{":
            in_brace = True
            out.append(ch)
        elif ch == "}":
            in_brace = False
            out.append(ch)
        elif in_brace:
            out.append(ch)
        elif ch.lower() in mp:
            p = mp[ch.lower()]
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out)


def run():
    mp = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["ct_to_pt"]
    return [(doc_id, decrypt(body, mp)) for doc_id, body in rows("transcription.txt")]


def main() -> int:
    got = run()
    expected = rows("decryption.txt")
    if got != expected:
        print("MISMATCH!")
        print("GOT:", got)
        print("EXPECTED:", expected)
        return 1
    print("OK: check.py agrees 100% with decryption.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
