#!/usr/bin/env python3
"""Deterministic replay and count verification for targets/fegraeus1632."""
from __future__ import annotations

import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path) -> tuple[dict[str, str], dict[str, str], set[str]]:
    letters: dict[str, str] = {}
    words: dict[str, str] = {}
    nulls: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        code, kind, val = line.split("\t")[:3]
        if kind == "letter":
            letters[code] = val
        elif kind == "null":
            nulls.add(code)
        else:
            words[code] = val
    return letters, words, nulls


def decode_span(span: str, letters: dict[str, str], words: dict[str, str], nulls: set[str]) -> tuple[str, dict]:
    out: list[str] = []
    buf: list[str] = []
    stats = {"total": 0, "mapped": 0, "unmapped": 0, "nulls": 0, "letters": 0, "words": 0, "distinct": set()}
    for raw in span.split():
        tok = raw.rstrip("?")
        stats["total"] += 1
        stats["distinct"].add(tok)
        if tok in letters:
            buf.append(letters[tok])
            stats["mapped"] += 1
            stats["letters"] += 1
        elif tok in nulls:
            stats["mapped"] += 1
            stats["nulls"] += 1
        elif tok in words:
            if buf:
                out.append("".join(buf))
                buf = []
            out.append(f"[{words[tok]}]")
            stats["mapped"] += 1
            stats["words"] += 1
        else:
            if buf:
                out.append("".join(buf))
                buf = []
            out.append(f"[?{raw}]")
            stats["unmapped"] += 1
    if buf:
        out.append("".join(buf))
    return " ".join(out), stats


def process_file(src: pathlib.Path, dst: pathlib.Path, letters: dict[str, str], words: dict[str, str], nulls: set[str]) -> dict:
    tot = {"total": 0, "mapped": 0, "unmapped": 0, "nulls": 0, "bare": 0, "glossed": 0, "distinct": set()}
    out_lines: list[str] = [f"# Mechanical decryption of {src.name} using key.tsv", ""]
    for line in src.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        lid, body = line.split("\t", 1)

        def repl(m: re.Match) -> str:
            kind = m.group(1)
            dec, st = decode_span(m.group(2), letters, words, nulls)
            tot["total"] += st["total"]
            tot["mapped"] += st["mapped"]
            tot["unmapped"] += st["unmapped"]
            tot["nulls"] += st["nulls"]
            tot["distinct"] |= st["distinct"]
            if kind == "B":
                tot["bare"] += st["total"]
                return f"**{dec}**"
            tot["glossed"] += st["total"]
            return f"({dec})"

        dec_body = re.sub(r"<([BG]):([^>]+)>", repl, body)
        out_lines.append(f"{lid}\t{dec_body}")
    dst.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    return tot


def main() -> int:
    letters, words, nulls = load_key(HERE / "key.tsv")
    s1 = process_file(HERE / "transcription_1632_07_11.txt", HERE / "decryption_1632_07_11.txt", letters, words, nulls)
    s2 = process_file(HERE / "transcription_1632_07_21.txt", HERE / "decryption_1632_07_21.txt", letters, words, nulls)
    all_dist = s1["distinct"] | s2["distinct"]
    tot_tok = s1["total"] + s2["total"]
    tot_map = s1["mapped"] + s2["mapped"]
    tot_bare = s1["bare"] + s2["bare"]
    tot_gl = s1["glossed"] + s2["glossed"]
    print(f"Letter 1 (11 Jul 1632, p284): {s1['mapped']}/{s1['total']} ({s1['mapped']/s1['total']:.2%}) mapped | bare={s1['bare']} glossed={s1['glossed']} distinct={len(s1['distinct'])} unmapped={s1['unmapped']}")
    print(f"Letter 2 (21 Jul 1632, p289): {s2['mapped']}/{s2['total']} ({s2['mapped']/s2['total']:.2%}) mapped | bare={s2['bare']} glossed={s2['glossed']} distinct={len(s2['distinct'])} unmapped={s2['unmapped']}")
    print(f"OVERALL: {tot_map}/{tot_tok} ({tot_map/tot_tok:.2%}) mapped | bare={tot_bare} glossed={tot_gl} distinct={len(all_dist)} unmapped={tot_tok-tot_map}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
