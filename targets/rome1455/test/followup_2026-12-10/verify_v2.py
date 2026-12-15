"""Check MANIFEST_v2.sha256 (the follow-up plan of 10 Dec 2026) and MANIFEST_v2a.sha256 (its amendment) against the
files, and verify their RFC 3161 replies with OpenSSL.

The manifests were written in the work folder: PROTOCOL_v2.md, key_frozen_v2.json, PROTOCOL_v2_amend1.md and
MANIFEST_v2.sha256 are here; the third entry of MANIFEST_v2 is the shipped test/transfer_test.py (its work-folder path
ends in test/transfer_test.py). key_frozen_v2.json is key.json as it stood on main when the plan was stamped.
For each reply the signer's certificates are taken from the token itself and checked against the system's CA bundle:
  openssl ts -verify -data <manifest> -in <reply> -untrusted <chain from the token> -CAfile <CA bundle>
Run from anywhere: python targets/rome1455/test/followup_2026-12-10/verify_v2.py
"""
import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CA = [p for p in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt")
      if os.path.exists(p)]


def openssl(*args):
    return subprocess.run(["openssl", *args], capture_output=True, text=True)


def main():
    bad = 0
    for man, tsr in (("MANIFEST_v2.sha256", "MANIFEST_v2.tsr"), ("MANIFEST_v2a.sha256", "MANIFEST_v2a.tsr")):
        print("==", man)
        for line in (HERE / man).read_text(encoding="utf-8").splitlines():
            if "  " not in line:
                if line.strip():
                    print("BAD  line not in manifest form:", line[:60]); bad += 1
                continue
            h, name = line.split("  ", 1)
            p = HERE.parent / "transfer_test.py" if name.endswith("test/transfer_test.py") else HERE / Path(name).name
            ok = p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == h
            bad += not ok
            print("OK  " if ok else "BAD ", name)
        print("manifest SHA-256", hashlib.sha256((HERE / man).read_bytes()).hexdigest())
        try:
            out = openssl("ts", "-reply", "-in", str(HERE / tsr), "-text").stdout
        except OSError:
            print("openssl not found: the stamp was not read")
            bad += 1
            continue
        for ln in out.splitlines():
            if ln.strip().startswith(("Time stamp:", "Status:")):
                print(ln.strip())
        if not CA:
            print("no CA bundle found: signature not checked")
            bad += 1
            continue
        with tempfile.TemporaryDirectory() as t:
            tok, chain = os.path.join(t, "tok.der"), os.path.join(t, "chain.pem")
            openssl("ts", "-reply", "-in", str(HERE / tsr), "-token_out", "-out", tok)
            openssl("pkcs7", "-inform", "DER", "-in", tok, "-print_certs", "-out", chain)
            v = openssl("ts", "-verify", "-data", str(HERE / man), "-in", str(HERE / tsr),
                        "-untrusted", chain, "-CAfile", CA[0])
        res = [l for l in (v.stdout + v.stderr).strip().splitlines() if l.strip()]
        ok = any(l.strip() == "Verification: OK" for l in res)
        print("signature:", "Verification: OK" if ok else (res[0] if res else "no answer"))
        bad += not ok
    print("differences:", bad)
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
