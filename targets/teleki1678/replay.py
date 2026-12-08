#!/usr/bin/env python3
"""Key replay module for Cyphersolver Catalogue No. 2218 (teleki1678).
Conforms to docs/_replay.py: applies key.tsv to transcription_v2.txt and
compares against the 96 ⟦...⟧ cipher spans in reading.md.
"""
from __future__ import annotations

import collections
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_v2.txt",
    "reading": "reading.md",
}

FAM_OF = {
    "C.Tel.04": "K1", "C.Tel.05": "K1", "C.Tel.07": "K1", "C.Tel.08": "K1", "C.Tel.11": "K1",
    "C.Tel.12": "K2",
    "C.Tel.16": "K3",
    "C.Tel.14": "K4", "C.Tel.17": "K4", "C.Tel.19": "K4",
    "C.Tel.21": "H15", "C.Tel.22": "H15",
}


def _load_key() -> dict[str, str]:
    kmap: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#") and not ln.startswith("code\t"):
            p = ln.split("\t")
            kmap[p[0]] = "" if p[4] == "null" else p[3]
    return kmap


def _segment_labels() -> list[tuple[str, str, list[str]]]:
    segs: dict[str, list[list[str]]] = collections.defaultdict(list)
    cur_lid = None
    for ln in (HERE / "transcription_v2.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            cur_lid = ln.split()[1]
        elif ln.strip() and not ln.startswith("#") and cur_lid:
            segs[cur_lid].append(ln.split())
    order_lids = [
        "C.Tel.04", "C.Tel.05", "C.Tel.07", "C.Tel.08", "C.Tel.11",
        "C.Tel.12", "C.Tel.16",
        "C.Tel.14", "C.Tel.17", "C.Tel.19",
        "C.Tel.21", "C.Tel.22",
    ]
    out = []
    for lid in order_lids:
        fam = FAM_OF[lid]
        for sn, toks in enumerate(segs[lid], 1):
            out.append((f"{lid}_Seg{sn:02d}", fam, toks))
    return out


def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    kmap = _load_key()
    out = []
    for label, fam, toks in _segment_labels():
        word = []
        for raw in toks:
            cid = f"{fam}_{raw}"
            if cid in kmap:
                val = kmap[cid]
                if val:
                    word.append((cid, val))
            else:
                word.append((cid, None))
        out.append((label, [word]))
    return out


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    # Skip header conventions until first letter heading
    body = txt[txt.index("## C.Tel.04"):]
    spans = re.findall(r"⟦([^⟧]+)⟧", body)
    labels = [lbl for lbl, _, _ in _segment_labels()]
    assert len(spans) == len(labels), f"Expected {len(labels)} cipher spans in reading.md, got {len(spans)}"
    out: dict[str, str] = {}
    for lbl, sp in zip(labels, spans):
        s = re.sub(r"\[\?[^\]]+\]", " # ", sp)
        out[lbl] = " ".join(s.split())
    return out
