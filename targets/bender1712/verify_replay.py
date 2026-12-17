#!/usr/bin/env python3
"""Deterministic mechanical replay of key_unified_1712.tsv on bender1712 letters."""
import csv
import difflib
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
DEP12 = REPO / "research/kvant_zenodo_2026-12-05/bender1712/D_corpus/D"


def load_key(path):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def decode_transcription(trans_path, key):
    out_lines = []
    tot = dec = unk = 0
    for line in trans_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        lid, body = line.split(":", 1)
        parts = re.findall(r"<[^>]+>|\S+", body.strip())
        decoded = []
        for p in parts:
            if p.startswith("<"):
                decoded.append(p)
            else:
                c = p.replace("?", "")
                tot += 1
                if c in key:
                    dec += 1
                    decoded.append(key[c])
                else:
                    unk += 1
                    decoded.append(f"[{p}]")
        out_lines.append(f"{lid}: " + " ".join(decoded))
    return out_lines, dec, tot, unk


def check_or_write(dec_path, header, out_lines):
    content = header + "\n" + "\n".join(out_lines) + "\n"
    if dec_path.exists():
        actual = "\n".join(
            l for l in dec_path.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        )
        expected = "\n".join(out_lines)
        assert actual == expected, f"{dec_path.name} mismatch!"
        return "OK (byte-for-byte match)"
    dec_path.write_text(content, encoding="utf-8")
    return "WROTE"


def main():
    key = load_key(HERE / "key_unified_1712.tsv")
    print(f"Loaded key_unified_1712.tsv: {len(key)} entries")

    jobs = [
        (
            "transcription_letter.txt",
            "decryption_letter.txt",
            "# Mechanical replay of key_unified_1712.tsv on transcription_letter.txt (18 June 1712)",
        ),
        (
            "transcription_221_222.txt",
            "decryption_221_222.txt",
            "# Mechanical replay of key_unified_1712.tsv on transcription_221_222.txt (23 February 1712 + P.S.)",
        ),
        (
            "transcription_230_231.txt",
            "decryption_230_231.txt",
            "# Mechanical replay of key_unified_1712.tsv on transcription_230_231.txt (March 1712)",
        ),
    ]
    for tname, dname, hdr in jobs:
        lines, dec, tot, unk = decode_transcription(HERE / tname, key)
        st = check_or_write(HERE / dname, hdr, lines)
        print(f"  {tname:28s} -> {dec:3d}/{tot:3d} ({100*dec/tot:6.2f}%) decoded, {unk} residual | {st}")

    # Verify count_letter.tsv totals
    r_cnt = h_cnt = 0
    for line in (HERE / "count_letter.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 3:
            if parts[2].strip() == "R":
                r_cnt += 1
            elif parts[2].strip() == "H":
                h_cnt += 1
    tot_w = r_cnt + h_cnt
    print(f"  count_letter.tsv: {r_cnt}/{tot_w} ({100*r_cnt/tot_w:.1f}%) read, {h_cnt} holes")

    # Verify Copy 1 (237+238V+239H+241) vs Copy 2 (242+243V+244H+246) when deposit is present
    if DEP12.exists():
        def toks(fn, side=None):
            res = []
            for r in csv.reader(open(DEP12 / fn, encoding="utf-8"), delimiter="\t"):
                if not r or r[0] == "rad":
                    continue
                r = r + [""] * (4 - len(r))
                if side and not r[0].startswith(side):
                    continue
                if r[1] == "CH":
                    res.append(r[2].replace("?", "").strip())
            return res
        c1 = toks("237.tsv") + toks("238.tsv", "V") + toks("239.tsv", "H") + toks("241.tsv")
        c2 = toks("242.tsv") + toks("243.tsv", "V") + toks("244.tsv", "H") + toks("246.tsv")
        ratio = difflib.SequenceMatcher(a=c1, b=c2, autojunk=False).ratio()
        print(f"  Copy 1 ({len(c1)} toks) vs Copy 2 ({len(c2)} toks): sequence similarity {ratio:.4f}")


if __name__ == "__main__":
    main()
