#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility & Integrity Verifier for Catalogue No. 2647 (mabeyn1901)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
IMAGE_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
FORBIDDEN_AI_RE = re.compile(r"\b(antigravity|neon|flash_lite|claude|opus|sonnet|gpt-4|gpt-5|chatgpt)\b", re.I)
IMMUTABLE_38 = {
    "transcription_v1.txt": "91da5c2c92ddfd1982ac5a593bca3e0782494329c2433a158236d0b843b886d8",
    "PRE_HOLDOUT_SHA256SUMS.txt": "f04a3463679344677364413cf7f0fad82109e25cf138a62822a5e73800f99143",
    "PRE_HOLDOUT_SHA256SUMS.txt.tsq": "a9bcaaa9c8ef2180d6c79ffdf1d7697b91d3c10a0a5d37e04131e8fee2bc50fe",
    "PRE_HOLDOUT_SHA256SUMS.txt.tsr": "a8e78f55cb4d57f8803107616fb52d57a82648e0dcd76c50bb756fb4446ee177",
    "key_v1.tsv": "9f59ea04b24478fb5da943420c66239a64584ae576fd1774a5c651ff8f468ff7",
    "unedited_decode.txt": "abea5dba1b9b78b84f0294a8ab54769fbf70876fe2fc9e0e87ad17eb975ee5e3",
    "reading_v1.md": "569e44ebec70083357bd1ba0cd268be33c063f9271880017bede65239454230f",
    "word_audit_v1.tsv": "df40fde0cad913aeb31be69170babb9c4999169c09d4509101d27c7b77d5e79f",
    "verification/holdout_v1.txt": "beb8432c61fb00b7a58b05924e9056b94c961da8dd7cb829387a6f06bd6185d4",
    "verification/holdout_v2.txt": "718499e608fe7f638490e387a5817d6569a9f403b2a31ccdd8882eb847eea8a8",
    "verification/key_constrained_v2.tsv": "904f0b19a26164cd223630718236480276c7f4bf677c94ee722687b95a563f71",
    "verification/key_constrained_v2_ascii.tsv": "c4e25a8a056fd95288ec62b2ffb1d48b3fc31ef252f9c4682505e7a7bcc111af",
    "verification/key_full_v2.tsv": "592eda6f1e81d0ff35f2a43521e2d5b828cb308cabec15f456d25c3460390e53",
    "verification/key_full_v2_ascii.tsv": "87d8c191a00c23b2259a06fb1daf042a462248775802ced812df2686eb42e083",
    "verification/key_v1.tsv": "c6976aad1e2677c650b446152ccac92178d77a36a8bc2ba8476f463d5dbf8ae0",
    "verification/MANIFEST_v1.sha256": "41cbc11205be57200130877af92aee7d8312c05a0857a2751793faa7fc67cfbc",
    "verification/MANIFEST_v1.sha256.tsq": "3768e75255fb6f4af828dea67c17bf208909e1e0b2689f15c7a4add08f2133a4",
    "verification/MANIFEST_v1.sha256.tsr": "f31510c787c93f1adbff74992ccf0486b6bcd6f31761e3ccaee105f911944453",
    "verification/MANIFEST_v2.sha256": "12c09aeef9ca8965c9f819a485a68d947581bf0595ed44f5774c3a72cf805736",
    "verification/MANIFEST_v2.sha256.tsq": "c74aac7af3f409f9a478e9b36d17a7995c9761f08572316c7e74e27c1ff64bda",
    "verification/MANIFEST_v2.sha256.tsr": "69d2e96abfd341f75ef8f1b1a52ee56aa866642d9359642aeb9c369281329868",
    "verification/MANIFEST_v2_663.sha256": "59f2f4570dc22369b21efa86173732aa2e33d48c90730d66f2b900851a03558d",
    "verification/MANIFEST_v2_663.sha256.tsq": "7124ad92a5e12997d0af2c122127bac41fa52812edcba46196d939e78d0d8070",
    "verification/MANIFEST_v2_663.sha256.tsr": "b8ea193f9b5ed6376cea43e25e0abda75ab74e50c2d19b0f69d755be8fe36076",
    "verification/MANIFEST_v2_constrained.sha256": "6d97711dd41d655f90db6f84cb38dd4ad12d3bd1eb1ce50135aa0233ace5d383",
    "verification/MANIFEST_v2_constrained.sha256.tsq": "998d79bb65f5b61f5e1ec70d5f5c6db72ee7967689d43b7fb6d6b48c18acc32d",
    "verification/MANIFEST_v2_constrained.sha256.tsr": "5969b80ff1e5d8d33c598a2104ea12abc2e5207aa91d69da7d49ac4bf47c635b",
    "verification/PROTOCOL_v1.json": "9bb5e8c8962ba4e2f59456297daa7d27d0fa83b32089e14bb471f23406577357",
    "verification/PROTOCOL_v2.json": "607be80458d560b4e10352183d6e9a647a3defb0b707081c0b4828a061783b6e",
    "verification/PROTOCOL_v2_663.json": "cbff89b2317d7584be347229b066d2132f2dc1882ac87708a810b4b2e1c864e2",
    "verification/PROTOCOL_v2_constrained.json": "904f3769a9263746f7803297c32a869634988536a93cc8d3e6991f379b8765ea",
    "verification/reference_v1.txt": "861899b4afc80b6118972581cd617b6751024583c7f735bbed681ed83129b3a1",
    "verification/reference_v2.txt": "37b403874452987bdf7ad219491b570efce5f4665848ce752c8468a7b2f7cbb4",
    "verification/RESULT_v1.json": "3542b54cfbbe9216d3e67323299de41429c787cb7cca1f6b6aa10e1e67f77b20",
    "verification/RESULT_v2.json": "e34ce8fc9b9d2f5a54cb4008e4e3866150e9f9997941a23871a690effbd8801d",
    "verification/RESULT_v2_constrained.json": "9de5c193b44ce7948e38eca3fa3655a9293c18f90ea127cd9928ae2f412e07b4",
    "verification/siblings_human_blind_v2.txt": "954b6121f7973ca28fec7cfaa6adabbe2729d84f528bfbc628bcf1e5ea6f4bdc",
    "verification/siblings_model_blind_v2.txt": "934b1813f6d8e147e9d1de9c1bcb83d1cc19842a0fbc915fa1474d23c97247ec"
}


def is_cipher_tok(tok: str) -> bool:
    return (tok.startswith("E1_") or tok.startswith("E2_")) and len(tok) == 8 and tok[3:].isdigit()


def main() -> int:
    print(f"[verify_2647] Verifying target bundle in {HERE.name} ...")
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file() and b"\r\n" not in sums_path.read_bytes()
    expected = dict(ln.split("  ", 1)[::-1] for ln in sums_path.read_text(encoding="utf-8").splitlines() if ln.strip())
    actual = sorted(p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts)
    for rel in actual:
        p = HERE / rel
        assert p.suffix.lower() not in IMAGE_EXTS, f"Forbidden image: {rel}"
        raw = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert b"\r\n" not in raw, f"CRLF in {rel}"
            assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM in {rel}"
            if p.name != "verify_2647.py":
                m = FORBIDDEN_AI_RE.search(raw.decode("utf-8"))
                assert m is None, f"Forbidden AI codename {m.group(0)!r} in {rel}"
        assert rel in expected and hashlib.sha256(raw).hexdigest() == expected[rel], f"SHA-256 mismatch: {rel}"
    assert set(expected) == set(actual), "SHA256SUMS.txt file set mismatch"
    print(f"  [PASS] SHA256SUMS.txt, Unix LF, UTF-8, 0 images, 0 AI codenames across {len(actual)} files.")

    for rel, exp in IMMUTABLE_38.items():
        assert hashlib.sha256((HERE / rel).read_bytes()).hexdigest() == exp, f"Frozen file altered: {rel}"
    print("  [PASS] All 38 frozen v1/v2 holdout files byte-for-byte untouched.")

    assert (HERE / "adjacent_plaintexts.md").is_file() and (HERE / "replay.py").is_file()
    km = {ln.split("\t")[0]: (ln.split("\t")[1], ln.split("\t")[4]) for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t")}
    sm = {ln.split("\t")[0]: (ln.split("\t")[3], ln.split("\t")[4]) for ln in (HERE / "SIGN-MAP.tsv").read_text(encoding="utf-8").splitlines()[1:] if ln.strip()}
    assert km == sm, "key.tsv != SIGN-MAP.tsv"

    tx = [ln.strip() for ln in (HERE / "transcription_human.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    dec = [ln.strip() for ln in (HERE / "decode_human.txt").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(tx) == len(dec)
    c5 = 0
    for tl, dl in zip(tx, dec):
        lid, rest = tl.split(" ", 1)
        exp_d = []
        for t in re.findall(r"\{[^}]+\}|\S+", rest):
            if is_cipher_tok(t):
                c5 += 1
                assert "0" not in t[3:]
                v, st = km.get(t, ("?", "open"))
                exp_d.append(v if (st == "anchored" and v != "?") else f"[?{t}]")
            else:
                exp_d.append(t)
        assert dl == f"{lid} " + " ".join(exp_d), f"decode_human mismatch on {lid}"
    assert c5 == 591
    print("  [PASS] key.tsv == SIGN-MAP.tsv and deterministic decode_human.txt (591 groups, 0 zeros) verified.")

    rj = json.loads((HERE / "replay.json").read_text(encoding="utf-8"))
    assert rj["words"]["silent"] == 0 and rj["words"]["dropped"] == 0
    print("  [PASS] replay.json confirms 0 silent and 0 dropped words.")
    print("[verify_2647] ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
